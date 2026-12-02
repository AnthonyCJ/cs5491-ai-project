"""Locate historical input bytes separately from the active Final checker."""

from pathlib import Path

ARCHIVED_MODULES = {
    "src/bootplacement/audit.py", "src/bootplacement/cli.py",
    "src/bootplacement/reference.py", "src/bootplacement/s2_model.py",
    "src/bootplacement/s2_placement.py", "src/bootplacement/s2_runner.py",
    "src/bootplacement/s2_validation.py", "src/bootplacement/s3_runner.py",
}


def historical_input(root: Path, relative: str) -> Path:
    """Resolve a file recorded in the original S1, S2 or T2 source manifests.

    For revised modules and the original T2 checker, return the preserved source
    path. Other entries resolve under root. An escaping path raises ValueError.
    The caller verifies the exact bytes against the historical manifest. Fresh
    run fingerprints always describe the active implementations.
    """
    if relative == "experiments/t2_formal_check.py":
        relative = "archive/t2/t2_formal_check.py"
    elif relative in ARCHIVED_MODULES:
        relative = "archive/t2/" + relative
    path = (root / relative).resolve()
    if not path.is_relative_to(root):
        raise ValueError(f"Frozen input escaped repository: {relative}")
    return path
