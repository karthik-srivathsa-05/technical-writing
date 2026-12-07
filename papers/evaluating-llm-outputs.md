# Evaluating LLM Outputs: From Criteria to Evidence

*Technical paper · December 2026*

## Abstract

A language-model response can be fluent, relevant, and still be wrong. It can also be correct in its main conclusion while omitting a constraint that makes the answer unusable. Evaluation becomes unreliable when reviewers are asked to assign a general quality score without agreeing on what quality means or what evidence should count.

This paper proposes a practical evaluation workflow: define the claim, identify observable evidence, apply explicit criteria, record uncertainty, and review disagreements. The goal is not to replace human judgement with a rubric. It is to make judgement more consistent, explainable, and useful for improving a system.

## 1. The problem with a single quality score

Consider two responses to a question asking for a three-step procedure.

- Response A gives three steps, but one step is factually incorrect.
- Response B gives four accurate steps, but ignores the requested format.

Which is better?

A single score hides the reason for the decision. Different reviewers may prioritise factual correctness, instruction following, completeness, or presentation. Their scores can look comparable even when they measure different things.

A useful evaluation therefore begins by specifying the intended use of the response. A customer-support answer, a code explanation, and a research summary do not have identical quality requirements.

## 2. Define the evaluation target

Before writing a rubric, answer three questions:

1. **What is the response supposed to accomplish?** State the task in terms of the user's intended outcome.
2. **What would make the response unacceptable?** Identify critical errors, not just desirable qualities.
3. **What evidence can a reviewer inspect?** Point to text, calculations, cited sources, tool results, or observable task outcomes.

This prevents a common mistake: evaluating a response against criteria that were never part of the task.

For example, if the task requires extracting dates from a supplied passage, external factual knowledge should not silently become part of the scoring standard. The response should be judged against the passage and the extraction requirement.

## 3. Use dimensions that can be observed

A compact rubric can separate the following dimensions:

| Dimension | Review question |
| --- | --- |
| Correctness | Are the substantive claims supported by the available evidence? |
| Instruction adherence | Did the response satisfy explicit constraints? |
| Completeness | Are all required parts present? |
| Relevance | Does the response address the actual question? |
| Clarity | Can the intended reader understand and use it? |
| Calibration | Does the response communicate uncertainty where it matters? |

Not every task needs every dimension. A calculation task may need correctness and traceability; a summarisation task may need faithfulness and coverage. Adding dimensions without a reason increases reviewer effort and can make the rubric harder to apply.

For each dimension, define what counts as a pass, a partial result, and a failure. Include examples near the decision boundary. A label such as "good reasoning" is too vague unless reviewers can point to observable features that distinguish it from weak reasoning.

## 4. Separate evidence from judgement

A useful review record has at least four fields:

- **Observation:** what the response actually says or does.
- **Criterion:** the rule being applied.
- **Decision:** the label or score assigned.
- **Rationale:** why the observation meets or fails the criterion.

For instance:

> Observation: The response states that the supplied passage gives a deadline of 14 May.  
> Criterion: Extracted dates must match the source passage.  
> Decision: Fail.  
> Rationale: The passage specifies 14 March.

This record is more useful than "accuracy: 2/5". It allows another reviewer to inspect the same evidence and understand the decision.

It also makes errors easier to diagnose. If reviewers agree on the observation but disagree on the criterion, the rubric needs clarification. If they disagree about what the response says, the review process needs better evidence capture or clearer instructions.

## 5. Treat disagreement as diagnostic information

Reviewer disagreement is not automatically noise. It can reveal at least three different problems:

1. **Ambiguous criteria:** reviewers interpret a label differently.
2. **Ambiguous evidence:** the response supports more than one reasonable reading.
3. **Genuine trade-off:** the response performs well on one dimension and poorly on another.

Do not resolve every disagreement by averaging scores. First identify its source. A short adjudication note can record the disputed point, the evidence considered, the final decision, and whether the rubric should change.

For high-impact evaluations, use independent review on a sample of cases. Track agreement by dimension rather than relying only on one overall agreement figure. A high aggregate agreement can conceal poor consistency on a rare but important failure category.

## 6. Build a useful evaluation set

An evaluation set should represent the conditions under which the system will be used. A large collection of easy examples can produce reassuring results while saying little about difficult cases.

A practical set should include:

- ordinary cases that reflect expected use;
- boundary cases where instructions or evidence are incomplete;
- adversarial or confusing inputs relevant to the task;
- examples of known failure modes;
- cases where the correct response is to ask a question, abstain, or state a limitation.

Keep the source of each example and the reason for its inclusion. Where data is divided into development and evaluation sets, prevent information leakage between them. Near-duplicate examples or examples from the same underlying source can make a test appear stronger than it is.

Do not tune a rubric repeatedly against the same small set and then describe the resulting score as an independent estimate. Reserve cases for a final check, or collect a fresh sample after material changes.

## 7. Report more than the mean

A mean score is a useful summary, but it should not be the whole report. Include:

- the number and type of examples evaluated;
- the scoring criteria and any weighting;
- the distribution of scores or labels;
- important failure categories;
- reviewer disagreement and adjudication rates;
- uncertainty or limitations in the sample;
- changes made since the previous evaluation.

If a system improves from one evaluation to another, check whether the task mix, rubric, reviewers, or sampling procedure also changed. Otherwise, the apparent improvement may not be attributable to the system.

## 8. A practical review loop

The workflow can be expressed as six steps:

1. **Specify:** define the task, intended use, and unacceptable failures.
2. **Operationalise:** translate quality goals into observable criteria.
3. **Sample:** select representative and deliberately difficult cases.
4. **Review:** collect independent judgements with evidence and rationales.
5. **Diagnose:** group failures and disagreements by cause.
6. **Re-test:** make a targeted change and evaluate on cases not used to tune that change.

The important distinction is between scoring and diagnosis. Scoring tells us how a system performed under a particular test. Diagnosis helps explain why. Improvement requires both.

## 9. Limitations

A rubric cannot fully capture every quality that matters. Human preferences may vary, and some tasks have no single correct answer. Reviewers can also share the same blind spots, especially when they rely on the same assumptions or reference material.

Automated judges can help scale review, but they introduce their own measurement problems. Their preferences may differ from human preferences; they may reward confident wording, longer answers, or stylistic similarities. They should be validated against independent human review for the intended task rather than treated as ground truth.

The method described here is a practical discipline, not a guarantee of objective evaluation. Its value comes from making assumptions visible and decisions inspectable.

## Conclusion

Reliable LLM evaluation is not achieved by inventing a more elaborate score. It comes from defining the task carefully, tying judgements to evidence, recording uncertainty, and treating disagreement as something to investigate.

A good evaluation should leave behind more than a number. It should leave a record that another person can inspect, challenge, and use to decide what to test next.

## References

- Liang, P. et al. (2022). [Holistic Evaluation of Language Models](https://arxiv.org/abs/2211.09110). *arXiv:2211.09110*.
- Zheng, L. et al. (2023). [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685). *arXiv:2306.05685*.
- Amershi, S. et al. (2019). [Guidelines for Human-AI Interaction](https://doi.org/10.1145/3290605.3300233). CHI 2019.

---

*This article presents a practical synthesis of evaluation principles. It does not report a new benchmark or claim experimental validation of the proposed workflow.*