"""Regression checks for the case, placement and units on a teacher's grading path."""
import hashlib
import json
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / name) for name in ("analysis", "src", "experiments")]
import check_t3
from final_audit import graph, identify
from final_diagrams import verify_side


class GradingLabelTests(unittest.TestCase):
    def test_t3_curve_module_is_checked_after_file_integrity(self):
        source = ROOT / "results/T3-ANALYSIS-20261005-001"
        with TemporaryDirectory() as directory:
            package = Path(directory) / "t3"
            shutil.copytree(source, package)
            relative = "figures/comparison-mlp.data.json"
            curve = package / relative
            data = json.loads(curve.read_bytes())
            data["module"] = "attention"
            curve.write_text(json.dumps(data), encoding="utf-8")
            manifest = package / "generated.sha256.json"
            hashes = json.loads(manifest.read_bytes())
            hashes["files"][relative] = hashlib.sha256(curve.read_bytes()).hexdigest()
            manifest.write_text(json.dumps(hashes), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "mlp curve module"):
                check_t3.verify(package)

    def test_complete_graph_labels_match_source_and_display(self):
        cid, side = "mlp-L14", "optimized"
        directory = ROOT / "results/final/diagrams" / cid
        data = json.loads((directory / "optimized.data.json").read_bytes())
        original = ROOT / data["input"]["path"]
        placement = graph(json.loads(original.read_bytes()), side)
        svg_text = (directory / "optimized.svg").read_text(encoding="utf-8")
        with TemporaryDirectory() as temporary:
            labels, image = Path(temporary) / "labels.json", Path(temporary) / "graph.svg"
            for field, changes, svg in (
                ("labels/case_id", {"case_id": "mlp-L13"}, svg_text),
                ("labels/side", {"side": "baseline"}, svg_text),
                ("display/latency", {}, svg_text.replace("21,911.5924 ms", "21,911.5924 s", 1)),
            ):
                with self.subTest(field=field):
                    labels.write_text(json.dumps({**data, **changes}), encoding="utf-8")
                    image.write_text(svg, encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, field):
                        verify_side(image, labels, cid, side, placement, identify(original))
