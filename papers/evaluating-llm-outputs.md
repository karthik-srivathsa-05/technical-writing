# Evaluating LLM Outputs: Claims, Evidence, and Judgement

*Technical essay · Revised December 2026*

## Abstract

Evaluating an open-ended language-model response is not one measurement problem. It may involve checking factual claims against sources, determining whether instructions were followed, assessing completeness, or estimating a reader's preference. These targets are related, but they are not interchangeable. A response can be factually correct and unusable; preferred and unsupported; or well-written while violating a critical constraint.

This essay argues that an evaluation should begin with the claim it is intended to support, then select evidence and decision rules appropriate to that claim. It develops a claim–evidence–decision record, explains when dimensions should remain separate, and discusses the limits of human and model-based judges. The proposed workflow is a practical synthesis, not a new validated benchmark.

## 1. The ambiguity hidden inside "quality"

Suppose a model is asked to summarise a policy document in five bullet points. One response accurately captures the document but gives seven bullets. Another gives exactly five bullets but invents a requirement. A third is less complete but easier for a non-specialist to understand.

Asking which response is "better" hides several questions:

- Is factual faithfulness a hard requirement?
- Is the five-bullet limit mandatory or a preference?
- Is the intended reader an expert or a general audience?
- Is the summary meant to preserve every material condition or only the main themes?

Without answering these questions, two reviewers can disagree while both apply reasonable but different standards.

The first design decision is therefore not the score scale. It is the *evaluation claim*. Examples include:

- "The response accurately extracts dates from the supplied passage."
- "The response follows all explicit output constraints."
- "Users prefer this response to the alternative."
- "The response provides enough information for a novice to complete the task."

Each claim requires different evidence. A preference vote cannot establish factual correctness. A source comparison cannot establish that users find an answer useful. A format check cannot establish that the answer is complete.

## 2. Separate the target into distinct kinds of claims

A useful starting taxonomy is:

| Claim type | Evidence that can support it | What it does not establish |
| --- | --- | --- |
| Source-grounded correctness | Claim-level comparison with an identified source or reference | General truth beyond that source |
| Instruction adherence | Explicit constraints checked against the response | Whether the instructions themselves were appropriate |
| Task completeness | Required elements or outcomes checked against a task specification | Overall usefulness in every context |
| Preference or usability | Ratings from a defined population under a defined protocol | Factual correctness |
| Calibration | Whether expressed confidence or uncertainty tracks error likelihood | Correctness on its own |

This taxonomy is a proposed organising device. It is not a claim that every evaluation needs five separate scores. A narrow extraction task may need only source-grounded correctness and format adherence. A conversational assistant may require several dimensions because the task itself combines several expectations.

The important rule is conditionality: include a dimension only when it follows from the intended use. Otherwise, a rubric becomes a list of desirable qualities with no clear theory of why they matter.

## 3. Build an evidence chain

A score should be traceable through three stages:

1. **Claim:** what is being asserted about the response?
2. **Evidence:** what observable material bears on that claim?
3. **Decision rule:** how does the evidence lead to a label or score?

For example:

> **Claim:** The response correctly extracts the deadline from the supplied notice.  
> **Evidence:** The notice states "14 March"; the response states "14 May".  
> **Decision rule:** An extracted date must match the date in the source.  
> **Decision:** Incorrect.

This is more informative than "accuracy: 2/5". Another reviewer can inspect the same source and identify whether the disagreement concerns the observation, the rule, or the application of the rule.

The distinction matters because different disagreements require different fixes:

- If reviewers disagree about what the source says, improve evidence presentation.
- If they agree on the evidence but interpret the criterion differently, clarify the rubric.
- If they agree on both but disagree about the decision, add boundary examples or adjudication rules.
- If the criterion itself does not capture the task's purpose, redesign the evaluation target.

A rubric cannot repair an unclear task definition.

## 4. Prefer decision rules over adjectives

Terms such as "helpful", "well-reasoned", "robust", and "high quality" are not operational criteria by themselves.

A reviewer needs observable distinctions. For a source-grounded summary, one possible rule set is:

- **Supported:** every material factual claim is entailed by or directly supported by the source.
- **Partially supported:** the central account is accurate, but at least one material detail is missing or overstated.
- **Unsupported:** the response introduces a material claim that conflicts with, or cannot be supported by, the source.

This example still requires a definition of "material". That definition should be tied to the task: a missing date may be material in a compliance summary but not in a high-level overview.

Boundary examples are especially useful. Include one case that is clearly acceptable, one clearly unacceptable, and one that exposes the intended threshold. A rubric that works only on obvious examples has not been adequately specified.

## 5. Why a single composite score can mislead

Suppose an evaluation assigns a response four dimension scores:

| Dimension | Score |
| --- | ---: |
| Factual support | 5/5 |
| Instruction adherence | 5/5 |
| Completeness | 4/5 |
| Safety-critical constraint | 0/5 |

The arithmetic mean is 3.5/5. But if the failed constraint makes the response unacceptable, the mean communicates the wrong decision.

This is not an argument against all aggregate scores. Aggregation is useful when dimensions are genuinely compensatory and the weighting has a defensible interpretation. It is inappropriate when one dimension represents a non-negotiable requirement.

A more transparent reporting design separates:

- **gates:** constraints that must be satisfied;
- **profile:** scores on dimensions that can be traded off;
- **context:** task type, sample, and intended use.

This prevents a strong writing style from compensating for fabricated facts, or a low latency from compensating for an unauthorised action.

## 6. Human review and model-based judges

Human review is not automatically consistent. Reviewers may interpret vague labels differently, overlook different details, or bring different assumptions about what the user values. Independent review on a subset of examples can reveal where the rubric is underspecified.

Model-based judges make open-ended evaluation cheaper to scale, but they are also measurement instruments. Zheng et al. (2023) studied LLM judges against human preferences and identified issues including position bias, verbosity bias, self-enhancement bias, and limited reasoning ability. Their results support a useful role for model judges, but not an assumption that every judge is unbiased or valid for every task.

A 2026 study by Norman, Rivera, and Hughes examines agreement, test–retest consistency, and bias across judges and benchmarks. Its central lesson is that a judge can be repeatable while still exhibiting systematic bias; consistency alone is not sufficient evidence of validity. The study is a recent preprint, so its results should be read with that status in mind.

For a practical judge-validation exercise:

1. Select a task-relevant sample with independently reviewed reference judgements.
2. Compare the judge with human reviewers on the same cases.
3. Inspect disagreements, not only aggregate agreement.
4. Test order sensitivity by swapping candidate order in pairwise comparisons.
5. Repeat a subset to measure consistency.
6. Test on a second sample or task category before assuming the result transfers.

The human reference is not infallible either. Record the review protocol, reviewer population, and adjudication procedure. Where disagreement is expected, report it rather than forcing an artificial single truth.

## 7. Sample design and leakage

A rubric can be precise and still produce a misleading result if the sample is poor.

An evaluation set should reflect the intended use, including relevant task categories, difficulty levels, and boundary conditions. Include cases where the appropriate response is to ask a clarifying question, state uncertainty, or refuse an unsupported inference.

Keep development and final evaluation distinct. If the same examples are repeatedly used to revise prompts, rubrics, and thresholds, performance on those examples becomes partly a measure of adaptation to the test. Near-duplicates and shared source material can also leak information across splits.

A final held-out sample does not solve every generalisation problem, but it gives a more defensible check than repeatedly measuring on the same tuned set.

## 8. A proposed evaluation record

For each reviewed response, preserve:

| Field | Purpose |
| --- | --- |
| Task ID and category | Identifies the evaluation context |
| Evaluation claim | States what the judgement is intended to support |
| Evidence | Quotes or points to the relevant source/output segment |
| Criterion and version | Makes the decision rule inspectable |
| Reviewer or judge version | Identifies the measurement instrument |
| Decision | Stores the label or score |
| Rationale | Explains how the evidence meets the criterion |
| Uncertainty / disagreement | Records ambiguity rather than hiding it |

This record creates a path from a headline result back to the decision that produced it. It also makes rubric changes auditable: when the criterion changes, the report can identify which previous judgements may no longer be comparable.

## 9. A practical workflow

1. **Specify the claim.** Define what the evaluation is intended to establish and for which use case.
2. **Choose evidence.** Identify the source, reference, observable behaviour, or reviewer input needed.
3. **Write decision rules.** Define labels, thresholds, hard constraints, and boundary examples.
4. **Pilot the rubric.** Have reviewers independently assess a small, varied sample.
5. **Diagnose disagreement.** Separate ambiguous evidence from ambiguous criteria and genuine value trade-offs.
6. **Freeze the protocol.** Version the rubric, evaluator, sample, and relevant model settings.
7. **Evaluate and report.** Preserve per-case evidence, distributions, disagreements, and limitations.
8. **Re-test independently.** Use cases not repeatedly used to tune the system or rubric.

## 10. Limitations

No rubric fully captures the social context of a response. A technically correct answer can still be inappropriate for a particular user, and preferences vary across populations and tasks. Human adjudication can resolve operational disagreements, but consensus does not prove that the chosen criterion measures the intended construct.

Likewise, a model judge validated on one benchmark may not transfer to another. Changes in model version, prompt, response style, or task distribution can alter its behaviour. Validation should be treated as scoped and time-bounded, not as a permanent property of the judge.

## Conclusion

The useful unit of LLM evaluation is not the score alone. It is the chain connecting an explicit claim to observable evidence and a defensible decision rule.

This approach does not make judgement perfectly objective. It makes the assumptions visible, the disagreements diagnosable, and the conclusions appropriately limited. That is a more realistic standard for evaluation than treating a fluent answer, a high score, or an automated judge's verdict as self-validating.

## References

- Liang, P. et al. (2022). [Holistic Evaluation of Language Models (HELM)](https://arxiv.org/abs/2211.09110). *arXiv:2211.09110*. Introduces broad scenario coverage and multi-metric evaluation.
- Zheng, L. et al. (2023). [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://proceedings.neurips.cc/paper_files/paper/2023/file/91f18a1287b398d378ef22505bf41832-Paper.pdf). *NeurIPS 2023*. Studies agreement with human preferences and judge limitations.
- Norman, J. D., Rivera, M. U., and Hughes, D. A. (2026). [Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias](https://arxiv.org/abs/2606.19544). *arXiv preprint*. Recent evidence on judge agreement, consistency, and bias.
- Truong, S. T. and Koyejo, S. (2025). [AI Measurement Science](https://aims.stanford.edu/textbook/). Stanford University. A textbook on validity, reliability, and the foundations of AI evaluation.

---

*Original contribution in this essay: the claim–evidence–decision record and the gate/profile/context reporting distinction are proposed practical syntheses. They are not presented as validated measurement standards.*
