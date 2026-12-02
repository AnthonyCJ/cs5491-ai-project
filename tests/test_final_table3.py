"""Regression tests for the identities and signed costs printed for report Table 3."""

import csv
from copy import deepcopy
import json
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / directory) for directory in ("analysis", "src", "experiments")]
import generate_t3 as t3
from final_report_data import verify_table3


class Table3Tests(unittest.TestCase):
    """Compare a copy of the distributed fee table with the audited Attention L5 placements."""

    @classmethod
    def setUpClass(cls):
        _, rows, cases, checks, *_ = t3.load_inputs()
        cid = "attention-L05"
        row = next(r for r in rows if r["case_id"] == cid)
        check = checks[cid]
        cls.audit_condition = {
            "case_id": cid, "row": row,
            "frozen": {
                "baseline": {"costs_ms": check["baseline_costs"], "metrics": check["baseline_audit"]},
                "optimized": {"costs_ms": check["current_costs"], "metrics": cases[cid]["validated"]["audit"]},
            },
        }

    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.tables = Path(folder.name)
        for name in ("table-3.csv", "table-3.data.json"):
            shutil.copyfile(ROOT / "results/final/report/tables" / name, self.tables / name)
        self.condition = deepcopy(self.audit_condition)

    def test_original_named_table_and_direction(self):
        result = verify_table3(self.tables, self.condition)
        self.assertEqual((result["case"], result["difference"], result["signed_saving_ms"], result["unit"]),
                         ("attention-L05", "Baseline minus optimized", "7859.9054", "ms"))
        self.assertEqual((result["B1_ciphertexts"], result["B2_pairs"], result["course_refresh_counts"]),
                         ([9, 10], [8, 8], [17, 18]))

    def test_each_refresh_metric_must_match_its_side_and_named_row(self):
        for side in ("baseline", "optimized"):
            for field in ("n_b1", "n_b2", "n_bootstrap"):
                for source in ("frozen", "row"):
                    with self.subTest(side=side, field=field, source=source):
                        condition = deepcopy(self.condition)
                        if source == "frozen":
                            condition["frozen"][side]["metrics"][field] += 1
                        else:
                            condition["row"][side + "_" + field] += 1
                        with self.assertRaisesRegex(ValueError, f"report §3 p. 4 Table 3 / {side}/{field}"):
                            verify_table3(self.tables, condition)

    def test_metadata_must_describe_the_audited_comparison(self):
        path = self.tables / "table-3.data.json"
        valid = json.loads(path.read_text(encoding="utf-8"))
        for key, wrong in (("case", "attention-L06"), ("difference", "Optimized minus baseline"), ("unit", "s")):
            with self.subTest(field=key):
                path.write_text(json.dumps({**valid, key: wrong}), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "report §3 p. 4 Table 3 / " + key):
                    verify_table3(self.tables, self.condition)

    def test_condition_and_comparison_row_must_identify_the_report_case(self):
        for scope, key, wrong in (("condition", "case_id", "attention-L06"), ("row", "case_id", "attention-L06"),
                                  ("row", "module", "mlp"), ("row", "l_init", 6), ("row", "saving_ms", "-7859.9054")):
            with self.subTest(scope=scope, field=key):
                condition = deepcopy(self.condition)
                target = condition if scope == "condition" else condition["row"]
                target[key] = wrong
                with self.assertRaisesRegex(ValueError, "report §3 p. 4 Table 3 / audit.*" + key):
                    verify_table3(self.tables, condition)

    def test_columns_and_ordinary_fee_values_keep_their_side(self):
        path = self.tables / "table-3.csv"
        with path.open(encoding="utf-8", newline="") as stream:
            original = list(csv.reader(stream))
        for i, field in ((0, "column headers"), (1, "Ordinary operators / Baseline")):
            with self.subTest(field=field):
                rows = deepcopy(original)
                rows[i][1], rows[i][2] = rows[i][2], rows[i][1]
                with path.open("w", encoding="utf-8", newline="") as stream:
                    csv.writer(stream).writerows(rows)
                with self.assertRaisesRegex(ValueError, "report §3 p. 4 Table 3 / " + field):
                    verify_table3(self.tables, self.condition)
