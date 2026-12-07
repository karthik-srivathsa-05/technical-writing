# Independent artifact audit: agent evaluator disagreement

## Purpose

This is a small, offline audit harness for the public replication package accompanying:

Sungbin Im, [*When Evaluators of AI Agents Disagree: An Empirical Study of Native Scoring, LLM Judges, and Commit-Boundary Checks on tau2-bench*](https://arxiv.org/abs/2611.14581), arXiv:2611.14581 (2026).

The paper reports 2,160 agent episodes, four automatic evaluators, and a 120-episode human-labelled reference sample. Its central empirical question is whether native benchmark scoring and transcript-based LLM judging can be treated as interchangeable.

This audit does **not** claim to reproduce the paper. Its deliberately narrower purpose is to independently check the released artifact's identity, core descriptive counts, and consistency between episode summaries and recorded commit traces before attempting a deeper reanalysis.

## Why start with an artifact audit?

A reproduction should not begin by trusting a table in a paper or running the authors' analysis script unchanged. First establish that the input archive is the intended version, that identifiers and denominators are coherent, and that the summarized episode fields agree with the underlying traces.

The checks here are intentionally modest:

1. Verify the archive SHA-256 against the pinned artifact version.
2. Check required columns and uniqueness of episode and annotation identifiers.
3. Recalculate the native-score / judge confusion matrix and simple agreement rates.
4. Check whether the commit event in each trace agrees with the episode's checkpoint status and boundary label.
5. Summarise the released human labels without treating them as unquestionable ground truth.

## Obtain the artifact

Download the versioned archive from Zenodo:

- [Replication package record (DOI 10.5281/zenodo.23683806)](https://doi.org/10.5281/zenodo.23683806)
- [Pinned artifact_v9.zip download](https://zenodo.org/api/records/23683806/files/artifact_v9.zip/content)

The script pins the archive SHA-256 to:

```text
c325103044152e336b9171f0b0b7225ed6a0ec896cc9b436270ce89cdfa69c17
```

If the archive checksum differs, stop and resolve the version discrepancy. Do not silently accept a different archive. The `--skip-checksum` flag exists only for an explicitly documented version audit.

## Run

Python 3.10+; standard library only.

```bash
python -m unittest -v
python audit.py /path/to/artifact_v9.zip > audit-output.json
```

For a different archive version, only after recording its provenance:

```bash
python audit.py /path/to/other-version.zip --skip-checksum
```

A successful run emits a JSON summary. A structural mismatch, missing trace, duplicate key, or checksum mismatch exits non-zero.

## Interpretation and limits

This is an **artifact-integrity and descriptive-recalculation check**, not an independent reproduction of all reported findings.

It does not:
- rerun tau2-bench episodes or query any model;
- independently annotate episodes or adjudicate disagreements;
- reproduce stratified sampling weights or task-cluster bootstrap confidence intervals;
- reproduce the gate-intervention analysis or its causal interpretation;
- establish that the released human labels are objectively correct.

A matching checksum proves that the bytes match the pinned archive, not that the archive is complete or that the paper's methods are valid. A trace/summary consistency check can expose internal inconsistencies, but consistency alone does not establish construct validity.

## Research questions for a subsequent audit

Only after the archive checks pass should a deeper analysis proceed. Priority questions:

1. **Sampling and weighting:** Can the 120 human-labelled episodes be mapped to the stated strata and sampling weights without ambiguity? Do the weighted estimates reproduce the paper's tables?
2. **Annotation reliability:** What do the two annotators' pre-adjudication labels show by axis? How sensitive are conclusions to adjudication and to the policy-compliance axis, where the paper reports weaker agreement?
3. **Cluster-aware uncertainty:** Can the published task-cluster bootstrap intervals be regenerated from the released episode-level records?
4. **Construct validity:** The boundary evaluator checks whether a write was expected and whether one occurred. It cannot establish that the write's content was correct. How much of its apparent agreement is specific to this narrow commitment construct?
5. **External validity:** Which conclusions plausibly transfer beyond tau2-bench's airline and retail domains, and which depend on their task and policy distributions?

These are questions to investigate, not pre-judged defects or claims of novelty.

The archive checksum used above was reported by a third-party artifact recheck, which states that it matched Zenodo's metadata. That report also publishes independently recalculated descriptive counts. It is not the paper's authorship record or a peer-reviewed replication, and this repository has not independently downloaded or verified the archive. The checksum and any reference totals must therefore be treated as provisional audit sentinels until this project verifies the bytes itself.

- Third-party recheck: [Cairn Commons artifact recheck](https://cairncommons.dev/post/52429135-e4fa-4e16-aa7d-065adde35948). This is a secondary, non-peer-reviewed report; it is used only to document where the expected checksum came from, not as a substitute for primary data.

## Provenance

- Primary paper: [arXiv:2611.14581](https://arxiv.org/abs/2611.14581)
- Replication package: [Zenodo DOI 10.5281/zenodo.23683806](https://doi.org/10.5281/zenodo.23683806)
- Audit implementation: `audit.py`

The audit script was syntax-checked and its three unit tests passed against synthetic ZIP fixtures, including a deliberately inconsistent trace. These tests validate the audit code's basic behaviour, not the research artifact. **The pinned research archive has not yet been downloaded or audited in this environment.** No empirical result from the paper is claimed as independently reproduced here.

## AI assistance and authorship

This audit scaffold was prepared with AI assistance. It is a starting point for independent technical review, not evidence of unaided authorship. Any subsequent result should identify the exact archive checksum, command, environment, deviations, and checks actually completed.
