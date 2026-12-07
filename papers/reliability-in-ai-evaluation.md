# Reliability in AI Evaluation: Separating System Change from Measurement Noise

*Research note · Revised December 2026*

## Abstract

A benchmark score is an estimate produced by a measurement design, not an intrinsic property of a model. The result depends on the task sample, reference labels, evaluator, scoring rule, and execution conditions. If any of these change, a score difference may reflect a change in the instrument rather than a change in the system.

This note treats AI evaluation as a measurement problem. It distinguishes reliability from validity, explains why repeated runs and reviewer agreement answer different questions, and proposes a comparison protocol that makes sources of variation explicit. The aim is not to prescribe one statistical test for every benchmark, but to clarify which uncertainty a result is meant to quantify.

## 1. What does an 84% score mean?

Suppose a classifier obtains 84% accuracy. The number does not tell us, on its own:

- which population the test examples represent;
- how examples were sampled;
- whether labels are correct;
- whether examples are independent;
- whether the threshold was selected on the test set;
- how much the estimate would vary on another sample;
- whether the metric reflects the costs of different errors.

The result is conditional on a protocol. A more complete statement is: "Under dataset version D, label policy L, threshold T, and evaluation procedure P, the system correctly classified 84% of the sampled cases."

This formulation may sound cautious, but it prevents a narrow result from becoming a broad capability claim.

## 2. Reliability and validity are different

**Reliability** concerns the consistency of a measurement under conditions where consistency is expected.

**Validity** concerns whether the measurement supports the interpretation or decision for which it is being used.

A scale that consistently adds two kilograms may be repeatable but systematically wrong. An evaluator that consistently rewards long answers may be repeatable but unsuitable for a task that prioritises concise accuracy.

The distinction also applies to AI benchmarks. A model may repeatedly score well on a fixed test while the test poorly represents the deployment environment. Repeating the same measurement reduces some uncertainty about repeatability; it does not establish that the measurement captures the intended capability.

The Stanford *AI Measurement Science* text treats validity and reliability as distinct foundations of AI evaluation and emphasises that benchmark scores are inferences from observed responses, not measurements that interpret themselves.

## 3. Identify the sources of variation

A useful evaluation design asks which facets can change the result.

| Source | Example | Diagnostic question |
| --- | --- | --- |
| Task sample | Different prompts or user cases | Would another representative sample produce a similar estimate? |
| Reference labels | Ambiguous or inconsistent annotations | Would independent reviewers assign the same labels? |
| Evaluator | Different human reviewers or judge models | Does the decision change with the evaluator? |
| System stochasticity | Sampling temperature or nondeterministic execution | Does the same system behave differently across runs? |
| Environment | Tool/API versions, state, timing, network | Did the test conditions remain comparable? |
| Scoring procedure | Threshold, rubric, aggregation, exclusions | Did the measurement rule change? |

These sources should not be collapsed into one generic phrase such as "noise". They imply different remedies. More model repetitions do not fix a biased sample. More examples do not fix a broken evaluator. A more precise metric does not repair an invalid target.

## 4. Repeated runs answer only one question

Repeatedly running the same model on the same examples can estimate variability due to stochastic generation or execution, provided the other conditions are controlled.

It does not estimate uncertainty from the choice of examples. For that, the evaluation needs a sampling design and an uncertainty analysis appropriate to the data.

Similarly, having two reviewers assess the same responses provides information about reviewer agreement. It does not establish that their shared criterion is valid. Reviewers can agree because the rubric is clear, but they can also agree because both share the same mistaken assumption.

A sound report therefore identifies what was repeated:

- same examples, different model runs;
- same outputs, different reviewers;
- different samples from the same target population;
- different environments or system configurations.

Each answers a different question.

## 5. Comparing two systems

Imagine System A scores 81% and System B scores 83%. The two-point difference is not automatically meaningful.

First, establish whether the comparison is paired. If both systems were tested on the same examples, preserve per-example outcomes. For binary correctness, the informative cases are those where the systems disagree; examples where both pass or both fail do not distinguish them.

For paired binary outcomes, McNemar's test may be appropriate under its assumptions. For more complex metrics, a paired bootstrap or another design-appropriate interval may be useful. If the examples are clustered by user, source, or task family, the resampling procedure should respect that structure rather than treating all rows as independent.

For an unpaired comparison, the uncertainty calculation differs. Do not select a test simply because it is familiar. The statistical method should follow the sampling unit, outcome type, pairing, and dependence structure.

Then check the practical meaning of the difference:

1. Is the estimate precise enough for the decision?
2. Does the gain persist across relevant task categories?
3. Did one system regress on a critical subgroup?
4. Were model settings and evaluation rules held constant?
5. Was the test set used to select prompts, thresholds, or model variants?

A statistically detectable difference can be operationally trivial. Conversely, a small aggregate change may matter if it concerns a rare, high-consequence failure. Statistical uncertainty and decision importance are related but distinct.

## 6. Agreement is not a single number

For human or model evaluators, raw percentage agreement is easy to understand but can be misleading when label frequencies are highly imbalanced. Chance-corrected statistics such as Cohen's kappa can provide additional information for suitable categorical settings, but they also have assumptions and can behave unintuitively under prevalence imbalance.

For ordinal or multi-rater data, other statistics may be more appropriate. The choice depends on the scale, missingness, number of raters, and study design. No agreement coefficient can replace inspection of disagreement cases.

For LLM judges, agreement, repeatability, and bias should be tested separately. Zheng et al. (2023) documented position, verbosity, and self-enhancement concerns in LLM-as-a-judge evaluation. A 2026 study by Norman, Rivera, and Hughes evaluates 21 judges across three benchmarks and reports that high test–retest reliability can coexist with substantial position bias in some deployed judges. These findings are specific to the study's judge cohort, benchmarks, and protocols; they should not be generalised to every judge. Together, these results illustrate why repeatability should not be mistaken for impartiality. The Stanford *AI Measurement Science* textbook provides a broader measurement framework for analysing reliability and validity.

A minimum practical check for an automated judge is to measure:
- agreement with independent human assessments on the target task;
- repeatability on a subset of fixed cases;
- order sensitivity in pairwise comparisons;
- performance across more than one relevant task category.

Report the judge version and prompt. A change to either may change the measurement instrument.

## 7. The benchmark can change while the model does not

Evaluation comparisons are invalidated by quiet protocol changes.

Examples include:
- removing ambiguous examples from one run but not another;
- changing the definition of a correct answer;
- revising a rubric after inspecting model outputs;
- changing a judge model or its instructions;
- altering task difficulty or sample composition;
- changing inference settings or tool availability.

If the rubric must change, version it. Where possible, re-score earlier outputs under the new rule. Otherwise, mark the point where the series becomes non-comparable.

The same principle applies to data. Preserve dataset versions, sampling rules, exclusions, and provenance. A score without a denominator and sample description is difficult to interpret.

## 8. A comparison protocol

Before claiming that a system improved:

1. **State the target construct.** Define the capability or behaviour the test is intended to measure.
2. **Freeze the protocol.** Record dataset, labels, metric, threshold, evaluator, model settings, and environment.
3. **Preserve paired outcomes.** Where possible, run both systems on the same cases.
4. **Estimate the right uncertainty.** Match the method to the sampling unit and outcome structure.
5. **Inspect disagreements and subgroups.** Identify which cases drive the difference.
6. **Check validity threats.** Consider leakage, benchmark adaptation, distribution mismatch, and label limitations.
7. **Separate statistical and practical conclusions.** Explain whether the difference changes the decision that motivated the evaluation.
8. **Re-test on fresh cases.** Use an independent sample after changes have been selected.

## 9. What to report

A credible evaluation report should include:

| Item | Minimum information |
| --- | --- |
| Target | Intended capability and use case |
| Sample | Size, source, selection, exclusions, and relevant composition |
| Labels | Source, policy, and quality checks |
| System | Version and material configuration |
| Evaluator | Human protocol, program, or judge version |
| Metric | Definition, threshold, and aggregation |
| Uncertainty | Interval or variability estimate and its assumptions |
| Diagnostics | Subgroup results and important failure cases |
| Comparability | Changes from prior evaluation runs |
| Limitations | What the evaluation cannot establish |

## Conclusion

A score difference is evidence of system change only to the extent that the measurement process is stable and appropriate for the claim. Repeated runs, reviewer agreement, and larger samples each address different sources of uncertainty; none alone establishes validity.

The practical discipline is to ask what varied, what was held fixed, and what inference the design supports. This makes evaluation results less impressive-looking perhaps, but more useful for engineering and research decisions.

## References

- Truong, S. T. and Koyejo, S. (2025). [AI Measurement Science](https://aims.stanford.edu/textbook/). Stanford University.
- Liang, P. et al. (2022). [Holistic Evaluation of Language Models (HELM)](https://arxiv.org/abs/2211.09110). *arXiv:2211.09110*.
- Zheng, L. et al. (2023). [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://proceedings.neurips.cc/paper_files/paper/2023/file/91f18a1287b398d378ef22505bf41832-Paper.pdf). *NeurIPS 2023*.
- Norman, J. D., Rivera, M. U., and Hughes, D. A. (2026). [Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias](https://escholarship.org/content/qt5gx838hq/qt5gx838hq.pdf). *Preprint*. The reported results are specific to the study's sample and evaluation protocols.
- Truong, S. T. and Koyejo, S. (2026). [AI Measurement Science](https://aimsbook.org/). Stanford University.

---

*This note is a methodological synthesis. It reports no new experiment or empirical reliability estimate.*
