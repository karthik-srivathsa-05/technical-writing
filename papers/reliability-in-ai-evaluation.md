# Reliability in AI Evaluation: What Does a Score Actually Tell Us?

*Research note · December 2026*

## Abstract

An evaluation score is often presented as if it were a direct property of a model. In reality, it is the result of a measurement process: a particular sample, task definition, scoring rule, evaluator, and set of assumptions. Change any of these and the result may change.

This note develops a simple way to reason about evaluation reliability. It separates system performance from measurement quality, describes common sources of instability, and outlines checks that make comparisons more defensible.

## 1. A score is the end of a process

Suppose a model receives an accuracy of 84% on a test set. That number is incomplete without answers to questions such as:

- How many examples were tested?
- How were they selected?
- What counts as correct?
- Who or what assigned the labels?
- Were examples independent?
- Was the test set used during development?
- How much would the result vary on another sample?

The score describes performance under a specific measurement procedure. It does not, by itself, establish how the model will perform on every related task.

This distinction matters when comparing systems. A model evaluated on easier examples, a broader interpretation of correctness, or a different scoring process may appear better without being better in the way that matters.

## 2. Four sources of evaluation instability

### 2.1 Sampling

A test set is a sample from a larger set of possible situations. If the sample is small or unrepresentative, a few examples can materially affect the result.

Report the sample size and composition. For classification tasks, inspect performance by relevant subgroup or class, not only in aggregate. For generative tasks, describe the prompt sources, task categories, and inclusion criteria.

### 2.2 Label quality

A reference label is not automatically correct because it is stored in a dataset. Labels can be incomplete, inconsistent, outdated, or dependent on interpretation.

For subjective tasks, use clear annotation guidance and measure disagreement on a subset. For factual tasks, record the reference source and its date where those details affect correctness.

### 2.3 Scoring rules

Metrics encode priorities. Accuracy treats every example equally; precision and recall answer different questions; a preference score depends on how preferences were collected and aggregated.

Choose metrics based on the cost of errors. If false negatives are especially costly, accuracy alone is a poor summary. If a response must satisfy several hard constraints, an average score can hide a critical failure.

### 2.4 Evaluator effects

Human reviewers may interpret instructions differently. Automated evaluators may have systematic preferences or fail on particular response styles.

Where possible, compare independent evaluators on the same sample. Examine disagreement cases rather than reporting only a single agreement statistic. If an automated judge is used, validate it against human assessments on the task and population where it will be applied.

## 3. Reliability is not the same as validity

These concepts answer different questions.

- **Reliability:** does the measurement process produce sufficiently consistent results under comparable conditions?
- **Validity:** does the measurement capture the property we actually intend to assess?

A thermometer that is consistently two degrees too high may be reliable but inaccurate. Similarly, an LLM judge may consistently prefer longer answers while the task requires concise, correct answers. Consistency does not make the preference valid.

The reverse problem also occurs: a useful criterion may be applied so inconsistently that the resulting scores cannot support a comparison.

A defensible evaluation needs both a meaningful target and a measurement process that is sufficiently stable for the decision being made.

## 4. Comparing two systems

Imagine System A scores 81% and System B scores 83%. It is tempting to declare B the winner.

Before doing so, check:

1. Were both systems evaluated on the same examples?
2. Were the same criteria and scoring rules used?
3. Were model versions and inference settings controlled?
4. Is the difference larger than plausible sample variation?
5. Does the aggregate hide a regression on an important category?
6. Were any examples or labels changed after seeing the results?

For paired evaluations, compare the systems on the same cases and inspect where their outcomes differ. A two-point aggregate gain may be driven by a small set of examples, while a critical subgroup may have become worse.

When possible, report uncertainty intervals or use an appropriate statistical comparison. The method should match the data and evaluation design; a confidence interval is not a decorative badge of scientific rigour. It is only useful if its assumptions are reasonable.

## 5. A measurement record

For each evaluation run, preserve a compact record:

| Field | What to record |
| --- | --- |
| Target | The capability or behaviour being assessed |
| Dataset | Source, version, size, and selection method |
| Criteria | Metric definitions, rubric, and thresholds |
| Evaluator | Human, automated judge, or programmatic check |
| System | Model/version and relevant inference settings |
| Result | Aggregate and disaggregated outcomes |
| Uncertainty | Sampling limits, disagreement, and known gaps |
| Changes | Differences from the previous evaluation |

This record helps distinguish a real system change from a change in the measurement process.

## 6. A reliability check before publishing a result

A lightweight review can catch many avoidable problems:

- Re-score a sample independently.
- Inspect cases where reviewers disagree.
- Check label quality and ambiguous examples.
- Compare performance across relevant categories.
- Verify that development data did not leak into the evaluation set.
- Repeat the evaluation after material changes using a controlled procedure.
- Document any exclusions and explain why they were made.

Not every evaluation needs a complex statistical analysis. The level of scrutiny should match the consequence of the decision. A quick internal diagnostic and a safety-critical release evaluation should not be held to the same standard.

## 7. Common reporting mistakes

**Reporting a percentage without a denominator.** A result on 25 examples should not be presented as if it had the same evidential weight as a result on 25,000.

**Changing the rubric mid-comparison.** If the criteria change, earlier results may no longer be comparable. Re-score the earlier sample where possible, or clearly mark the break in the series.

**Treating an automated judge as ground truth.** A judge is another measurement instrument. It needs validation and monitoring.

**Hiding subgroup failures behind an aggregate.** An overall improvement can coexist with a serious regression in a smaller category.

**Confusing repeatability with generalisation.** Re-running the same benchmark can show that a result is reproducible under those conditions. It does not prove performance on new tasks or populations.

## Conclusion

A score is evidence, not a verdict. Its meaning depends on the sample, labels, criteria, evaluator, and decision context that produced it.

The practical question is not simply "What score did the model get?" It is "What process produced this score, how stable is that process, and what conclusions can the result support?"

That question should be answered before a benchmark result is used to justify a product decision, a model comparison, or a claim about capability.

## References

- Liang, P. et al. (2022). [Holistic Evaluation of Language Models](https://arxiv.org/abs/2211.09110). *arXiv:2211.09110*.
- Saito, T. and Rehmsmeier, M. (2015). [The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets](https://doi.org/10.1371/journal.pone.0118432). *PLOS ONE*.
- Amershi, S. et al. (2019). [Guidelines for Human-AI Interaction](https://doi.org/10.1145/3290605.3300233). CHI 2019.

---

*This note is a methodological discussion, not a report of a new empirical study.*