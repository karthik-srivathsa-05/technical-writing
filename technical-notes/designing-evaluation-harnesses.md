# Designing Evaluation Harnesses That Help Diagnose Failures

*Engineering note · December 2026*

An evaluation harness is often treated as a script that runs examples and prints a score. That is enough for a quick experiment, but it is not enough for a result that other people need to reproduce, inspect, or trust.

A useful harness should answer three questions:

1. What exactly was tested?
2. What happened during each test?
3. Why was each result classified as it was?

## 1. Keep the test definition separate from the runner

The runner should execute tests; the test definition should describe them.

A test case might contain:

- a stable identifier;
- input data;
- expected behaviour or reference output;
- applicable constraints;
- tags such as task type or difficulty;
- provenance and version information.

Avoid embedding task-specific assumptions throughout the execution code. When the test definition is separate, it becomes easier to review, version, and reuse the same cases with different systems.

## 2. Preserve per-case results

An aggregate score is useful for comparison, but debugging requires individual outcomes.

For each case, retain the input identifier, system version, relevant configuration, raw output, evaluator result, error details, and execution status. Store enough information to reproduce the decision without collecting unnecessary personal or sensitive data.

A failed run should not disappear from the report. Distinguish a system failure from a harness failure, timeout, invalid test case, and evaluator error. Treating all of them as ordinary incorrect answers corrupts the measurement.

## 3. Make evaluators explicit

Different checks need different evaluators:

- exact-match checks for deterministic outputs;
- structured validation for schemas and required fields;
- programmatic assertions for state and invariants;
- reference-based checks for factual or numerical tasks;
- human review for subjective or context-dependent criteria.

An LLM-based judge can be useful for some open-ended comparisons, but it should be versioned and validated like any other evaluator. Save its instructions, model identifier, and decision output. Do not let a judge silently become the sole source of truth.

## 4. Control the environment

A test result depends on more than the model. Record relevant settings such as model version, prompt or instruction version, tool configuration, random seed where applicable, and dataset version.

Reset state between cases when one test can affect another. If a test intentionally depends on earlier actions, make that sequence part of the test definition.

For external tools, use mocks or controlled test environments where practical. Tests that depend on live services can fail for reasons unrelated to the system under evaluation.

## 5. Make failure output actionable

A useful failure report should include:

- the expected condition;
- the observed condition;
- the failed assertion or criterion;
- relevant execution context;
- whether the failure is reproducible.

Avoid logging secrets, access tokens, private user data, or entire external records when a small redacted excerpt is sufficient.

Group failures by cause, not just by test name. For example, several failed cases may share one root cause: malformed tool arguments, incorrect parsing, a permission check, or a misunderstood instruction.

## 6. Validate the harness itself

The evaluation code can be wrong. Include tests for the tests:

- known passing and failing examples;
- malformed inputs;
- missing fields;
- boundary values;
- evaluator exceptions;
- timeout and retry behaviour;
- state reset and isolation.

If the harness changes, run a fixed set of reference cases to check whether its outputs changed unexpectedly. A scoring change caused by evaluator code should not be mistaken for a system improvement.

## 7. A minimal run manifest

A run manifest can be a small machine-readable record:

```yaml
run_id: example-2026-12-01
system:
  name: candidate-system
  version: version-or-commit
evaluation:
  dataset: test-set-name
  dataset_version: v1
  evaluator: evaluator-name
  evaluator_version: v1
environment:
  configuration: documented-config
results:
  total_cases: 100
  passed: 82
  failed: 14
  errors: 4
```

The values above are illustrative. In particular, keep execution errors separate from evaluated failures. This makes it possible to see whether a system performed poorly or whether the measurement process did not complete.

## 8. A practical design rule

Build the harness around traceability, not around the headline metric.

A person reviewing a result should be able to move from the aggregate score to the affected cases, from a case to its evidence, and from the evidence to the rule that produced the decision. If that path is missing, the harness may be useful for experimentation but is not yet a dependable evaluation instrument.

---

*This note describes general engineering practices and contains no proprietary implementation or benchmark data.*