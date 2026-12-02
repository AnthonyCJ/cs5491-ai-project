"""Reconcile freshly generated placements, independent audits and the fixed report inputs."""

import json
from decimal import Decimal
from pathlib import Path
from time import perf_counter

import generate_t3 as t3
from bootplacement.audit import audit_baseline
from bootplacement.reference import load_reference
from bootplacement.s2_runner import original_graph
from bootplacement.s2_validation import validate_solution
from t2_formal_check import breakdown

D = Decimal
ROOT = t3.ROOT
S1 = ROOT / "results/S1-BL-001"
T3 = ROOT / "results/T3-ANALYSIS-20261005-001"
METRICS = ("n_b1", "n_b2", "n_bootstrap", "depth", "budget", "utilisation")


def match(actual, expected, location):
    """Compare two scalar or structured values. Return on equality; raise ValueError
    at the first differing field or sequence position, prefixed by location.
    """
    if actual == expected:
        return
    if isinstance(actual, dict) and isinstance(expected, dict):
        match(sorted(actual), sorted(expected), location + "/fields")
        for key in expected:
            match(actual[key], expected[key], f"{location}/{key}")
    elif isinstance(actual, (tuple, list)) and isinstance(expected, (tuple, list)):
        match(len(actual), len(expected), location + "/length")
        for i, (a, b) in enumerate(zip(actual, expected)):
            match(a, b, f"{location}/{i}")
    else:
        raise ValueError(f"{location}: expected {str(expected)[:180]}, found {str(actual)[:180]}")


def identify(path):
    """Hash the file at path and return its path and SHA-256.

    Use a repository-relative path for bundled inputs and an absolute path for
    external reader outputs. An unreadable or missing file stops identification.
    """
    path = path.resolve()
    name = path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else str(path)
    return {"path": name, "sha256": t3.digest(path)}


def graph(case, side):
    """Return nodes, edges and audit for one placement loaded from a case JSON.

    Callers pass baseline for the instructor's top-level graph or optimized for
    its validated subrecord. Missing fields in the selected representation fail.
    """
    if side == "baseline":
        return {"nodes": case["nodes"], "edges": case["edges"], "audit": case["independent_audit"]}
    return {key: case["validated"][key] for key in ("nodes", "edges", "audit")}


def score(case, side, reference, originals, context):
    """Score one baseline or optimized case using the teacher module and original graph.

    Audit the instructor baseline, or reconstruct the optimizer solution and check
    its bound. Return exact component costs in ms, teacher score, error and placement
    metrics. Disagreements in graph, levels, costs, objective or counts fail the audit.
    """
    nodes, edges = originals
    placed = graph(case, side)
    level = case["l_init"]
    if side == "optimized":
        validated = validate_solution(nodes, edges, case["solution"], reference)
        validated = json.loads(json.dumps(validated))
        match(validated, case["validated"], context + "/reconstructed")
        official = validated["reference_latency_ms"]
        sol = case["solution"]
        cost = D(placed["audit"]["latency_decimal_ms"])
        match(
            (
                sol["status"],
                sol["objective_scaled"],
                D(str(sol["best_bound_scaled"])),
                sol["relative_gap"],
            ),
            ("OPTIMAL", cost * 10000, cost * 10000, 0),
            context + "/bound",
        )
        match(
            (
                sol["cost_scale_per_ms"],
                sol["objective_safe_absolute_bound"] < 2**53,
                sol["settings"]["absolute_gap_limit"],
                sol["settings"]["relative_gap_limit"],
            ),
            (10000, True, 0, 0),
            context + "/scale and stops",
        )
    else:
        audit = audit_baseline(nodes, edges, placed["nodes"], placed["edges"], level)
        match(json.loads(json.dumps(audit)), placed["audit"], context + "/audit")
        scored = reference.evaluate_dag(placed["nodes"], placed["edges"], level, 14)
        if scored is None:
            raise ValueError(context + "/instructor rejected placement")
        for key in ("l_in", "l_out"):
            match(scored[key], audit[key], context + "/" + key)
        match(
            scored["edge_lvl"],
            {(e["from"], e["to"]): e["level"] for e in audit["edge_levels"]},
            context + "/edge levels",
        )
        match(reference.depth_of(placed["nodes"], placed["edges"]), audit["depth"], context + "/depth")
        match(
            tuple(reference.budget_of(placed["nodes"], placed["edges"], level, 14)),
            (audit["n_b1"], audit["n_b2"], audit["budget"]),
            context + "/budget and counts",
        )
        official = scored["latency"]
    audit = placed["audit"]
    fees = breakdown(placed["nodes"], audit)
    error = abs(D(str(official)) - D(fees["total_ms"]))
    if error > D("1e-7"):
        raise ValueError(
            f"{context}/teacher: {official} vs {fees['total_ms']} ms, absolute error {error} > 1e-7 ms"
        )
    match(audit["n_bootstrap"], audit["n_b1"] + audit["n_b2"], context + "/refresh count")
    match(audit["budget"], level + 14 * audit["n_b1"] + 13 * audit["n_b2"], context + "/budget")
    match(audit["utilisation"], audit["depth"] / audit["budget"], context + "/utilisation")
    return {
        "costs_ms": fees,
        "teacher_ms": official,
        "teacher_absolute_error_ms": str(error),
        "metrics": {key: audit[key] for key in METRICS},
        "legal": True,
    }


def placement_differences(frozen, fresh):
    """Return field-level differences between frozen and fresh graphs of the same side.

    Compare identified nodes, directed edges, levels and decimal costs independent
    of storage order. An empty list means these placement fields agree.
    """

    def keyed(g):
        """Index a normalized graph and its audit by node ID and directed edge."""
        return {
            "nodes": {n[0]: n[1:] for n in g["nodes"]},
            "edges": {
                e["from"] + " -> " + e["to"]: [e["level"], e["ciphertexts"]]
                for e in g["audit"]["edge_levels"]
            },
            "node_input": g["audit"]["l_in"],
            "node_output": g["audit"]["l_out"],
            "node_costs": g["audit"]["node_latency_decimal_ms"],
        }

    left, right = keyed(frozen), keyed(fresh)
    return [
        {"field": field, "element": key, "frozen": left[field].get(key), "fresh": right[field].get(key)}
        for field in left
        for key in sorted(left[field].keys() | right[field].keys())
        if left[field].get(key) != right[field].get(key)
    ]


def run_audit(fresh_root, baseline_root, commit, only=None):
    """Compare both placements from fresh runs and frozen inputs by (block, input level).

    fresh_root holds the 30 formal runs; baseline_root holds the calibrated reader
    baselines. All fresh runs must identify commit. Return an audit dictionary for
    the selected case ID (or all 30), with hashes, scores in ms, solver seconds and
    placement differences. Missing cases, wrong provenance or failed scoring stop
    the audit. Equal-cost changes to optimized placements are reported by field.
    """
    clock = perf_counter()
    summary, rows, saved, checks, srcs, _, nf, ni = t3.load_inputs()
    provenance = t3.read(T3 / "provenance.json")
    match(srcs, provenance["case_sources"], "PROTOCOL/frozen file fingerprints")
    for mod in ("mlp", "attention"):
        points = t3.read(T3 / "figures" / f"comparison-{mod}.data.json")["points"]
        match(points, [r for r in rows if r["module"] == mod], "FIG-1/" + mod)
    run = t3.read(fresh_root / "reproduction.json")
    match(run["driver_sha256"], t3.digest(ROOT / "scripts/reproduce.py"), "fresh formal driver fingerprint")
    match(t3.read(baseline_root / "run.json")["git_head_at_run"], commit, "fresh baseline commit")
    match((run["status"], run["conditions_completed"]), ("passed", 30), "fresh formal driver")
    match(
        t3.read(baseline_root / "calibration.json")["cases_passed"], 30, "fresh instructor calibration"
    )
    raw = {r["case_id"]: r for r in summary["numerical_results"]}
    runs = {r["case_id"]: r for r in run["conditions"]}
    keys = [f"{m}-L{l:02}" for m in ("mlp", "attention") for l in range(15)]
    match([r["case_id"] for r in rows], keys, "PROTOCOL/frozen conditions")
    match(sorted(runs), sorted(keys), "PROTOCOL/fresh conditions")
    match(len(run["conditions"]), 30, "PROTOCOL/fresh count")
    protocol = t3.read(t3.SOURCE / "protocol.json")
    match(
        protocol["solver"],
        {"seed": 5491, "absolute_gap": 0, "time_limit_seconds": 60.0, "relative_gap": 0, "workers": 1},
        "PROTOCOL/solver",
    )
    match(protocol["formal_repeats"], 1, "PROTOCOL/repeats")
    reference = load_reference()
    results = []
    for row, src in zip(rows, srcs, strict=True):
        cid, mod, level = row["case_id"], row["module"], row["l_init"]
        if only and cid != only:
            continue
        begin = perf_counter()
        originals = original_graph(reference, mod)
        files = {
            "frozen_baseline": S1 / "cases" / (cid + ".json"),
            "frozen_optimized": ROOT / src["case"],
            "frozen_check": ROOT / src["check"],
            "configuration": ROOT / src["configuration"],
            "frozen_run": ROOT / src["run"],
            "fresh_baseline": baseline_root / "cases" / (cid + ".json"),
            "fresh_optimized": fresh_root / cid / "cases" / (cid + ".json"),
            "fresh_check": fresh_root / (cid + "-check.json"),
            "fresh_run": fresh_root / cid / "run.json",
        }
        files_id = {role: identify(path) for role, path in files.items()}
        for role, expected in (
            ("frozen_baseline", checks[cid]["baseline_case_sha256"]),
            ("fresh_optimized", runs[cid]["case_sha256"]),
            ("fresh_check", runs[cid]["check_sha256"]),
        ):
            match(files_id[role]["sha256"], expected, cid + "/" + role + "/fingerprint")
        cfg = t3.read(files["configuration"])
        match(
            (cfg["instances"], cfg["l_max"], cfg["solver"]),
            ({mod: [level]}, 14, {"time_limit_seconds": 60.0, "workers": 1, "seed": 5491}),
            cid + "/config",
        )
        active_check = t3.read(files["fresh_check"])
        match(t3.read(files["fresh_run"])["git"]["head_at_run"], commit, cid + "/fresh optimizer commit")
        match(
            active_check["checker_sha256"],
            t3.digest(ROOT / "experiments/t2_formal_check.py"),
            cid + "/active checker identity",
        )
        match(
            active_check["run_json_sha256"],
            files_id["fresh_run"]["sha256"],
            cid + "/fresh run fingerprint",
        )
        scored = {}
        frozen_graphs, placement_changes = {}, {}
        for source in ("frozen", "fresh"):
            results_for_source = {}
            for side in ("baseline", "optimized"):
                role = source + "_" + side
                case = t3.read(files[role])
                match(
                    (case["case_id"], case["module"], case["l_init"], case["l_max"]),
                    (cid, mod, level, 14),
                    cid + "/" + role + "/key",
                )
                observation = score(case, side, reference, originals, cid + "/" + role)
                expected_check = checks[cid] if source == "frozen" else active_check
                if side == "optimized" or source == "frozen":
                    match(
                        observation["costs_ms"],
                        expected_check["baseline_costs" if side == "baseline" else "current_costs"],
                        cid + "/" + role + "/checked costs",
                    )
                if source == "frozen":
                    frozen_graphs[side] = graph(case, side)
                    for field in t3.COMPONENTS:
                        match(
                            D(observation["costs_ms"][field]),
                            D(row[side + "_" + field]),
                            cid + "/" + role + "/" + field,
                        )
                    for key in METRICS:
                        match(
                            observation["metrics"][key],
                            row[side + "_" + key],
                            cid + "/" + role + "/" + key,
                        )
                else:
                    placement_changes[side] = placement_differences(
                        frozen_graphs[side], graph(case, side)
                    )
                    if side == "baseline":
                        match(placement_changes[side], [], cid + "/fresh instructor placement")
                if side == "optimized":
                    observation.update(
                        objective_scaled=case["solution"]["objective_scaled"],
                        bound_scaled=case["solution"]["best_bound_scaled"],
                        gap=case["solution"]["relative_gap"],
                        solver_seconds=case["solution"]["solve_wall_seconds"],
                        memory=case["resources"],
                    )
                results_for_source[side] = observation
            b, o = results_for_source["baseline"], results_for_source["optimized"]
            saving = D(b["costs_ms"]["total_ms"]) - D(o["costs_ms"]["total_ms"])
            match(
                saving > D(0) and o["teacher_ms"] < b["teacher_ms"],
                True,
                cid + "/" + source + "/strict improvement",
            )
            match(saving, D(row["saving_ms"]), cid + "/" + source + "/net savings (ms)")
            match(
                saving / D(b["costs_ms"]["total_ms"]) * 100,
                D(row["reduction_percent"]),
                cid + "/" + source + "/reduction",
            )
            scored[source] = results_for_source
        results.append(
            {
                "case_id": cid,
                "row": row,
                "inputs": files_id,
                **scored,
                "fresh_vs_frozen_placement_differences": placement_changes,
                "frozen_solver_seconds": raw[cid]["solve_wall_seconds"],
                "fresh_phases": runs[cid],
                "audit_elapsed_seconds": perf_counter() - begin,
            }
        )
    if not results:
        raise ValueError("Unknown condition: " + str(only))
    return {
        "schema": "cs5491-final-audit/1",
        "conditions": results,
        "frozen_files_verified": nf,
        "frozen_inputs_verified": ni,
        "teacher_absolute_tolerance_ms": "1e-7",
        "time_scope": "Audit reads, independent reconstruction and rescoring, excluding solving.",
        "elapsed_seconds": perf_counter() - clock,
    }
