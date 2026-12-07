# Technical Writing

Independent technical writing on evaluating machine-learning systems, language models, and tool-using agents.

The central question across this portfolio is:

> What does an evaluation result actually justify us in believing about a system?

A score is produced by a measurement process: a task definition, sample, environment, evaluator, and set of assumptions. These pieces determine what can—and cannot—be inferred from the result.

## Selected writing

| Article | Main question |
| --- | --- |
| [Evaluating LLM Outputs: Claims, Evidence, and Judgement](papers/evaluating-llm-outputs.md) | How should an evaluator distinguish factual correctness, instruction adherence, and subjective preference? |
| [Reliability in AI Evaluation: Separating System Change from Measurement Noise](papers/reliability-in-ai-evaluation.md) | When does a score difference provide credible evidence that one system is better? |
| [Evaluating AI Agents Beyond Task Success](papers/evaluating-ai-agents.md) | How can an agent reach the right outcome yet still fail the task? |
| [Designing Evaluation Harnesses That Explain Their Own Results](technical-notes/designing-evaluation-harnesses.md) | What should an evaluation system preserve so that results can be reproduced and diagnosed? |

## Editorial principles

- **Define the claim before choosing the metric.** A metric is useful only relative to a question.
- **Keep observations separate from interpretations.** Preserve the evidence behind a label or score.
- **Do not hide hard failures in averages.** A critical constraint violation should not be offset by good performance elsewhere.
- **Treat evaluators as measurement instruments.** Human and automated judges both require scrutiny.
- **State the limits of the evidence.** A benchmark result is not a universal capability claim.
- **Distinguish established findings from proposals.** Original frameworks in these articles are presented as working syntheses, not validated scientific contributions.

## Reproducibility work

The portfolio now includes an [offline artifact-audit scaffold](replications/evaluator-disagreement/README.md) for a recent study comparing native benchmark scoring, LLM judges, and commit-boundary checks. It pins a public replication archive, checks descriptive counts and trace consistency, and states explicitly what it does not reproduce. The research archive has not yet been audited; no independent replication result is claimed.

## About

This repository is an independent writing portfolio. The current articles are AI-assisted working drafts that have been researched and edited with human oversight; they are not presented as unaided original research. Before using an article as a personal writing sample, the author should independently verify its claims and references, add their own analysis and examples, and revise it into a form they can defend. Examples are illustrative unless explicitly identified as empirical. The repository does not reproduce confidential employer, client, university, or private-project material.

References are linked in each article. Corrections, counterexamples, and substantive criticism are welcome.
