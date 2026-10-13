# Course 3 — Agent Evaluation and Observability with Claude

**Syllabus order:** 3 of 4 · **Estimated course time:** 7 hours · **Lessons:** 9

**Course materials:** [Complete lesson materials](materials/Agent_Evaluation_and_Observability_Complete_Materials.md)  
**Video archives:** Direct downloads are linked under lessons when available.
**Local code:** [cd15552 exercise repo](repositories/cd15552/) | [shared cd14715 classroom lessons](../01-harness-engineering/repositories/cd14715/)  
**Upstream repositories:** [cd15552 exercise repo](https://github.com/udacity/cd15552-Claude-AI-Engineer-Evaluation-and-Observability) | [shared cd14715 classroom lessons](https://github.com/udacity/cd14715-claude-code-classroom)

Build reliable Claude pipelines with structured outputs, evaluation, observability, retries, human review, and resilient multi-source synthesis. Follow the lessons below in order. Each lesson links to its materials and to the matching local exercise folder. Read the exercise README, start in its starter folder, and use the documented verification command before consulting the solution folder.

For local runs, follow each project's README for its language version, dependencies, and environment setup. API-backed exercises need your own Anthropic API access and a local environment variable; Vocareum credentials require course workspace access. Some exercises use fixtures or mocks and can run without a live API key. Never commit credentials.

The cd14715 classroom lessons are shared with Course 1, so they live once in that course's repositories folder.

## Lessons

> **Numbering:** Plan lessons start at 0; linked course materials retain the syllabus labels such as `LESSON 1`.

### Lesson 0 — Introduction to Agent Evaluation and Observability with Claude

- **Focus:** Review course outcomes, prerequisites, resources, and the systems you will build and assess.
- **Materials:** [Open the course document and find LESSON 1](materials/Agent_Evaluation_and_Observability_Complete_Materials.md).
- **Do:** Preview the course projects and note which lessons build document extraction, evaluation, and multi-source synthesis.
- **Code:** [Evaluation and Observability repo](repositories/cd15552).
- **Finish when:** You can describe the course sequence and distinguish evaluation from production observability.

### Lesson 1 — Introduction to Structured Outputs

- **Focus:** Understand how schemas constrain model output shape, types, and allowed values so applications can consume results reliably.
- **Materials:** [Open the course document and find LESSON 2](materials/Agent_Evaluation_and_Observability_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Introduction_to_Structured_Outputs%2520Videos.zip).
- **Do:** Design a small extraction schema. Decide which fields are required, which values are allowed, and how the result should represent absent evidence.
- **Code:** [Structured Outputs classroom demo](../01-harness-engineering/repositories/cd14715/lesson-07-structured-outputs).
- **Finish when:** Your proposed output is specific enough for downstream code to validate and use.

### Lesson 2 — Implement Structured Outputs

- **Focus:** Define a Zod schema and enforce structured results in the Claude Agent SDK.
- **Materials:** [Open the course document and find LESSON 3](materials/Agent_Evaluation_and_Observability_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Implement_Structured_Outputs%2520Videos.zip).
- **Do:** Run the product-review analyzer demo, inspect its schema and structured result, then complete the Meeting Notes Analyzer starter exercise and run its checks.
- **Code:** [Structured Outputs lesson](../01-harness-engineering/repositories/cd14715/lesson-07-structured-outputs).
- **Finish when:** The exercise returns the expected fields and constraints, and you know how the code handles an invalid or exhausted result.

### Lesson 3 — Build a Resilient Mortgage Document Extraction System

- **Focus:** Design extraction that represents missing evidence honestly, classifies before extracting, and catches mathematical inconsistency.
- **Materials:** [Open the course document and find LESSON 4](materials/Agent_Evaluation_and_Observability_Complete_Materials.md).
- **Do:** Complete the four steps in order: resilient schema, two-pass classify/extract flow, extractor prompt, and arithmetic validator.
- **Code:** [Mortgage Extraction project](repositories/cd15552/Build%20a%20Resilient%20Mortgage%20Document%20Extraction%20System).
- **Finish when:** The scoped checks pass and the system preserves what the source said, omitted, or contradicted.

### Lesson 4 — Agent Evaluation and Metrics

- **Focus:** Evaluate task completion, response quality, tool use, and system metrics at response, step, or trajectory level.
- **Materials:** [Open the course document and find LESSON 5](materials/Agent_Evaluation_and_Observability_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Agent_Evaluation%2520Videos.zip).
- **Do:** For one agent task, write measurable success and quality criteria. Choose evaluation granularity and the operational metrics you would watch.
- **Code:** [Evaluating Agents classroom lesson](../01-harness-engineering/repositories/cd14715/lesson-12-evaluating-agents).
- **Finish when:** Your evaluation plan distinguishes task quality from runtime/operational health and names concrete measures.

### Lesson 5 — Evaluate Agents Built with Claude Agent SDK

- **Focus:** Build automated evaluators using traces, test cases, schema checks, and repeatable scoring.
- **Materials:** [Open the course document and find LESSON 6](materials/Agent_Evaluation_and_Observability_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Evaluate_Agents_Built_with_Claude_Agent_SDK%2520Videos.zip).
- **Do:** Run or complete the evaluator example. Include at least one expected success and one deliberately failing case, then inspect the trace and evaluation output.
- **Code:** [Evaluating Agents classroom lesson](../01-harness-engineering/repositories/cd14715/lesson-12-evaluating-agents).
- **Finish when:** The evaluator catches the designed failure and produces a result that can be compared across runs.

### Lesson 6 — Build a Validated, Routed Insurance Policy Extraction Pipeline

- **Focus:** Handle fixable versus irrecoverable extraction errors, batch work against an SLA, add an independent reviewer, and route cases to humans deterministically.
- **Materials:** [Open the course document and find LESSON 7](materials/Agent_Evaluation_and_Observability_Complete_Materials.md).
- **Do:** Complete the four project steps: retry with error feedback, batch/SLA handling, independent review, and human-in-the-loop routing.
- **Code:** [Insurance Pipeline project](repositories/cd15552/Build%20a%20Validated%2C%20Routed%20Insurance%20Policy%20Extraction%20Pipeline).
- **Finish when:** The checks pass and each retry, escalation, approval, or review decision follows an explicit rule.

### Lesson 7 — Investigate Supply Chain Risk with Multi-Source Synthesis

- **Focus:** Synthesize disagreeing evidence sources while preserving provenance, escalating by explicit criteria, and surviving source failures.
- **Materials:** [Open the course document and find LESSON 8](materials/Agent_Evaluation_and_Observability_Complete_Materials.md).
- **Do:** Complete the project exercises. Examine a run with conflicting sources and one with an unavailable source.
- **Code:** [Supply Chain Risk project](repositories/cd15552/Investigate%20Supply%20Chain%20Risk%20with%20Multi-Source%20Synthesis).
- **Finish when:** The briefing attributes evidence, marks disagreement, follows escalation criteria, and still completes useful work when a source fails.

### Lesson 8 — Project: Agent Evaluation and Observability with Claude

- **Focus:** Operate three systems built in the course, deliberately test failure behavior, and defend design decisions with evidence; the syllabus specifies no new code.
- **Materials:** [Open the course document and find LESSON 9](materials/Agent_Evaluation_and_Observability_Complete_Materials.md).
- **Do:** Run the project systems, break them on purpose using documented cases, save outputs, and write an evidence-based project review.
- **Code:** [Evaluation and Observability project](repositories/cd15552/Project-Evaluation%20and%20Observability%20Project).
- **Finish when:** Your review contains real success/failure evidence and explains what the systems do well and where their limits are.

## Course wrap-up

Keep the schema, evaluation outputs, project test results, and failure-case evidence. Together they show both how the systems are built and how their behavior was assessed.
