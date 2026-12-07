# Technical Writing

A collection of independent technical papers, research notes, and engineering analyses.

The writing here focuses on how to evaluate software and machine-learning systems: what a measurement actually tells us, how tests fail, and what evidence is needed before trusting a result.

## Topics

- **Machine-learning evaluation:** metrics, baselines, data splits, and uncertainty.
- **LLM evaluation:** rubric design, evaluator reliability, and qualitative failure analysis.
- **Agent evaluation:** task completion, state changes, tool use, and recovery from errors.
- **Engineering practice:** test design, reproducibility, and evidence-driven debugging.

## Selected writing

| Article | Focus |
| --- | --- |
| [Evaluating LLM Outputs: From Criteria to Evidence](papers/evaluating-llm-outputs.md) | A practical approach to turning broad quality goals into observable, reviewable judgements. |
| [Reliability in AI Evaluation](papers/reliability-in-ai-evaluation.md) | Why a score is not enough, and how to examine disagreement, uncertainty, and measurement quality. |
| [Evaluating AI Agents Beyond Task Success](papers/evaluating-ai-agents.md) | A framework for assessing actions, state integrity, permissions, and recovery—not just final answers. |
| [Designing Evaluation Harnesses](technical-notes/designing-evaluation-harnesses.md) | Engineering principles for tests that are repeatable and useful for diagnosis. |

## Approach

I prefer concrete claims over broad assertions. Each piece aims to:

1. Define the question being evaluated.
2. Identify what evidence would support a conclusion.
3. State assumptions and limitations.
4. Separate observed results from interpretation.
5. Suggest a next test when the evidence is inconclusive.

The frameworks in these notes are working syntheses for practical use, not claims of having established new scientific results. Where an idea draws on published work, references are included in the relevant article.

## About this repository

This is an independent writing portfolio. Articles are written for this repository and do not reproduce confidential employer, client, university, or private-project material. Examples are illustrative unless explicitly identified as empirical.

Feedback and thoughtful corrections are welcome.