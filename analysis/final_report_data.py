"""Create report tables and figures from audited, identified placements."""

import csv
import json
from decimal import Decimal as D
from pathlib import Path
from xml.etree import ElementTree as ET

import generate_t3 as t3
from final_audit import METRICS, ROOT, match
from final_diagrams import SVG, tag, label

HEADERS = ["Cost component", "Baseline", "Optimized", "Baseline − optimized"]
CATEGORIES = (
    ("Ordinary operators", "ordinary_ms"),
    ("Bootstrap1", "bootstrap1_ms"),
    ("Bootstrap2", "bootstrap2_ms"),
    ("Modswitch", "modswitch_ms"),
    ("Total", "total_ms"),
)
TABLE3 = "TABLE-3 / report §3 p. 4 Table 3"
TABLE3_MODULE, TABLE3_LEVEL = "attention", 5
TABLE3_CASE = f"{TABLE3_MODULE}-L{TABLE3_LEVEL:02}"
TABLE3_MEANING = "Whole-graph instructor-model estimated latency"
CHAIN_NAMES = ["direct", "M", "B1", "B1 → M", "B2", "B2 → M"]


def fees(condition):
    """Return the four component rows and total for a condition's two frozen placements.

    Each row holds its label, baseline, optimized and baseline-minus-optimized
    cost in model milliseconds, formatted to four places for the report CSV.
    Both audited cost dictionaries must contain all five named decimal values.
    """
    sides = condition["frozen"]
    return [
        [
            name,
            f"{D(sides['baseline']['costs_ms'][key]):.4f}",
            f"{D(sides['optimized']['costs_ms'][key]):.4f}",
            f"{D(sides['baseline']['costs_ms'][key])-D(sides['optimized']['costs_ms'][key]):.4f}",
        ]
        for name, key in CATEGORIES
    ]


def verify_table3(directory, condition):
    """Check the Table 3 CSV and metadata against the Attention L5 audit condition.

    The comparison row identifies the block and level. The two frozen audits
    supply exact model costs and counts. Return the checked labels, named cells,
    signed saving, same-level denominator, percentage and both sides' B1
    ciphertexts, B2 pairs and course refresh totals. A discrepancy with the
    named row or the pinned comparison fails at the affected report field.
    """
    meta = t3.read(directory / "table-3.data.json")
    audit_row = condition["row"]
    match(condition.get("case_id"), TABLE3_CASE, TABLE3 + " / audit/case_id")
    match(audit_row.get("case_id"), condition["case_id"], TABLE3 + " / audit/row/case_id")
    match(audit_row.get("module"), TABLE3_MODULE, TABLE3 + " / audit/row/module")
    match(audit_row.get("l_init"), TABLE3_LEVEL, TABLE3 + " / audit/row/l_init")
    match(meta.get("case"), audit_row["case_id"], TABLE3 + " / case")
    match(meta.get("unit"), "ms", TABLE3 + " / unit")
    match(meta.get("meaning"), TABLE3_MEANING, TABLE3 + " / meaning")
    with (directory / "table-3.csv").open(encoding="utf-8", newline="") as stream:
        reader = csv.reader(stream)
        header, rows = next(reader, []), list(reader)
    match(header, HEADERS, TABLE3 + " / column headers")
    match(meta.get("difference"), header[3].replace(" − ", " minus "), TABLE3 + " / difference")
    match(len(rows), len(CATEGORIES), TABLE3 + " / fee row count")
    for row, expected, (name, key) in zip(rows, fees(condition), CATEGORIES, strict=True):
        match(len(row), len(HEADERS), TABLE3 + " / " + expected[0] + " / column count")
        for j, cell in enumerate(expected):
            match(row[j], cell, TABLE3 + " / " + expected[0] + " / " + HEADERS[j])
        for index, side in ((1, "baseline"), (2, "optimized")):
            field = side + "_" + ("estimated_latency_ms" if key == "total_ms" else key)
            audited = D(condition["frozen"][side]["costs_ms"][key])
            match(D(str(audit_row[field])), audited, TABLE3 + " / audit/row/" + field)
            match(D(row[index]), audited, TABLE3 + " / " + name + " / " + header[index])
    saving = D(rows[-1][1]) - D(rows[-1][2])
    percentage = saving / D(rows[-1][1]) * 100
    match(D(rows[-1][3]), saving, TABLE3 + " / Total / " + header[3])
    match(D(str(audit_row["saving_ms"])), saving, TABLE3 + " / audit/row/saving_ms")
    match(D(str(audit_row["reduction_percent"])), percentage, TABLE3 + " / audit/row/reduction_percent")
    _, frozen_rows, *_ = t3.load_inputs()
    pinned = next(row for row in frozen_rows if row["case_id"] == TABLE3_CASE)
    counts = {"B1_ciphertexts": [], "B2_pairs": [], "course_refresh_counts": []}
    for side in ("baseline", "optimized"):
        metrics = condition["frozen"][side]["metrics"]
        for field, output in (("n_b1", "B1_ciphertexts"), ("n_b2", "B2_pairs"),
                              ("n_bootstrap", "course_refresh_counts")):
            location = f"{TABLE3} / {side}/{field}"
            value = metrics.get(field)
            named = side + "_" + field
            match(type(value) is int and type(audit_row.get(named)) is int, True, location + "/integer")
            match(value, audit_row[named], location)
            match(value, pinned[named], location + "/frozen comparison")
            counts[output].append(value)
        match(metrics["n_bootstrap"], metrics["n_b1"] + metrics["n_b2"],
              f"{TABLE3} / {side}/n_bootstrap = B1 ciphertexts + B2 pairs")
    match(audit_row, pinned, TABLE3 + " / audit/pinned row")
    return {
        **meta,
        "columns": header,
        "rows": rows,
        "signed_saving_ms": rows[-1][-1],
        "same_level_denominator_ms": rows[-1][1],
        "percentage_4dp": f"{percentage:.4f}",
        **counts,
    }


def focus_path(condition):
    """Read the two frozen Attention L5 graphs for the inverse-square-root path in Figure 2.

    The condition's input paths select the instructor baseline and the saved optimum.
    Return an entry per side with ordered nodes, main and merge edges, input levels
    and node fees in model ms. A missing edge or node, unexpected delivery level,
    ciphertext count or cost difference fails the figure check.
    """
    result = {}
    chains = {
        "baseline": [
            "iter1_affine_s_attn",
            "Boot1_s_iter1_attn",
            "iter1_invsqrt_attn",
            "iter1_ylam_attn",
        ],
        "optimized": [
            "iter1_affine_s_attn",
            "iter1_invsqrt_attn",
            "s2_B1_iter1_invsqrt_attn",
            "s2_M1_11_iter1_invsqrt_attn",
            "iter1_ylam_attn",
        ],
    }
    for side, names in chains.items():
        data = t3.read(ROOT / condition["inputs"]["frozen_" + side]["path"])
        a = data["independent_audit"] if side == "baseline" else data["validated"]["audit"]
        edge = {(e["from"], e["to"]): e for e in a["edge_levels"]}
        path = [edge[k] for k in zip(names, names[1:])]
        merge = [e for e in a["edge_levels"] if e["to"] == names[-1]]
        result[side] = {
            "nodes": names,
            "edges": path,
            "merge_inputs": merge,
            "invsqrt_ms": a["node_latency_decimal_ms"]["iter1_invsqrt_attn"],
            "update_ms": a["node_latency_decimal_ms"][names[-1]],
            "inverse_input": a["l_in"]["iter1_invsqrt_attn"],
            "update_input": a["l_in"][names[-1]],
        }
        match(
            [e["level"] for e in path],
            [3, 14, 6] if side == "baseline" else [8, 0, 14, 11],
            "FIG-2/" + side + "/main edge levels",
        )
        match([e["ciphertexts"] for e in path], [1] * len(path), "FIG-2/" + side + "/main edge count")
        mask = edge["mask_y_attn", names[-1]]
        match(
            (mask["level"], mask["ciphertexts"]),
            (5 if side == "baseline" else 11, 8),
            "FIG-2/" + side + "/mask",
        )
    match(
        D(result["baseline"]["invsqrt_ms"]) - D(result["optimized"]["invsqrt_ms"]),
        D("3373.62"),
        "FIG-2/inverse-root saving",
    )
    match(
        D(result["optimized"]["update_ms"]) - D(result["baseline"]["update_ms"]),
        D(".3978"),
        "FIG-2/update increase",
    )
    return result


def draw_focus(focus, path):
    """Write Figure 2 as SVG at path using both frozen sides returned by focus_path.

    Draw the main path, incoming mask, delivered levels, ciphertexts and node fees
    in ms. The two sides must supply the named edges and a mask input to each merge.
    """
    root = ET.Element(
        "{" + SVG + "}svg",
        {
            "viewBox": "0 0 1050 665",
            "width": "1050",
            "height": "665",
            "font-family": "Arial, sans-serif",
            "fill": "#172e43",
        },
    )
    tag(root, "title").text = "Figure 2. Attention L5 path on the two frozen placements"
    defs = tag(root, "defs")
    marker = tag(
        defs,
        "marker",
        id="arrow",
        viewBox="0 0 10 10",
        refX=9,
        refY=5,
        markerWidth=6,
        markerHeight=6,
        orient="auto",
    )
    tag(marker, "path", d="M0 0L10 5L0 10z", fill="#006b70")
    tag(root, "rect", x=0, y=0, width=1050, height=665, fill="white")
    label(root, 24, 34, "Attention L5  |  First inverse square root", 23, font_weight="bold")
    label(
        root,
        24,
        62,
        "Main-path labels give the delivered level L and ciphertext count ct. Model fees are in milliseconds.",
        15,
    )
    for col, (side, d) in enumerate(focus.items()):
        x = 30 + 520 * col
        label(root, x, 101, side.capitalize(), 20, font_weight="bold")
        ys = [143 + 95 * i for i in range(len(d["nodes"]))]
        for i, (name, y) in enumerate(zip(d["nodes"], ys, strict=True)):
            tag(root, "rect", x=x, y=y, width=307, height=48, rx=5, fill="#f0f7f6", stroke="#56808b")
            label(root, x + 11, y + 20, name, 15, font_weight="bold")
            if name == "iter1_invsqrt_attn" or i == len(ys) - 1:
                value = d["invsqrt_ms"] if name == "iter1_invsqrt_attn" else d["update_ms"]
                label(root, x + 11, y + 39, f"Node cost {value} ms", 14)
            if i:
                e = d["edges"][i - 1]
                tag(
                    root,
                    "path",
                    d=f"M{x+90} {ys[i-1]+48} V{y-2}",
                    fill="none",
                    stroke="#006b70",
                    stroke_width=2,
                    marker_end="url(#arrow)",
                )
                label(root, x + 103, y - 17, f"L={e['level']}, ct={e['ciphertexts']}", 14)
        y = ys[-1]
        mask = next(e for e in d["merge_inputs"] if e["from"] == "mask_y_attn")
        label(root, x + 325, y - 16, "mask_y_attn", 14, font_weight="bold")
        label(root, x + 325, y + 4, f"L={mask['level']}, ct={mask['ciphertexts']}", 14)
        tag(
            root,
            "path",
            d=f"M{x+450} {y+20} H{x+310}",
            fill="none",
            stroke="#006b70",
            stroke_width=2,
            marker_end="url(#arrow)",
        )
        label(root, x, y + 73, "Update reads minimum incoming level " + str(d["update_input"]), 14)
    label(
        root,
        24,
        644,
        "Source: instructor baseline and saved shared-refresh CP-SAT placement for the same Attention graph.",
        14,
    )
    path.write_bytes(ET.tostring(root, encoding="utf-8", xml_declaration=True))


def draw_curves(rows, out):
    """Write fig-1.svg and fig-1.data.json in out from ordered frozen comparison rows.

    Plot baseline circles and optimized squares in model ms and keep the unrounded
    source rows. A missing or reordered level in either block fails the figure check.
    """
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    with plt.rc_context({"svg.fonttype": "none", "svg.hashsalt": "cs5491-final-curves"}):
        fig, axes = plt.subplots(1, 2, figsize=(9, 3.6), layout="constrained")
        for ax, mod in zip(axes, ("mlp", "attention"), strict=True):
            points = [r for r in rows if r["module"] == mod]
            match([r["l_init"] for r in points], list(range(15)), "FIG-1/" + mod + "/levels")
            for side, marker, color in (("baseline", "o", "#275786"), ("optimized", "s", "#007468")):
                ax.plot(
                    range(15),
                    [float(r[side + "_estimated_latency_ms"]) for r in points],
                    marker=marker,
                    markersize=4,
                    color=color,
                    markerfacecolor="white" if side == "baseline" else color,
                    label=side.capitalize(),
                )
            ax.set(
                title=mod.upper() if mod == "mlp" else "Attention",
                xlabel="Block input level",
                ylabel="Estimated latency (ms)",
                xticks=[0, 2, 4, 6, 8, 10, 12, 14],
            )
            ax.grid(axis="y", alpha=0.25)
            ax.legend()
        fig.savefig(out / "fig-1.svg", metadata={"Date": None, "Creator": "CS5491 placement analysis"})
        plt.close(fig)
    t3.write_json(
        out / "fig-1.data.json",
        {"unit": "ms", "baseline_marker": "circle", "optimized_marker": "square", "points": rows},
    )


def examples(conditions):
    """Return the model, shared-refresh, threshold and MLP examples for the report.

    Index conditions by case ID. Read the validated tiny shared-B1 solution; compare
    frozen optimized MLP L13/L14 and Attention L5/L6, with same-level baseline
    savings from the audit rows. Trace the MLP L0 baseline and L14 optimum for the
    conjugation example. Missing nodes or edges, wrong levels, charges or refresh
    locations fail the checks. The caller writes the returned evidence.
    """
    tiny_path = ROOT / "results/S3-OPT-001/tiny-examples.json"
    tiny = next(
        c for c in t3.read(tiny_path)["examples"] if c["id"] == "shared-refresh-different-drops"
    )
    a = tiny["validated"]["audit"]
    b = "s2_B1_s"
    match(
        tiny["solution"]["shared_refreshes"],
        [{"after": "s", "type": 1}],
        "SHARED-B1/one producer activation",
    )
    match(
        [(c["to"], c["inserted_nodes"]) for c in a["placement_chains"]],
        [("a", [b, "s2_M1_1_s"]), ("b", [b, "s2_M1_2_s"])],
        "SHARED-B1/chains",
    )
    match(
        (a["l_out"][b], a["n_b1"], D(a["node_latency_decimal_ms"][b]), D(a["latency_decimal_ms"])),
        (14, 4, D("4160.60"), D("6628.8055")),
        "SHARED-B1/costs",
    )
    for end, sw, lev in (("a", "s2_M1_1_s", 1), ("b", "s2_M1_2_s", 2)):
        match(
            (a["l_in"][end], a["l_out"][sw], D(a["node_latency_decimal_ms"][sw])),
            (lev, lev, D(0)),
            "SHARED-B1/" + end,
        )
    output = {
        "MODEL": {
            "allowed_chains": CHAIN_NAMES,
            "source": "docs/s2-method.md",
            "implementation": [
                "src/bootplacement/s2_model.py",
                "src/bootplacement/s2_placement.py",
                "src/bootplacement/s2_validation.py",
            ],
        },
        "SHARED-B1": {
            "input": str(tiny_path.relative_to(ROOT).as_posix()),
            "input_sha256": t3.digest(tiny_path),
            "nodes": tiny["validated"]["nodes"],
            "audit": a,
        },
    }
    for title, low, high, removed in (
        ("THRESH-MLP", "mlp-L13", "mlp-L14", "Conj_X_mlp"),
        ("THRESH-ATTN", "attention-L05", "attention-L06", "X_in_attn"),
    ):
        cases = [
            t3.read(ROOT / conditions[c]["inputs"]["frozen_optimized"]["path"]) for c in (low, high)
        ]
        shared = [
            {(r["after"], r["type"]) for r in case["solution"]["shared_refreshes"]} for case in cases
        ]
        match(
            (shared[0] - shared[1], shared[1] - shared[0]),
            ({(removed, 1)}, set()),
            title + "/removed refresh",
        )
        lo, hi = [conditions[c]["frozen"]["optimized"]["costs_ms"] for c in (low, high)]
        changes = {k: str(D(lo[k]) - D(hi[k])) for k in lo}
        match(
            D(changes["ordinary_ms"]),
            D("-2.24") if title == "THRESH-MLP" else D(0),
            title + "/ordinary",
        )
        match(D(changes["bootstrap1_ms"]), D("4160.6"), title + "/bootstrap1")
        output[title] = {
            "low": low,
            "high": high,
            "optimized_low_minus_high_ms": changes,
            "removed_B1_after": removed,
            "at_high_same_level_baseline_minus_optimized_ms": conditions[high]["row"]["saving_ms"],
        }
    observations = []
    for cid, side in (("mlp-L00", "baseline"), ("mlp-L14", "optimized")):
        obj = t3.read(ROOT / conditions[cid]["inputs"]["frozen_" + side]["path"])
        audit = obj["independent_audit"] if side == "baseline" else obj["validated"]["audit"]
        # The audit lists only expanded chains. A direct delivery must exist as an actual edge.
        chain = next(
            (
                c
                for c in audit["placement_chains"]
                if (c["from"], c["to"]) == ("Conj_X_mlp", "Mul_mask_mlp")
            ),
            {"from": "Conj_X_mlp", "to": "Mul_mask_mlp", "inserted_nodes": []},
        )
        match(bool(chain["inserted_nodes"]), side == "baseline", "EXAMPLE-MLP/" + cid)
        first = next(
            e
            for e in audit["edge_levels"]
            if e["from"] == "Conj_X_mlp" and e["to"] == (chain["inserted_nodes"] or ["Mul_mask_mlp"])[0]
        )
        match(first["ciphertexts"], 4, "EXAMPLE-MLP/ciphertexts")
        match(
            first["level"],
            0 if side == "baseline" else 14,
            "EXAMPLE-MLP/" + cid + "/conjugation output",
        )
        observations.append({"case": cid, "side": side, "chain": chain, "first_edge": first})
    output["EXAMPLE-MLP"] = observations
    return output


def generate(audit, out):
    """Write report data into a fresh output directory from the full 30-condition audit.

    Use frozen baseline and optimized placements for Tables 1–3 and Figures 1–2.
    Keep the fresh and frozen solver seconds and memory observations separate.
    Write comparison.csv, tables/, figures/, observations.json and the 84-entry
    index.json. Return counts, the checked Table 3 and resource summaries. An
    incomplete or misordered grid, inconsistent evidence or existing tables/ or
    figures/ directory stops generation.
    """
    match(len(audit["conditions"]), 30, "report-data/full audit condition count")
    conditions = {c["case_id"]: c for c in audit["conditions"]}
    rows = [c["row"] for c in conditions.values()]
    match(
        list(conditions),
        [f"{m}-L{i:02}" for m in ("mlp", "attention") for i in range(15)],
        "report-data/full ordered grid",
    )
    # A correct outer case label alone cannot establish the row or either source.
    _, frozen_rows, _, checks, sources, *_ = t3.load_inputs()
    for cid, row, source in zip(conditions, frozen_rows, sources, strict=True):
        condition = conditions[cid]
        match(condition["row"], row, f"report-data/{cid}/row")
        baseline = {"path": f"results/S1-BL-001/cases/{cid}.json",
                    "sha256": checks[cid]["baseline_case_sha256"]}
        optimized = {"path": source["case"], "sha256": source["case_sha256"]}
        for side, expected in (("baseline", baseline), ("optimized", optimized)):
            match(condition["inputs"]["frozen_" + side], expected, f"report-data/{cid}/frozen_{side}")
            frozen = condition["frozen"][side]
            location = f"report-data/{cid}/frozen/{side}"
            for _, key in CATEGORIES:
                field = "estimated_latency_ms" if key == "total_ms" else key
                match(D(frozen["costs_ms"][key]), D(row[side + "_" + field]), location + "/" + key)
            for key in METRICS:
                match(frozen["metrics"][key], row[side + "_" + key], location + "/" + key)
    tables, figures = out / "tables", out / "figures"
    tables.mkdir()
    figures.mkdir()
    t3.write_csv(out / "comparison.csv", rows)
    table2 = []
    for mod, low, high in (("mlp", 0, 13), ("mlp", 14, 14), ("attention", 0, 5), ("attention", 6, 14)):
        subset = [r for r in rows if r["module"] == mod and low <= r["l_init"] <= high]
        for r in subset:
            expected = D("28129.6897") + D(".16") * r["l_init"] if mod == "mlp" else D("53558.1718")
            match(
                D(r["baseline_estimated_latency_ms"]), expected, "TABLE-2/" + r["case_id"] + "/baseline"
            )
        fields = (
            "baseline_n_b1",
            "baseline_n_b2",
            "optimized_n_b1",
            "optimized_n_b2",
            "optimized_estimated_latency_ms",
        )
        common = {k: subset[0][k] for k in fields}
        for r in subset:
            match({k: r[k] for k in fields}, common, "TABLE-2/" + r["case_id"])
        percentages = [D(r["reduction_percent"]) for r in subset]
        table2.append(
            {
                "module": mod,
                "first_level": low,
                "last_level": high,
                **common,
                "minimum_reduction_percent": f"{min(percentages):.4f}",
                "maximum_reduction_percent": f"{max(percentages):.4f}",
            }
        )
    t3.write_csv(tables / "table-2.csv", table2)
    l5 = conditions[TABLE3_CASE]
    with (tables / "table-3.csv").open("w", newline="", encoding="utf-8") as stream:
        w = csv.writer(stream)
        w.writerow(HEADERS)
        w.writerows(fees(l5))
    t3.write_json(
        tables / "table-3.data.json",
        {
            "unit": "ms",
            "case": l5["row"]["case_id"],
            "meaning": TABLE3_MEANING,
            "difference": "Baseline minus optimized",
        },
    )
    observations = examples(conditions)
    observations["TABLE-3"] = verify_table3(tables, l5)
    t3.write_json(tables / "table-1.json", observations["MODEL"])
    focus = focus_path(l5)
    t3.write_json(figures / "fig-2.data.json", focus)
    draw_focus(focus, figures / "fig-2.svg")
    draw_curves(rows, figures)
    for source in ("frozen", "fresh"):
        observations.setdefault("RESOURCES", {})[source] = {
            "solver_wall_seconds_sum": str(
                sum(D(str(c[source]["optimized"]["solver_seconds"])) for c in conditions.values())
            ),
            "optimizer_sampled_peak_rss_bytes": max(
                c[source]["optimized"]["memory"]["sampled_peak_rss_bytes"] for c in conditions.values()
            ),
        }
    match(
        f"{D(observations['RESOURCES']['frozen']['solver_wall_seconds_sum']):.7f}",
        "10.6562887",
        "RESOURCES/historical solve total",
    )
    match(
        observations["RESOURCES"]["frozen"]["optimizer_sampled_peak_rss_bytes"],
        123621376,
        "RESOURCES/historical peak",
    )
    observations.update(
        {"PROTOCOL": t3.read(t3.SOURCE / "protocol.json"), "FIG-2": focus, "TABLE-2": table2}
    )
    t3.write_json(out / "observations.json", observations)
    locations = t3.read(ROOT / "docs/report-map.json")["entries"]
    for entry in locations:
        key = entry["id"]
        if key.startswith("COND-") or key in ("METRICS", "BOUND"):
            target = "comparison.csv"
        elif key.startswith(("PAIR-", "FULL-")):
            case_id = key.split("-", 1)[1]
            sides = ("baseline", "optimized")
            if key.startswith("FULL-"):
                case_id, side = case_id.rsplit("-", 1)
                sides = (side,)
            target = "repository: results/final/diagrams/index.html#" + case_id
            entry["sides"] = {
                side: {"svg": f"results/final/diagrams/{case_id}/{side}.svg",
                       "labels": f"results/final/diagrams/{case_id}/{side}.data.json",
                       "input": conditions[case_id]["inputs"]["frozen_" + side]} for side in sides
            }
        elif key in ("TABLE-2", "TABLE-3"):
            target = "tables/" + key.lower() + ".csv"
        elif key in ("FIG-1", "FIG-2"):
            target = "figures/" + key.lower() + ".svg"
        elif key in observations:
            target = "observations.json#" + key
        elif key == "REPRO":
            target = (
                "repository: reports/milestone/versions/M-D2-ID-v1/reproduction-formal-comparison.csv"
            )
        elif key == "REFERENCES":
            target = "repository: THIRD_PARTY_NOTICES.md; docs/report-results.md"
        else:
            target = "repository: docs/report-results.md"
        entry["evidence"] = target
    match(len({e["id"] for e in locations}), 84, "report map/unique keys")
    t3.write_json(
        out / "index.json",
        {"candidate_commit": audit["candidate_commit"], "candidate_tree": audit["candidate_tree"],
         "unit": "ms for model costs and seconds for solver wall time", "entries": locations},
    )
    return {
        "figures": 2,
        "tables": 3,
        "condition_rows": 30,
        "report_ids": len(locations),
        "table3": observations["TABLE-3"],
        "resources": observations["RESOURCES"],
    }
