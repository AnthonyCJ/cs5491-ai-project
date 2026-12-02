"""Load the byte-verified course handout without running its demonstration."""

import hashlib
import importlib.util
from pathlib import Path

REFERENCE_SHA256 = "47a63fd1698da64731f8b9e77067f3ef7e0889534c4e7659bb7fc113ce97acee"
ROOT = Path(__file__).resolve().parents[2]


def load_reference():
    """Read vendor/dag_builder.py, verify its SHA-256 against the calibrated instructor
    handout, then return the imported module for graph generation and scoring. A changed
    file raises ValueError before import. Read or import errors propagate.
    """
    path = ROOT / "vendor" / "dag_builder.py"
    if hashlib.sha256(path.read_bytes()).hexdigest() != REFERENCE_SHA256:
        raise ValueError("Course handout checksum differs from the calibrated version")
    spec = importlib.util.spec_from_file_location("course_dag_builder", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
