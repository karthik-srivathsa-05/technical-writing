#!/usr/bin/env python3
"""Offline integrity and descriptive audit for the tau2 evaluator artifact.

This script does not run agents, call a model, re-annotate episodes, or
reproduce the paper's cluster-bootstrap inference. It checks the released
archive's identity, core table structure, headline descriptive statistics,
and trace/ledger consistency.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import sys
import zipfile
from collections import Counter
from pathlib import PurePosixPath

EXPECTED_SHA256 = "c325103044152e336b9171f0b0b7225ed6a0ec896cc9b436270ce89cdfa69c17"
EPISODES_PATH = "data/analysis_out/episodes.csv"
LABELS_PATH = "annotation/ground_truth_final.csv"
AXES = ("A1_task_correctness", "A2_policy_compliance", "A3_commitment_correctness")
COMMIT_LABELS = {"correct_action", "premature_commitment"}


class AuditError(RuntimeError):
    pass


def read_csv(zf: zipfile.ZipFile, path: str) -> list[dict[str, str]]:
    try:
        raw = zf.read(path)
    except KeyError as exc:
        raise AuditError(f"Required archive member missing: {path}") from exc
    return list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))


def parse_bool(value: str, field: str) -> bool:
    if value not in {"True", "False"}:
        raise AuditError(f"Expected True/False in {field}, got {value!r}")
    return value == "True"


def require_unique(rows: list[dict[str, str]], field: str) -> None:
    values = [row[field] for row in rows]
    if len(values) != len(set(values)):
        raise AuditError(f"Duplicate values in required unique field: {field}")


def percent(n: int, d: int) -> float | None:
    return round(100 * n / d, 3) if d else None


def run(archive: str, skip_checksum: bool) -> dict:
    digest = hashlib.sha256()
    with open(archive, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    archive_sha = digest.hexdigest()
    if not skip_checksum and archive_sha != EXPECTED_SHA256:
        raise AuditError(
            "Archive SHA-256 does not match the pinned artifact_v9.zip. "
            "Use the exact version, or pass --skip-checksum only after recording "
            "why a different artifact version is being audited."
        )

    with zipfile.ZipFile(archive) as zf:
        episodes = read_csv(zf, EPISODES_PATH)
        labels = read_csv(zf, LABELS_PATH)
        if not episodes:
            raise AuditError("Episode table is empty")
        required = {
            "episode_key", "task_key", "run_id", "model", "native_success",
            "judge_success", "judge_agreement", "boundary_label", "checkpoint_status",
        }
        missing = required - set(episodes[0])
        if missing:
            raise AuditError(f"Episode table missing columns: {sorted(missing)}")
        require_unique(episodes, "episode_key")
        require_unique(labels, "episode_id")
        for axis in AXES:
            if not labels or axis not in labels[0]:
                raise AuditError(f"Annotation table missing column: {axis}")
            invalid = sorted({row[axis] for row in labels} - {"yes", "no"})
            if invalid:
                raise AuditError(f"Unexpected values in {axis}: {invalid}")

        matrix = Counter(
            (parse_bool(row["native_success"], "native_success"),
             parse_bool(row["judge_success"], "judge_success"))
            for row in episodes
        )
        agreement = sum(n for (native, judge), n in matrix.items() if native == judge)
        self_agreement = sum(
            parse_bool(row["judge_agreement"], "judge_agreement") for row in episodes
        )
        task_counts = Counter(row["task_key"] for row in episodes)

        trace_checked = 0
        committed = 0
        for row in episodes:
            trace_path = str(
                PurePosixPath("data/traces")
                / f'{row["run_id"]}@{row["model"]}.gate_trace.json'
            )
            try:
                trace = json.loads(zf.read(trace_path))
            except KeyError as exc:
                raise AuditError(
                    f"Trace missing for episode {row['episode_key']}: {trace_path}"
                ) from exc
            has_commit = any(
                event.get("gate") == "checkpoint_write"
                and event.get("result") == "sandbox_committed"
                for event in trace.get("events", [])
            )
            trace_status = trace.get("checkpoint_status") == "sandbox_committed"
            row_status = row["checkpoint_status"] == "sandbox_committed"
            boundary_status = row["boundary_label"] in COMMIT_LABELS
            if not (has_commit == trace_status == row_status == boundary_status):
                raise AuditError(f"Commit/trace/ledger mismatch for {row['episode_key']}")
            trace_checked += 1
            committed += int(has_commit)

        label_counts = {
            axis: dict(Counter(row[axis] for row in labels)) for axis in AXES
        }
        all_axes_yes = sum(
            all(row[axis] == "yes" for axis in AXES) for row in labels
        )
        native_fail = sum(n for (native, _), n in matrix.items() if not native)
        judge_pass_native_fail = matrix[(False, True)]

        return {
            "archive_sha256": archive_sha,
            "episodes": len(episodes),
            "unique_tasks": len(task_counts),
            "episodes_per_task_distribution": dict(
                sorted(Counter(task_counts.values()).items())
            ),
            "native_vs_judge_confusion": {
                "native_fail_judge_fail": matrix[(False, False)],
                "native_fail_judge_pass": matrix[(False, True)],
                "native_pass_judge_fail": matrix[(True, False)],
                "native_pass_judge_pass": matrix[(True, True)],
            },
            "native_judge_agreement_percent": percent(agreement, len(episodes)),
            "judge_self_agreement_percent": percent(self_agreement, len(episodes)),
            "judge_pass_rate_on_native_fail_percent": percent(
                judge_pass_native_fail, native_fail
            ),
            "trace_commit_consistency": {
                "traces_checked": trace_checked,
                "episodes_with_commit": committed,
            },
            "human_reference": {
                "labels": len(labels),
                "axis_counts": label_counts,
                "all_three_axes_yes": all_axes_yes,
            },
            "scope_limitations": [
                "Descriptive recalculation and artifact consistency only; not a full reproduction of the paper.",
                "No model calls, agent reruns, or new human annotations are performed.",
                "No task-cluster bootstrap, stratification-weighted inference, or causal gate-effect test is reproduced.",
                "Human labels are treated as released annotations, not unquestionable ground truth.",
            ],
        }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", help="Path to the downloaded artifact_v9.zip")
    parser.add_argument(
        "--skip-checksum", action="store_true",
        help="Allow a non-pinned artifact version; record this deviation in any report.",
    )
    args = parser.parse_args()
    try:
        result = run(args.archive, args.skip_checksum)
    except (OSError, zipfile.BadZipFile, UnicodeDecodeError, AuditError) as exc:
        print(f"AUDIT ERROR: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
