"""Locate historical input bytes separately from the active Final checker."""

from pathlib import Path


def historical_input(root: Path, relative: str) -> Path:
    """Resolve one path in the original T2 manifest, rejecting paths outside the repository."""
    if relative == "experiments/t2_formal_check.py":
        relative = "archive/t2/t2_formal_check.py"
    path = (root / relative).resolve()
    if not path.is_relative_to(root):
        raise ValueError(f"Frozen input escaped repository: {relative}")
    return path
