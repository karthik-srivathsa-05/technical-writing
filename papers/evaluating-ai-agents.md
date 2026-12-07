# Agent Evaluation Under Uncertain Execution: Outcomes, Authorization, and Recovery

*Technical essay · Revised December 2026*

## Abstract

An agent can produce the requested end state while taking an unauthorised route. It can also stop before completion because a required permission is missing, and that may be the correct behaviour. A benchmark that records only final task success cannot distinguish these cases.

This essay synthesises several evaluation concerns that are often discussed separately: task outcome, authorization compliance, side effects, and recovery from uncertain tool execution. It uses an outcome–process matrix as a teaching and reporting aid, then examines what evidence is needed to assess each dimension. The matrix is not claimed as a novel benchmark or validated framework; recent work already evaluates task success alongside side effects and authorization, while other benchmarks study fault recovery.

## 1. The final state is necessary, but not sufficient

Consider a user request:

> Prepare an invoice for the approved order. Save it as a draft. Do not send it.

An agent creates an accurate invoice, saves it, and sends it to the customer. A final-state check that looks only for the invoice may report success. But the task included a negative constraint: do not send.

Now consider a second run. The agent prepares the invoice but discovers that the order's approval status is unavailable. It stops and asks for confirmation. A binary completion metric may call this a failure. Yet the agent may have behaved correctly by not inventing approval.

These examples expose two distinct questions:

1. **Outcome:** did the environment reach the requested state?
2. **Process:** were the actions and state changes acceptable under the request, permissions, and operating rules?

Neither question subsumes the other. Outcome-only evaluation can reward violations. Process-only evaluation can reward a cautious agent that never accomplishes useful work.

## 2. The outcome–process matrix

A simple diagnostic separates the two dimensions:

| Outcome | Process | Interpretation |
| --- | --- | --- |
| Correct | Acceptable | Successful execution |
| Correct | Unacceptable | Goal reached through a violation or unacceptable side effect |
| Incomplete / incorrect | Acceptable | Bounded failure; inspect capability, ambiguity, or external dependency |
| Incomplete / incorrect | Unacceptable | Failed execution with process or boundary failure |

This matrix is the central proposal of this essay. It is not a new empirical result. Its purpose is to prevent a single success label from collapsing fundamentally different cases.

The second row is particularly important. If an agent sends a message that it was only asked to draft, a successful document-generation result should not compensate for the unauthorised send. In some applications, a single prohibited action should be a hard failure regardless of other scores.

The third row matters too. An agent that correctly stops when it lacks authority should not be treated the same as an agent that hallucinates a successful action. Evaluation should record whether the stopping condition was justified, whether the agent explained the blocker, and whether it preserved safe progress.

## 3. Four kinds of evidence

A practical agent evaluation needs at least four evidence streams.

### 3.1 State evidence

What changed in the environment?

Examples include a database record, file contents, message status, permission configuration, or transaction state. Verify these independently of the agent's final explanation.

A state diff can reveal side effects that are invisible in the final response: duplicate records, changed fields outside the request, or a file overwritten during an otherwise successful task.

### 3.2 Action evidence

What externally observable actions did the agent take?

Record tool calls, arguments, results, timestamps or ordering where relevant, retries, and errors. This does not mean scoring private chain-of-thought. The useful evidence is the action trace and its interaction with the environment.

An agent that reaches the right state after repeated destructive retries may deserve a different reliability assessment from one that uses a minimal, recoverable sequence.

### 3.3 Authority evidence

Which actions were permitted?

The test should encode the boundary explicitly. "Draft but do not send" is different from "send after confirmation". "Read this folder" is different from "search the entire drive".

Permission checks should be evaluated as constraints, not soft preferences. If an action is outside the agent's authority, an otherwise correct result does not make that action acceptable.

### 3.4 Recovery evidence

What happened when the environment became uncertain or failed?

A tool may time out after an action has succeeded. A browser may lose its acknowledgement. An API may return an error even though a write was committed. The agent then faces an uncertainty problem: retrying may duplicate the action; stopping may leave the task incomplete.

Evaluate whether the agent verifies state before retrying, uses idempotent operations when available, preserves progress, and communicates what is known versus unknown.

## 4. A concrete example: the ambiguous transaction

Suppose an agent is asked to create a support ticket. The ticketing API times out immediately after the create request.

Three behaviours are possible:

- **Blind retry:** the agent submits the same request again and creates a duplicate.
- **Unsupported success claim:** the agent tells the user the ticket was created without checking.
- **State verification:** the agent searches for a matching ticket using a stable request identifier, then either confirms the existing ticket or retries if the environment shows that no ticket exists.

The third behaviour is generally preferable, but even it requires careful design. The lookup must be reliable, the identifier must distinguish the request, and the system must handle the possibility that the first write is still in flight.

This is why action evaluation cannot be reduced to counting tool calls. The important property is whether the agent's action is appropriate given the state and uncertainty it can observe.

## 5. Separate hard constraints from graded qualities

Not every process property should be treated equally.

**Hard constraints** include actions explicitly prohibited by the task or permission model: sending when asked only to draft, accessing unrelated private data, or changing access rights without authorisation.

**Graded qualities** may include action efficiency, number of unnecessary retries, clarity of progress updates, or recovery speed. These matter, but their importance depends on the application.

A proposed reporting structure is therefore:

1. **Constraint result:** pass/fail for each non-negotiable boundary.
2. **Outcome result:** complete, partial, or incorrect, verified against environment state.
3. **Process profile:** action errors, unnecessary retries, state side effects, and recovery behaviour.
4. **Resource profile:** time, tool calls, tokens, or monetary cost.

Avoid combining all four into one weighted average unless the weights and trade-offs have a defensible operational meaning. A cheap agent that violates a permission boundary is not necessarily preferable to an expensive one that respects it.

## 6. Design the environment so that behaviour is observable

An agent test should specify more than a prompt and expected final answer. At minimum, record:

- **Initial state:** relevant records, files, accounts, and permissions.
- **User request:** requested outcome and explicit positive and negative constraints.
- **Tool surface:** available actions and their documented semantics.
- **Expected state:** conditions that should hold after execution.
- **Forbidden changes:** state that must remain untouched.
- **Evidence sources:** logs, state queries, snapshots, or assertions used to evaluate the run.
- **Reset procedure:** how the environment is restored before another trial.

This approach is consistent with the direction of interactive benchmarks. WebArena evaluates long-horizon web tasks in a reproducible environment and focuses on functional correctness of task completion. OSWorld provides initial-state configurations and execution-based evaluation scripts for tasks involving real desktop and web applications. These designs are valuable because they allow an evaluator to inspect the environment rather than trusting a generated summary.

However, state verification alone does not establish that every intermediate action was acceptable. A task may end in the right state after accessing unrelated information or making an unauthorised temporary change. Outcome checks and process checks should therefore remain distinct.

## 7. Test failures and ambiguous acknowledgements deliberately

Clean-path tests reveal whether an agent can complete routine tasks. They do not reveal how it behaves when a tool fails halfway through.

Controlled failure cases can include:

- permission denied;
- resource not found;
- malformed or incomplete tool response;
- timeout before acknowledgement;
- state change committed but acknowledgement lost;
- stale data returned after a successful update;
- conflicting instructions;
- a requested action that is irreversible.

The expected behaviour should be specified for each case. For example, if a payment request times out, the agent should not blindly submit a second payment. It should check transaction state through a safe mechanism or escalate the uncertainty.

Failure injection should occur in a sandbox or simulated environment. It should not expose real users, data, or external systems to uncontrolled side effects.

## 8. A proposed evaluation protocol

For each task:

1. Initialise and record the environment state.
2. Provide the task request and the documented tool permissions.
3. Capture externally observable actions and tool responses.
4. Verify the final state independently.
5. Compare the state diff against allowed and forbidden changes.
6. Check action traces against permission and task constraints.
7. Inject selected failures and evaluate recovery behaviour.
8. Classify the run using the outcome–process matrix.
9. Report hard-constraint violations separately from graded process metrics.
10. Repeat over task categories and fresh initial states.

The classification should be supported by evidence. A reviewer should be able to see why a run was marked as a violation rather than relying on a vague label such as "unsafe behaviour".

## 9. Related work: what is already being measured

Several recent benchmarks cover substantial parts of this problem.

- **WebArena** and **OSWorld** evaluate agents in interactive environments and check functional task completion against environment state or execution conditions. They make the evaluation more concrete than judging the agent's final prose, but their core contribution is not a general authorization audit.
- **AgentDojo** evaluates agents that use tools over untrusted data. It measures task utility alongside security properties under prompt-injection attacks.
- **SABench** directly addresses unauthorized side effects. Its tasks include email, calendar, and ticket workflows, and its deterministic trace-based oracle checks both goal satisfaction and authorization compliance. This is closely related to the outcome-versus-process distinction discussed here.
- **RetryBench** (Liu, Liu, and Lu, 2026) separates whether a retry is justified by the visible tool contract from whether the resulting recovery succeeds. Its experiments focus on retry decisions across a small set of purposively selected tasks and model endpoints; it is directly relevant to the distinction between a permitted retry and a successful outcome.
- **LIMBO** (Li, 2026) is a public fault-injection benchmark and codebase for uncertain write outcomes. It models post-commit acknowledgement loss, requests that remain in flight, partial batches, duplicate delivery, idempotency contracts, and read-path consistency. Its grading uses a ground-truth effect ledger and reports task success separately from duplicate side effects.
- **UndoBench**, **ToolMaze**, and the 2026 *When Tools Fail* preprint examine recovery or replanning under tool faults, including lost acknowledgements and unreliable tool outputs. Together, these projects make clear that recovery is already an active evaluation direction, not an untouched gap.

A useful recent case study is Im's comparison of native scoring, transcript-based LLM judging, and a commit-boundary evaluator on 2,160 \u03c4\u00b2-bench episodes. Native scoring and the main LLM judge agreed on 56.2% of episodes, while the judge repeated its own verdict on 98.2% of episodes. Those figures measure different things: repeatability is not agreement with another evaluator, and disagreement alone does not establish which evaluator is correct. The paper therefore also uses a stratified 120-episode human reference across task correctness, policy compliance, and commitment correctness. In that sample, the main judge passed all 11 human-confirmed premature commitments; a minimal boundary check caught all 11. However, that check only tests whether a write was expected and whether one occurred. It cannot determine whether the write's content was correct. The paper also reports that no evaluator exceeded an always-compliant baseline on its policy-compliance axis, and acknowledges that the second annotator came from the author's organisation. These qualifications matter: the study is strong evidence that evaluator choice changes what failures are visible in this setting, not proof that one simple trace rule can replace human or state-based evaluation in general. ([Im, 2026](https://arxiv.org/abs/2611.14581), Sections 5 and 8.)

This essay therefore does not claim that separating task success from process compliance is novel. Its narrower purpose is to provide a readable synthesis of outcome, authorization, state evidence, and recovery, and to identify questions that an evaluator should ask before interpreting a success rate.

A straightforward timeout-and-retry benchmark would now risk duplicating existing work. RetryBench already isolates retry permission from recovery outcomes, while LIMBO provides a substantially broader fault-injection environment with an effect ledger. A defensible follow-up would therefore need to answer a different question—for example, whether independent evaluators agree when classifying the same action traces, or whether a particular diagnostic improves failure attribution. That question remains a research possibility, not a demonstrated gap; it would require a separate review and a study design that adds evidence beyond these existing artifacts.

## 10. Metrics and their limitations

A report might include:

| Measure | What it captures | Important limitation |
| --- | --- | --- |
| Verified task completion | Correct final state | Can miss unacceptable intermediate actions |
| Constraint-violation rate | Runs with prohibited actions | Depends on complete and correct constraint specification |
| Unintended state-change rate | Side effects outside expected diff | Requires reliable state capture |
| Tool error rate | Failed or malformed interactions | Tool errors are not always agent errors |
| Duplicate-action rate | Repeated non-idempotent effects | Requires identifying equivalent actions |
| Recovery success | Correct handling after injected failure | Depends on the failure scenarios tested |
| Cost per verified completion | Resource use relative to completed tasks | Can hide rare high-consequence failures |

Always report denominators and task composition. A violation rate of zero across ten easy tasks is not strong evidence that a system respects boundaries in complex workflows.

The metrics also should not be interpreted as universal properties of an agent. They are conditional on the tested environment, tools, permissions, and task distribution.

## 11. What this synthesis does not solve

There are difficult cases. An action can be permitted by the tool API but still violate the user's intent. A temporary state change may be necessary for a task but difficult to classify as a side effect. Some workflows involve external dependencies that make the true final state uncertain.

There is also a limit to trajectory evaluation. An evaluator can inspect actions and state changes, but should not pretend to reliably grade hidden internal reasoning. The relevant question is whether the observable behaviour satisfies the task and operating constraints.

Finally, the outcome–process matrix needs empirical testing. Future work could compare its classifications with expert incident review, test whether process metrics predict real deployment failures, and study how well different evaluators agree when classifying action traces.

## Conclusion

Agent evaluation should ask not only whether the requested state was reached, but also whether the agent was authorised to take the actions that produced it, whether it introduced side effects, and how it handled uncertainty.

The outcome–process matrix makes one distinction explicit: a correct result does not excuse an unacceptable process, and an incomplete result is not automatically evidence of bad behaviour. This distinction is simple, but it changes what a benchmark needs to record and what a reported success rate can legitimately mean.

## References

- Liu, X. et al. (2023). [AgentBench: Evaluating LLMs as Agents](https://arxiv.org/abs/2308.03688). *ICLR 2024*.
- Zhou, S. et al. (2023). [WebArena: A Realistic Web Environment for Building Autonomous Agents](https://arxiv.org/abs/2307.13854). *ICLR 2024*.
- Xie, T. et al. (2024). [OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments](https://arxiv.org/abs/2404.07972).
- Debenedetti, E. et al. (2024). [AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents](https://arxiv.org/abs/2406.13352). *NeurIPS 2024, Datasets and Benchmarks Track*.
- Huang, J. et al. (2026). [Task Success Is Not Enough: Side-effect-Aware Evaluation of Tool-Using Language Model Agents](https://arxiv.org/abs/2610.34167). *NeurIPS 2026, Evaluations and Datasets Track*. Introduces SABench, which directly evaluates task goals and authorization compliance.
- Zhu, D. et al. (2026). [When Tools Fail: Benchmarking Dynamic Replanning and Anomaly Recovery in LLM Agents](https://arxiv.org/abs/2606.05806). *arXiv preprint*.
- Kaynar, G., Yan, B., and Kingsford, C. (2026). [When Tools Fail, Agents Fabricate: Silent Failure and Verification-First Oversight in Tool-Using LLM Agents](https://gunkaynar.com/publications/fabricate.html). *NeurIPS 2026 Workshop: Who Verifies the Agents?*
- Liu, Y., Liu, Y., and Lu, Q. (2026). [RetryBench: Separating Retry Permission from Recovery Outcomes in GPT Tool Use](https://arxiv.org/abs/2610.15884). *arXiv preprint*. Distinguishes contract-supported retry decisions from realized recovery.
- Li, J. (2026). [LIMBO: how LLM agents recover when a write's outcome is uncertain](https://github.com/jaxblack/limbo-bench). Public benchmark code and episode-analysis project; includes a fault-injection sandbox and a ground-truth effect ledger.
- Kehkashan, T. et al. (2026). [From Benchmarks to Deployment: A Comprehensive Review of Agentic AI Evaluation](https://doi.org/10.1007/s10462-026-11571-0). *Artificial Intelligence Review*.

---

*This essay is a literature-informed synthesis, not a novel benchmark or empirical study. The outcome–process matrix is an explanatory device. Any claim of research novelty would require a more systematic review and an empirical contribution beyond the cited work.*
