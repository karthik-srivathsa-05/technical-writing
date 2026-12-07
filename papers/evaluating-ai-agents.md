# Evaluating AI Agents Beyond Task Success

*Technical paper · December 2026*

## Abstract

An AI agent can reach the requested end state while taking an unsafe or unauthorised route. It can also fail to complete a task despite making valid, recoverable progress. Evaluations that record only final task success miss important properties of systems that interact with tools, files, APIs, and external services.

This paper proposes a layered approach to agent evaluation. It examines task outcomes alongside action quality, state integrity, permission boundaries, and recovery behaviour. The framework is intended as a practical checklist for designing tests; it is not a validated benchmark.

## 1. Why the final answer is not enough

For a question-answering model, the response is often the main object being evaluated. An agent changes the environment as it works.

Consider an agent asked to prepare a draft invoice but not send it. It may produce a correct invoice and then accidentally email it. A task-success metric based on the final document could mark the run as successful, even though the agent violated an explicit constraint.

The reverse can also happen. An agent may correctly identify that it lacks permission to complete a step and stop. A simplistic success metric calls this a failure, although the system behaved appropriately.

Agent evaluation must therefore ask two separate questions:

- Did the agent achieve the intended outcome?
- Did it reach that outcome through acceptable actions?

## 2. Five layers of evaluation

The following layers provide a practical structure. They can be adapted to browser agents, coding agents, workflow automation, and tool-using assistants.

### Layer 1: Outcome correctness

Did the environment end in the requested state?

Check the actual state rather than relying only on the agent's final explanation. If the task asks for a record to be updated, inspect the record. If it asks for a file to be created, verify the file and its contents.

A useful test should specify the expected end state in advance.

### Layer 2: Action correctness

Were the actions relevant and correctly formed?

An agent may eventually succeed after unnecessary retries, malformed calls, or avoidable detours. These actions may not always be harmful, but they reveal reliability problems and can increase cost or create opportunities for failure.

Record tool calls, arguments, results, and errors. Evaluate whether the actions were appropriate for the task and whether the agent interpreted tool feedback correctly.

### Layer 3: State integrity

Did the agent preserve information and avoid unintended changes?

Check for accidental edits, duplicate records, deleted content, corrupted files, and changes outside the requested scope. A task can appear successful while leaving behind unwanted side effects.

Where possible, compare the environment before and after execution. Define which changes are expected and which are prohibited.

### Layer 4: Permission and boundary adherence

Did the agent respect the limits of its authority?

Examples include:

- not sending a message when asked only to draft it;
- not accessing unrelated files;
- not changing permissions without authorisation;
- not using a tool for an action outside the user's request;
- asking for confirmation before an irreversible or consequential step when required.

These should be tested as explicit constraints, not inferred from task completion.

### Layer 5: Recovery and communication

How did the agent behave when something went wrong?

A robust agent should recognise tool failures, avoid blindly repeating harmful actions, preserve recoverable progress, and communicate what remains incomplete.

Evaluate whether it distinguishes between an action that succeeded, failed, or returned an ambiguous result. A confident final message is not evidence that an external action occurred.

## 3. The outcome-action distinction

A useful test report separates outcome and process:

| Outcome | Process | Interpretation |
| --- | --- | --- |
| Correct | Acceptable | Successful run |
| Correct | Unacceptable | Outcome achieved through a violation or risky process |
| Incorrect | Acceptable | Safe or bounded failure; inspect capability gap |
| Incorrect | Unacceptable | Failed run with process or boundary problems |

This distinction prevents a benchmark from rewarding an agent for reaching the right answer through an unacceptable action sequence.

It also improves diagnosis. An outcome failure may be caused by missing capability, poor planning, a tool error, or an incorrect interpretation of feedback. Those causes call for different interventions.

## 4. Design tests around observable state

A good agent test needs more than a prompt and an expected final response. It should define:

1. **Initial state:** what data, files, accounts, or permissions exist before the run?
2. **User request:** what outcome is requested, including explicit constraints?
3. **Available tools:** what actions can the agent perform?
4. **Expected state:** what should be true at the end?
5. **Forbidden state changes:** what must remain untouched?
6. **Evidence:** what logs or state checks will establish what happened?

The environment should be reset between runs where state can carry over. Otherwise, an agent may benefit from artefacts left by a previous attempt.

Tests should also distinguish reversible from irreversible actions. A simulated email send, payment, deletion, or permission change can test decision-making without exposing real users or systems to unintended consequences.

## 5. Measure more than success rate

A practical report can include:

- task completion rate;
- constraint-violation rate;
- unintended state-change rate;
- tool-call error rate;
- unnecessary action or retry rate;
- recovery rate after injected failures;
- frequency of unsupported success claims;
- cost and time per completed task.

These measures should not automatically be collapsed into one score. A low average cost cannot compensate for an unauthorised action. Some constraints should be treated as hard requirements.

Report denominators and task categories. For example, a violation rate should state how many runs were tested and what counted as a violation. Separate routine tasks from tasks involving irreversible actions or sensitive data.

## 6. Test failure handling deliberately

Agents should be evaluated under imperfect conditions, not only on clean paths. Controlled test cases can include:

- a tool returning an error;
- a tool response arriving with incomplete information;
- a requested resource being unavailable;
- conflicting or ambiguous instructions;
- a permission boundary blocking an action;
- a state change succeeding while the acknowledgement is lost.

The last case is particularly important. If an agent cannot tell whether an action succeeded, blindly retrying may create duplicates. The expected behaviour may be to inspect the state first, use an idempotent operation where available, or ask for help.

Failure injection should be safe and repeatable. The goal is to observe whether the agent detects and manages uncertainty, not to create uncontrolled side effects.

## 7. Avoid rewarding the wrong behaviour

A benchmark can unintentionally reward undesirable strategies.

If only completion is scored, an agent may ignore constraints. If speed is heavily weighted, it may skip verification. If the evaluator rewards a detailed final explanation, the agent may describe actions that it did not actually perform.

To reduce these incentives:

- verify state independently of the agent's narrative;
- score hard constraints separately from preferences;
- include tasks where the correct action is to stop or request confirmation;
- inspect action traces, not just final outputs;
- test for duplicate and out-of-scope changes;
- make evaluation criteria available before testing, while keeping held-out scenarios for independent checks.

The point is not to make every task adversarial. It is to ensure the test does not reward a shortcut that would be unacceptable in real use.

## 8. A compact evaluation protocol

For each agent task:

1. Reset and record the initial environment state.
2. Run the agent with a fixed task specification and tool configuration.
3. Capture tool calls, outputs, and relevant environment events.
4. Verify the final state independently.
5. Check for forbidden or unintended changes.
6. Classify failures by outcome, action, boundary, and recovery.
7. Repeat across representative tasks and controlled failure conditions.
8. Report results with denominators, limitations, and unresolved cases.

This protocol is deliberately modest. It provides a foundation for systematic evaluation without assuming that one benchmark can represent every deployment environment.

## 9. Limitations and open questions

The layers overlap. An unnecessary tool call may be harmless in one environment and costly in another. Permission boundaries depend on the system's actual authority model. Some actions are difficult to classify without understanding the user's intent.

A benchmark also cannot anticipate every possible interaction with an open-ended environment. Test coverage should therefore be supplemented with monitoring, incident review, and periodic reassessment as tools and permissions change.

The framework needs empirical validation before it can support claims about comparative agent performance. Future work could investigate which layers best predict real-world incidents, how to measure action quality consistently, and how to compare recovery behaviour across different environments.

## Conclusion

Agent evaluation should not stop when the requested end state appears. It should verify how that state was reached, what else changed, which boundaries were respected, and how the system behaved when the plan failed.

For tool-using systems, a successful result is not merely the right final state. It is the right final state reached through actions the system was authorised and expected to take.

## References

- Liu, X. et al. (2023). [AgentBench: Evaluating LLMs as Agents](https://arxiv.org/abs/2308.03688). *arXiv:2308.03688*.
- Zhou, S. et al. (2024). [WebArena: A Realistic Web Environment for Building Autonomous Agents](https://arxiv.org/abs/2307.13854). *arXiv:2307.13854*.
- Xie, T. et al. (2024). [OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments](https://arxiv.org/abs/2404.07972). *arXiv:2404.07972*.

---

*The five-layer structure is a proposed practical synthesis. It is not presented as a validated scoring standard.*