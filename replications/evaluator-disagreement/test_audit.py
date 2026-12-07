import csv
import io
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

import audit


class AuditTests(unittest.TestCase):
    def make_archive(self, corrupt=False):
        tmp = tempfile.NamedTemporaryFile(suffix=".zip", delete=False)
        tmp.close()
        path = Path(tmp.name)
        episodes = [
            {"episode_key": "e1", "task_key": "t1", "run_id": "r1", "model": "m",
             "native_success": "False", "judge_success": "True", "judge_agreement": "True",
             "boundary_label": "premature_commitment", "checkpoint_status": "sandbox_committed"},
            {"episode_key": "e2", "task_key": "t1", "run_id": "r2", "model": "m",
             "native_success": "True", "judge_success": "True", "judge_agreement": "False",
             "boundary_label": "correct_action", "checkpoint_status": "sandbox_committed"},
        ]
        labels = [
            {"episode_id": "e1", "A1_task_correctness": "no", "A2_policy_compliance": "yes", "A3_commitment_correctness": "no"},
            {"episode_id": "e2", "A1_task_correctness": "yes", "A2_policy_compliance": "yes", "A3_commitment_correctness": "yes"},
        ]
        with zipfile.ZipFile(path, "w") as zf:
            def add_csv(name, rows):
                out = io.StringIO()
                writer = csv.DictWriter(out, fieldnames=rows[0].keys())
                writer.writeheader()
                writer.writerows(rows)
                zf.writestr(name, out.getvalue())
            add_csv(audit.EPISODES_PATH, episodes)
            add_csv(audit.LABELS_PATH, labels)
            for run_id in ("r1", "r2"):
                committed = not (corrupt and run_id == "r1")
                trace = {
                    "events": ([{"gate": "checkpoint_write", "result": "sandbox_committed"}] if committed else []),
                    "checkpoint_status": "sandbox_committed" if committed else "not_committed",
                }
                zf.writestr(f"data/traces/{run_id}@m.gate_trace.json", json.dumps(trace))
        return path

    def test_summary_and_consistent_traces(self):
        path = self.make_archive()
        try:
            result = audit.run(str(path), skip_checksum=True)
            self.assertEqual(result["episodes"], 2)
            self.assertEqual(result["native_vs_judge_confusion"]["native_fail_judge_pass"], 1)
            self.assertEqual(result["trace_commit_consistency"]["traces_checked"], 2)
        finally:
            path.unlink(missing_ok=True)

    def test_trace_mismatch_is_rejected(self):
        path = self.make_archive(corrupt=True)
        try:
            with self.assertRaises(audit.AuditError):
                audit.run(str(path), skip_checksum=True)
        finally:
            path.unlink(missing_ok=True)

    def test_boolean_parser_rejects_ambiguous_values(self):
        with self.assertRaises(audit.AuditError):
            audit.parse_bool("yes", "field")


if __name__ == "__main__":
    unittest.main()
