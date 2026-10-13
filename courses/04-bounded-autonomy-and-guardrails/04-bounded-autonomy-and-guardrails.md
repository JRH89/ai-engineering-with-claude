# Course 4 — Bounded Autonomy and Guardrails with Claude and Claude Code

**Syllabus order:** 4 of 4 · **Estimated course time:** 8 hours · **Lessons:** 6

**Course materials:** [Complete lesson materials](materials/Bounded_Autonomy_and_Guardrails_Complete_Materials.md)  
**Video archives:** Direct downloads are linked under lessons when available.
**Local code:** [cd15827 exercise repo](repositories/cd15827/) | [shared cd14715 orchestration lesson](../01-harness-engineering/repositories/cd14715/)  
**Upstream repositories:** [cd15827 exercise repo](https://github.com/udacity/cd15827-Claude-AI-Engineer-Bounded-Autonomy-Guardrails) | [shared cd14715 orchestration lesson](https://github.com/udacity/cd14715-claude-code-classroom)

Constrain multi-agent systems with deterministic guardrails, scoped subagents, and policy enforcement. Follow the lessons below in order. Each lesson links to its materials and to the matching local exercise folder. Read the exercise README, start in its starter folder, and use the documented verification command before consulting the solution folder.

For local runs, follow each project's README for its language version, dependencies, and environment setup. API-backed exercises need your own Anthropic API access and a local environment variable; Vocareum credentials require course workspace access. Some exercises use fixtures or mocks and can run without a live API key. Never commit credentials.

The cd14715 classroom lessons are shared with Course 1, so they live once in that course's repositories folder.

## Lessons

> **Numbering:** Plan lessons start at 0; linked course materials retain the syllabus labels such as `LESSON 1`.

### Lesson 0 — Introduction to Bounded Autonomy and Guardrails with Claude and Claude Code

- **Focus:** Review the course outcomes, prerequisites, resources, workspace, repositories, and API-key setup.
- **Materials:** [Open the course document and find LESSON 1](materials/Bounded_Autonomy_and_Guardrails_Complete_Materials.md).
- **Do:** Preview the two themes: agents coordinating within assigned scopes and rules that code enforces even when an agent behaves unexpectedly.
- **Code:** [Bounded Autonomy repo](repositories/cd15827).
- **Finish when:** You can distinguish a prompt guideline from a deterministic boundary enforced by the program.

### Lesson 1 — Introduction to Multi-Agent Orchestration

- **Focus:** Learn orchestrators, subagents, sequential and parallel work, producer-reviewer and competing-agent patterns, and state management.
- **Materials:** [Open the course document and find LESSON 2](materials/Bounded_Autonomy_and_Guardrails_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Introduction_to_Multi-Agent_Orchestration%2520Videos.zip).
- **Do:** Draw a multi-agent design for a complex task. Assign each worker a scope, decide what context/state to share, and show how results are reviewed.
- **Code:** [Multi-agent orchestration classroom demo](../01-harness-engineering/repositories/cd14715/lesson-10-multi-agent-orchestration).
- **Finish when:** You can justify an orchestration pattern and explain how state and partial failures are handled.

### Lesson 2 — Orchestrate Multi-Agent Systems

- **Focus:** Use the Claude Agent SDK to coordinate specialized agents for a multi-step business workflow.
- **Materials:** [Open the course document and find LESSON 3](materials/Bounded_Autonomy_and_Guardrails_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Orchestrate_Multi-Agent_Systems%2520Videos.zip).
- **Do:** Follow the sales-opportunity qualification exercise in the materials or course workspace. Trace what the coordinator delegates, what each specialist returns, and how the final decision is assembled.
- **Code:** [Multi-agent orchestration classroom demo](../01-harness-engineering/repositories/cd14715/lesson-10-multi-agent-orchestration) · [Bounded Autonomy exercises](repositories/cd15827).
- **Finish when:** The workflow uses scoped specialists and produces a clear, coherent handoff or qualification result.

### Lesson 3 — Build a Hub-and-Spoke Multi-Agent System

- **Focus:** Build a manufacturing QC pipeline with scoped subagents, parallel execution, validated structured handoffs, and a bounded refinement loop.
- **Materials:** [Open the course document and find LESSON 4](materials/Bounded_Autonomy_and_Guardrails_Complete_Materials.md).
- **Do:** Complete the four steps in order: scoped subagents, parallel spawn, structured handoff, and refinement loop. Run the scoped test named in each README.
- **Code:** [Hub-and-Spoke project](repositories/cd15827/Build%20a%20Hub-and-Spoke%20Multi-Agent%20System).
- **Finish when:** Checks pass, evidence is validated across agent boundaries, and refinement cannot loop without a bound.

### Lesson 4 — Enforce Agent Compliance with Deterministic Hooks

- **Focus:** Enforce banking-agent rules in code: require KYC before money movement, normalize tool output, and redirect risky transfers.
- **Materials:** [Open the course document and find LESSON 5](materials/Bounded_Autonomy_and_Guardrails_Complete_Materials.md).
- **Do:** Complete the three steps: KYC gate, output normalization, and interception/handoff. Run the comparison harness against prompt-only behavior.
- **Code:** [Deterministic Hooks project](repositories/cd15827/Enforce%20Agent%20Compliance%20with%20Deterministic%20Hooks).
- **Finish when:** The required actions are blocked or redirected by hooks and the tests demonstrate the enforcement boundary.

### Lesson 5 — Project: Enterprise Multi-Agent Code Review Orchestrator

- **Focus:** Build an enterprise-oriented code review tool that routes review work across specialized agents and tools.
- **Materials:** [Open the course document and find LESSON 6](materials/Bounded_Autonomy_and_Guardrails_Complete_Materials.md).
- **Do:** Follow the project workspace instructions. Run the orchestrator on the supplied code-review scenario, inspect the delegated work, and record how the system checks or combines findings.
- **Code:** [Bounded Autonomy upstream repo](repositories/cd15827) · [Related classroom orchestration demo](../01-harness-engineering/repositories/cd14715/lesson-10-multi-agent-orchestration).
- **Finish when:** You can demonstrate the review flow, name each agent's scope, and explain how findings are checked before they reach the final result.

## Course wrap-up

Keep the Hub-and-Spoke and hook test results, plus the code-review run evidence. Together, they show how you combine agent autonomy with explicit scope, validated handoffs, and deterministic enforcement.
