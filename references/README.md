# Further Reading

This list supports the essays in the repository. The references are grouped by the questions they help answer. A citation indicates intellectual context, not that the cited work endorses every proposal in these essays.

## AI evaluation as measurement

- Truong, S. T. and Koyejo, S. (2026). [AI Measurement Science](https://aimsbook.org/). Stanford University. Textbook covering validity, reliability, data, measurement models, and benchmark design.
- Liang, P. et al. (2022). [Holistic Evaluation of Language Models (HELM)](https://arxiv.org/abs/2211.09110). *arXiv:2211.09110*. A broad evaluation framework using multiple scenarios and metrics, including accuracy, calibration, robustness, fairness, bias, toxicity, and efficiency.

## LLM-as-a-judge

- Zheng, L. et al. (2023). [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://proceedings.neurips.cc/paper_files/paper/2023/file/91f18a1287b398d378ef22505bf41832-Paper.pdf). *NeurIPS 2023*. Studies LLM judges, comparison with human preferences, and limitations including position and verbosity effects.

## Interactive and agent evaluation

- Liu, X. et al. (2023). [AgentBench: Evaluating LLMs as Agents](https://arxiv.org/abs/2308.03688). *ICLR 2024*. Multi-environment evaluation of LLM agents.
- Zhou, S. et al. (2023). [WebArena: A Realistic Web Environment for Building Autonomous Agents](https://arxiv.org/abs/2307.13854). *ICLR 2024*. Reproducible web environment with long-horizon tasks and functional completion checks.
- Xie, T. et al. (2024). [OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments](https://arxiv.org/abs/2404.07972). Evaluation environment for computer-use agents with initial-state setup and execution-based checks.
- Debenedetti, E. et al. (2024). [AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents](https://arxiv.org/abs/2406.13352). *NeurIPS 2024*. Evaluates task utility and security properties under prompt-injection attacks.
- Andriushchenko, M. et al. (2025). [AgentHarm: A Benchmark for Measuring Harmfulness of LLM Agents](https://arxiv.org/abs/2410.09024). *ICLR 2025*. Evaluates harmful multi-step agent requests and jailbreak robustness.
- Huang, J. et al. (2026). [Task Success Is Not Enough: Side-effect-Aware Evaluation of Tool-Using Language Model Agents](https://arxiv.org/abs/2610.34167). *NeurIPS 2026*. Introduces SABench for goal completion and authorization compliance.
- Zhu, D. et al. (2026). [When Tools Fail: Benchmarking Dynamic Replanning and Anomaly Recovery in LLM Agents](https://arxiv.org/abs/2606.05806). *arXiv preprint*.
- Kaynar, G., Yan, B., and Kingsford, C. (2026). [When Tools Fail, Agents Fabricate: Silent Failure and Verification-First Oversight in Tool-Using LLM Agents](https://gunkaynar.com/publications/fabricate.html). *NeurIPS 2026 Workshop: Who Verifies the Agents?*
- Liu, Y., Liu, Y., and Lu, Q. (2026). [RetryBench: Separating Retry Permission from Recovery Outcomes in GPT Tool Use](https://arxiv.org/abs/2610.15884). *arXiv preprint*. Separates retry permission under a tool contract from the outcome of recovery.
- Li, J. (2026). [LIMBO: how LLM agents recover when a write's outcome is uncertain](https://github.com/jaxblack/limbo-bench). Public benchmark code and analysis project. Includes post-commit timeouts, late commits, partial writes, duplicate delivery, contract variants, and effect-ledger grading. Its associated manuscript should be treated according to its current publication status; the public repository is the directly inspectable artifact.

- Cao, Z. et al. (2026). [Trial by Trace: Benchmarking AI Agent Harnesses for Reliability and Failure Attribution](https://arxiv.org/abs/2610.32285). *arXiv preprint*. Introduces TraceTrial-Bench, with trajectory tracing, multi-source evidence acquisition, and run-level failure attribution across agent harnesses.
- Im, S. (2026). [When Evaluators of AI Agents Disagree: An Empirical Study of Native Scoring, LLM Judges, and Commit-Boundary Checks on tau2-bench](https://arxiv.org/abs/2611.14581). *arXiv preprint*. Compares four evaluation approaches on shared agent episodes and audits them against independently annotated human labels.

## Reading guidance

When using a source, check the original paper for:
- the exact task and population studied;
- the metric definition;
- the experimental conditions;
- the authors' stated limitations;
- whether the source is peer-reviewed, a preprint, or a living benchmark.

A result from one benchmark should not be generalised to all model families, agent environments, or deployment settings without additional evidence.
