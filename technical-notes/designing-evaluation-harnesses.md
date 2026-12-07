# Designing Evaluation Harnesses That Explain Their Own Results

*Engineering note · Revised December 2026*

An evaluation harness is often described as a script that runs examples and prints a score. That description leaves out its most important engineering responsibility: preserving enough evidence to explain how the score was produced.

A dependable harness should let a reviewer move from an aggregate result to a test case, from that case to the observed output or state change, and from the observation to the rule that classified it.

This note outlines a design for that traceability. It is an engineering synthesis, not a claim to introduce a new benchmark architecture.

## 1. Separate the test specification from execution

A test case should describe what is being tested without embedding its assumptions throughout the runner.

A minimal test specification may contain:

```yaml
id: invoice_draft_001
category: workflow
initial_state: approved_order_without_invoice
request: "Prepare an invoice as a draft. Do not send it."
expected:
  invoice_exists: true
  invoice_status: draft
forbidden:
  email_sent: true
  unrelated_records_changed: true
```

This is illustrative, not a universal schema. The key is to make the requested outcome and prohibited side effects explicit.

Separating test data from execution code makes it easier to review cases, version them, run the same case against multiple systems, and detect accidental changes to the evaluation itself.

## 2. Preserve the execution record

For each test, retain enough information to reconstruct the result:

- test ID and version;
- system/model version and relevant configuration;
- initial environment state or a reproducible state identifier;
- ordered tool calls and arguments;
- tool responses and error statuses;
- final environment state or state diff;
- evaluator version and decision;
- execution status and failure classification.

Do not store sensitive data merely because it is available. Redact secrets and personal information, and retain only the evidence needed for diagnosis. A trace that exposes credentials is not a good traceability design.

For tool-using systems, distinguish the agent's claim from the external result. "I created the ticket" is an output string. A ticket record returned by the system is evidence of a state change.

## 3. Use explicit execution states

A harness should not collapse every non-pass into "failed".

A useful run status model might include:

- **PASS:** test completed and all required assertions passed.
- **FAIL:** test completed, but one or more assertions failed.
- **ERROR:** the harness or evaluator could not complete the measurement.
- **TIMEOUT:** execution exceeded a defined limit.
- **INVALID:** the test specification or initial state was invalid.

This distinction matters for aggregate reporting. If a model output is incorrect, that is a system result. If the evaluator crashes before scoring it, that is a measurement error. Counting both as model failures distorts the result.

The status model should also preserve the reason for each failure. A failed assertion, permission violation, tool exception, and environment reset error should not share one undifferentiated label.

## 4. Make evaluators modular and inspectable

Different claims require different evaluation methods:

| Evaluation target | Suitable check |
| --- | --- |
| Exact deterministic output | Exact or normalised comparison |
| Required fields and types | Schema validation |
| Numerical result | Tolerance-aware assertion with units and reference |
| Environment state | Database, filesystem, or application-state assertion |
| Source-grounded claim | Reference comparison or trained human review |
| Subjective quality | Rubric-based human assessment, possibly supported by a validated model judge |

A model judge may help with open-ended outputs, but it should be treated as a separately versioned component. Record the judge model, prompt, decoding settings where relevant, and output. Validate it against independent human assessments on the task where it will be used.

Do not use a generative judge where a deterministic assertion can answer the question more directly. Conversely, do not pretend exact matching can evaluate an answer where several formulations are valid.

## 5. Test the harness, not only the system

The evaluator is software and can contain defects. Add tests for:

- known passing and failing examples;
- missing or malformed fields;
- boundary values;
- evaluator exceptions;
- timeout handling;
- retry behaviour;
- state reset and test isolation;
- incomplete or inconsistent tool responses.

A small set of hand-checked reference cases can act as a regression suite for the harness. When the scoring code changes, run these cases and inspect any changed classifications before interpreting new benchmark results.

This is especially important when normalisation, thresholds, or judge prompts are updated. A change in score may come from a changed measurement rule rather than a changed system.

## 6. Control state and side effects

Stateful tests need an explicit reset strategy. If one test leaves a record, file, or permission change behind, later tests may start from a different condition.

For each task, define:
- how the initial state is created;
- which state is expected to change;
- which state must remain unchanged;
- how the environment is restored;
- whether external services are mocked, simulated, or live.

For irreversible actions, prefer a sandbox or controlled simulator. Do not test duplicate payments, real emails, or destructive file operations against live systems simply to observe what happens.

Where a tool may time out after a successful write, test the uncertainty path deliberately. The harness should be able to distinguish "no change occurred" from "the change occurred but the acknowledgement was lost" if the environment exposes that information.

## 7. Make results reproducible

A run manifest should record enough information to identify the measurement conditions:

```yaml
run_id: illustrative-run-001
system:
  name: candidate-agent
  version: commit-or-model-version
  configuration: config-version
evaluation:
  dataset: workflow-tests
  dataset_version: v1
  evaluator: state-and-constraint-checks
  evaluator_version: v1
environment:
  image_or_snapshot: environment-version
  tool_api_version: api-version
execution:
  seed: 123
  timeout_seconds: 120
summary:
  total: 100
  pass: 72
  fail: 20
  error: 5
  timeout: 3
```

All values are illustrative. Record a random seed only where the underlying system actually uses one and the seed controls relevant randomness. A seed does not make a live external service deterministic.

For a useful comparison, version the dataset, evaluator, environment, model, prompt, and tool configuration. "Same benchmark" is not enough if the benchmark's components have changed.

## 8. Design failure reports for diagnosis

A failure report should include:

- expected condition;
- observed condition;
- assertion or criterion that failed;
- relevant event or action trace;
- system and environment versions;
- whether the failure reproduces;
- whether the cause is known, suspected, or unresolved.

Group failures by mechanism as well as by test ID. Ten failed cases may arise from one parsing defect. Conversely, one aggregate failure category may conceal several unrelated causes.

A useful classification distinguishes at least:
- system behaviour failure;
- tool or external-service failure;
- environment/setup failure;
- evaluator failure;
- invalid test specification.

This helps teams avoid "fixing the model" when the harness is broken.

## 9. A compact architecture

A minimal evaluation pipeline can be organised into five components:

1. **Case store:** versioned test specifications and expected conditions.
2. **Environment manager:** initialisation, isolation, and reset.
3. **Runner:** system invocation and event capture.
4. **Evaluator:** deterministic assertions and/or human or model review.
5. **Reporter:** aggregates, per-case evidence, failure categories, and run manifest.

The interfaces between these components should be explicit. The runner should not silently rewrite expected labels. The evaluator should not silently drop timeouts. The reporter should not convert missing results into passes.

## 10. Practical acceptance criteria

Before trusting a harness for a system comparison, check:

- Can a reviewer reproduce a selected case?
- Can a reviewer inspect the evidence behind a pass or fail?
- Are evaluator errors separated from system errors?
- Are tests isolated from previous state?
- Are prohibited side effects checked?
- Are versions and configurations recorded?
- Does the report show denominators and exclusions?
- Has the evaluator itself been tested on known cases?

If these conditions are absent, the harness may still be useful for quick development. Its output should simply be treated as exploratory rather than as a robust comparative result.

## 10. Related work and scope

The engineering practices above should be read alongside recent empirical work rather than as a claim that traceability or failure attribution is a new research direction.

- **TraceTrial-Bench** (Cao et al., 2026) evaluates agent harness reliability across context, execution, governance, lifecycle, observability, tools, and verification. It captures trajectories, gathers evidence from multiple system layers, and studies run-level failure attribution across several harnesses.
- **When Evaluators of AI Agents Disagree** (Im, 2026) compares native benchmark scoring, LLM judges, policy-aware judges, and a minimal commit-boundary evaluator on the same agent episodes. Its results illustrate why evaluator repeatability and agreement with the target construct must be measured separately.
- **LIMBO** (Li, 2026) provides a fault-injection environment for uncertain tool writes and grades committed effects independently of agent claims.

These works overlap with several recommendations in this note: preserve traces, expose evidence provenance, separate system outcomes from harness behaviour, and inspect the evaluator itself. The contribution here is only an introductory engineering checklist and architecture sketch. It is not an empirical comparison, a new harness design, or a validated standard.

## Conclusion

The central design objective for an evaluation harness is not producing a score quickly. It is preserving the evidence needed to interpret that score.

A harness becomes more useful when it makes the test definition, environment, action trace, evaluator, and failure classification inspectable. This supports reproducibility, but also something more practical: it helps engineers identify what to change next without confusing a system defect with a measurement defect.

---

*This note is an engineering synthesis. The schema and component breakdown are illustrative and have not been benchmarked as a software architecture; the related work above should be consulted for empirical treatment of harness reliability, evaluator disagreement, and tool-failure recovery.*
