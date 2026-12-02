"""Run the fixed-report checks and produce portable tables, figures and complete diagram pairs."""

import argparse
from datetime import datetime, timezone
from importlib import metadata
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
from time import perf_counter

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("MPLCONFIGDIR", str(ROOT / ".cache/matplotlib"))
sys.path[:0] = [str(ROOT / "analysis"), str(ROOT / "src"), str(ROOT / "experiments")]
import generate_t3 as t3
from final_audit import identify, match, run_audit
from final_diagrams import draw_pairs
from final_report_data import TABLE3, TABLE3_CASE, generate, verify_table3


def revision(ref):
    """Resolve a Git revision expression in the grading checkout and return its full object ID.

    Git must resolve ref, such as HEAD or HEAD^{tree}, in this repository.
    """
    return subprocess.check_output(
        [
            "git",
            "--no-optional-locks",
            "-c",
            "safe.directory=" + ROOT.as_posix(),
            "-C",
            str(ROOT),
            "rev-parse",
            ref,
        ],
        text=True,
    ).strip()


def parser():
    """Build the command parser for input checks, audits, report data and frozen diagrams.

    Parsing requires a fresh-output path for generators and a selection for audits
    and diagrams. check-report reads an existing audit and report directory.
    """
    args = argparse.ArgumentParser(description=__doc__)
    subs = args.add_subparsers(dest="command", required=True)
    for name in ("preflight", "audit", "report-data", "diagrams", "check-report"):
        sub = subs.add_parser(name)
        if name in ("audit", "diagrams"):
            selection = sub.add_mutually_exclusive_group(required=True)
            selection.add_argument("--all", action="store_true")
            selection.add_argument("--case", metavar="BLOCK-LNN")
        if name == "audit":
            sub.add_argument("--fresh-root", required=True, type=Path)
            sub.add_argument("--baseline-root", required=True, type=Path)
        if name in ("report-data", "check-report"):
            sub.add_argument("--audit", required=True, type=Path)
        if name == "check-report":
            sub.add_argument("--report", required=True, type=Path)
        if name == "diagrams":
            sub.add_argument("--source", required=True, choices=["frozen"])
        if name != "check-report":
            sub.add_argument("--out", required=True, type=Path)
    return args


def preflight():
    """Return interpreter, dependency and frozen-input evidence for this checkout.

    Read the installed versions and the pinned teacher, T2 inputs and artifacts.
    A missing dependency, hash or version mismatch stops verification before solving.
    """
    packages = {}
    for line in (ROOT / "requirements-s2.txt").read_text(encoding="utf-8-sig").splitlines():
        if "==" in line:
            name, expected = line.strip().split("==")
            actual = metadata.version(name)
            match(actual, expected, "requirements-s2.txt/" + name)
            packages[name] = actual
    match(platform.python_version(), "3.13.9", "CPython version")
    match(
        identify(ROOT / "vendor/dag_builder.py")["sha256"],
        "47a63fd1698da64731f8b9e77067f3ef7e0889534c4e7659bb7fc113ce97acee",
        "instructor input",
    )
    *_, nfiles, ninputs = t3.load_inputs()
    return {
        "python": platform.python_version(),
        "platform": platform.platform(),
        "architecture": platform.machine(),
        "packages": packages,
        "lock": identify(ROOT / "requirements-s2.txt"),
        "teacher": identify(ROOT / "vendor/dag_builder.py"),
        "frozen_files_checked": nfiles,
        "frozen_inputs_checked": ninputs,
        "versions_checked": len(packages),
    }


def main():
    """Run one public command from the grading root using the checked-out commit and tree.

    Audit joins fresh runs to frozen placements. Generators write new directories
    and receipts; check-report reads an existing audit and prints the verified
    Table 3 fields. Wrong revisions, missing inputs or failed checks return a
    nonzero process exit through the CLI.
    """
    args = parser().parse_args()
    if Path.cwd().resolve() != ROOT:
        raise ValueError("Run from the grading repository root.")
    start = perf_counter()
    commit, tree = revision("HEAD"), revision("HEAD^{tree}")
    if args.command == "check-report":
        audit = t3.read(args.audit)
        match(audit["candidate_commit"], commit, TABLE3 + " / audit/candidate_commit")
        match(audit["candidate_tree"], tree, TABLE3 + " / audit/candidate_tree")
        selected = [c for c in audit["conditions"] if c.get("case_id") == TABLE3_CASE]
        match(len(selected), 1, TABLE3 + " / audit/case_id count for " + TABLE3_CASE)
        result = verify_table3(args.report / "tables", selected[0])
        observations = args.report / "observations.json"
        if (args.report / "index.json").exists() or (args.report / "receipt.json").exists():
            match(observations.is_file(), True, TABLE3 + " / published/observations.json")
        if observations.is_file():
            match(t3.read(observations).get("TABLE-3"), result, TABLE3 + " / published")
        print(
            f"TABLE-3 | {result['case']} | saving {result['signed_saving_ms']} {result['unit']} | "
            f"{result['percentage_4dp']}% | {result['difference']}"
        )
        return
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    if args.command == "preflight":
        result = preflight()
    elif args.command == "audit":
        result = run_audit(args.fresh_root.resolve(), args.baseline_root.resolve(), commit, args.case)
        result.update(candidate_commit=commit, candidate_tree=tree)
        t3.write_json(out / "audit.json", result)
        result = {"conditions": len(result["conditions"]), "audit": identify(out / "audit.json")}
    elif args.command == "report-data":
        audit = t3.read(args.audit)
        match(audit["candidate_commit"], commit, "report-data/audit commit")
        match(audit["candidate_tree"], tree, "report-data/audit tree")
        result = generate(audit, out)
        result["audit"] = identify(args.audit)
    else:
        sides = draw_pairs(out, args.case)
        result = {"paired_conditions": len(sides) // 2, "sides": sides}
    receipt = {
        "command": sys.argv[1:],
        "commit": commit,
        "tree": tree,
        "ended_utc": datetime.now(timezone.utc).isoformat(),
        "elapsed_seconds": perf_counter() - start,
        "time_scope": "Command body after interpreter and imports, includes inputs and outputs before receipt.",
        **result,
    }
    t3.write_json(out / "receipt.json", receipt)
    print(
        f"{args.command} passed in {receipt['elapsed_seconds']:.3f} s. Receipt: {args.out/'receipt.json'}"
    )


if __name__ == "__main__":
    main()
