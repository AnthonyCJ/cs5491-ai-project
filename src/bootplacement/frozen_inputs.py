"""Locate historical input bytes separately from the active Final checker."""

from pathlib import Path


def historical_input(root: Path, relative: str) -> Path:
    """Return the local Path for a repository-relative name in the original T2 manifest.

    The recorded checker resolves to its byte-preserved archive. Other entries
    resolve under root; an escaping path raises ValueError. Callers hash the
    returned file to check it against the original manifest.
    """
    if relative == "experiments/t2_formal_check.py":
        relative = "archive/t2/t2_formal_check.py"
    path = (root / relative).resolve()
    if not path.is_relative_to(root):
        raise ValueError(f"Frozen input escaped repository: {relative}")
    return path
