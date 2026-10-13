# Course 1 — Harness Engineering with Claude and Claude Code

**Syllabus order:** 1 of 4 · **Estimated course time:** 12 hours · **Lessons:** 16

**Course materials:** [Complete lesson materials](materials/Harness_Engineering_Complete_Materials.md)  
**Video archives:** Direct downloads are linked under lessons when available.
**Local code:** [cd15315 exercise repo](repositories/cd15315/) | [cd14715 classroom demos](repositories/cd14715/)  
**Upstream repositories:** [cd15315 exercise repo](https://github.com/udacity/cd15315-Claude-AI-Engineer-Harness-Engineering) | [cd14715 classroom demos](https://github.com/udacity/cd14715-claude-code-classroom)

The course explores the engineering around Claude agents: the agent loop, context and state, orchestration, Claude Code, and Claude Agent SDK patterns. Follow the lessons below in order. Each lesson links to its materials and to the matching local exercise folder. Read the exercise README, start in its starter folder, and use the documented verification command before consulting the solution folder.

For local runs, follow each project's README for its language version, dependencies, and environment setup. API-backed exercises need your own Anthropic API access and a local environment variable; Vocareum credentials require course workspace access. Some exercises use fixtures or mocks and can run without a live API key. Never commit credentials.

The upstream cd15315 project folder has a trailing space in its name, which Windows cannot check out. This clone uses the local workspace/windows-compatible branch, which removes that trailing space while preserving the upstream files and history.

## Lessons

> **Numbering:** Plan lessons start at 0; linked course materials retain the syllabus labels such as `LESSON 1`.

### Lesson 0 — Introduction to Harness Engineering with Claude and Claude Code

- **Focus:** Set up the workspace, API access, and Claude Code; preview the course's harness engineering work.
- **Materials:** [Open the course document and find LESSON 1](materials/Harness_Engineering_Complete_Materials.md).
- **Do:** Follow the workspace instructions. Confirm where the code and course credentials live and complete the warm-up exercise if available.
- **Code:** [Warm-up exercise](repositories/cd14715/lesson-00-warm-up).
- **Finish when:** You can open the workspace, identify the relevant tools and resources, and run the warm-up.

### Lesson 1 — Introduction to Claude 4 Model Architecture

- **Focus:** Compare Haiku, Sonnet, and Opus across capability, speed, and cost.
- **Materials:** [Open the course document and find LESSON 2](materials/Harness_Engineering_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Introduction_to_Claude_4_Model_Architecture%2520Videos.zip).
- **Do:** Make a short model comparison and note which tier fits a simple, moderate, and difficult task.
- **Code:** This model-family overview has no separate local coding exercise; use the course materials and video above.
- **Finish when:** Your notes describe the tradeoffs and justify a model choice by task needs.

### Lesson 2 — Select Claude 4 Models with Claude API

- **Focus:** Select a model through the API, balancing task complexity with response quality, speed, and cost.
- **Materials:** [Open the course document and find LESSON 3](materials/Harness_Engineering_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Select_Claude_4_Models_with_Claude_API%2520Videos.zip).
- **Do:** Run the model-selection exercise and compare model behavior on the same task.
- **Code:** [Model selection lesson](repositories/cd14715/lesson-01-model-selection).
- **Finish when:** The example runs and you can explain why the selected model fits the task.

### Lesson 3 — Introduction to Agentic System Design

- **Focus:** Understand the perception, reasoning, and action loop and the main parts of an agentic system.
- **Materials:** [Open the course document and find LESSON 4](materials/Harness_Engineering_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Introduction_to_Agentic_System_Design%2520Videos.zip).
- **Do:** Sketch a system and label its input/state, reasoning, tools/actions, and stopping condition.
- **Code:** [Agentic architecture lesson](repositories/cd14715/lesson-03-agentic-architecture).
- **Finish when:** Your sketch makes clear how the agent perceives, decides, acts, and stops.

### Lesson 4 — Design Agent Architectures

- **Focus:** Design architectures for complex work; understand specialization, coordination, scale, and resilience.
- **Materials:** [Open the course document and find LESSON 5](materials/Harness_Engineering_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Design_Agent_Architectures%2520Videos.zip).
- **Do:** Compare a single-agent design with a multi-agent design for one complex task. Identify roles, shared state, and failure handling.
- **Code:** [Agentic architecture lesson](repositories/cd14715/lesson-03-agentic-architecture).
- **Finish when:** The chosen architecture has clear responsibilities and a reasoned fit for the task.

### Lesson 5 — Introduction to Claude Agent SDK

- **Focus:** Learn how the SDK configures an agent's goal, tools, permissions, and workflow.
- **Materials:** [Open the course document and find LESSON 6](materials/Harness_Engineering_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Introduction_to_Claude_Agent_SDK%2520Videos.zip).
- **Do:** Run a starter demo and trace a turn from instructions through any tool call to the result.
- **Code:** [Agent SDK lesson](repositories/cd14715/lesson-05-agent-sdk).
- **Finish when:** You can locate where prompts, tools, permissions, and results are configured.

### Lesson 6 — Building Production Agents with Claude Agent SDK

- **Focus:** Build agents that read, process, and write files with clear instructions and structured results.
- **Materials:** [Open the course document and find LESSON 7](materials/Harness_Engineering_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Build_Production_Agents_with_Claude_Agent_SDK%2520Videos.zip).
- **Do:** Run the production-agent example. Review file permissions, task instructions, and how success or errors are returned.
- **Code:** [Agent SDK lesson](repositories/cd14715/lesson-05-agent-sdk) · [Custom tools lesson](repositories/cd14715/lesson-06-custom-tools).
- **Finish when:** The documented workflow runs and its tool access and output are understandable.

### Lesson 7 — Build a Claims Intake Agent with a stop_reason-Driven Loop

- **Focus:** Build a claims agent over three cumulative exercises, dispatching on `stop_reason` to continue tool use, finish, or handle an unexpected state.
- **Materials:** [Open the course document and find LESSON 8](materials/Harness_Engineering_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Build_a_Claims_Intake_Agent_with_a_stop_reason-Driven_Loop%2520Videos.zip).
- **Do:** Complete the numbered exercises in order: loop, tools and audit, then dynamic decomposition. Run the scoped check for each step.
- **Code:** [Claims Intake exercises](repositories/cd15315/Build%20a%20Claims%20Intake%20Agent%20with%20a%20stop_reason-Driven%20Loop).
- **Finish when:** The final scoped checks pass and you can explain how each stop reason affects control flow.

### Lesson 8 — Engineer a Long-Conversation Context Strategy for a Retail Support Copilot

- **Focus:** Prune verbose tool output, preserve case facts, compress resolved conversation under a token budget, and assemble useful context.
- **Materials:** [Open the course document and find LESSON 9](materials/Harness_Engineering_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Engineer_a_Long-Conversation_Context_Strategy_for_a_Retail_Support_Copilot%2520Videos.zip).
- **Do:** Complete the four numbered steps in order. Inspect the assembled context and run each step's scoped check.
- **Code:** [Retail Support Copilot exercises](repositories/cd15315/Engineer%20a%20Long-Conversation%20Context%20Strategy%20for%20a%20Retail%20Support%20Copilot).
- **Finish when:** Context stays within budget and important case facts survive compression.

### Lesson 9 — Introduction to Claude Code

- **Focus:** Use Claude Code to inspect a project, write code, work with delegated tasks, and apply project context.
- **Materials:** [Open the course document and find LESSON 10](materials/Harness_Engineering_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Introduction_to_Claude_Code%2520Videos.zip).
- **Do:** Try the introductory workflow in a course workspace and review every proposed change.
- **Code:** [Claude Code configuration lesson](repositories/cd14715/lesson-04-claude-code-config).
- **Finish when:** You can start Claude Code in the intended project and explain how it receives project context.

### Lesson 10 — Configure Claude Code

- **Focus:** Configure Claude Code with modular agents and reusable skills for delegation and domain workflows.
- **Materials:** [Open the course document and find LESSON 11](materials/Harness_Engineering_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Configure_Claude_Code%2520Videos.zip).
- **Do:** Inspect the configuration examples. Decide what belongs in project instructions, agent configuration, or a reusable skill.
- **Code:** [Claude Code configuration lesson](repositories/cd14715/lesson-04-claude-code-config).
- **Finish when:** Your notes distinguish persistent project guidance from task-specific behavior.

### Lesson 11 — Introduction to Claude Skills

- **Focus:** Understand skills as reusable instructions that agents discover and apply when relevant.
- **Materials:** [Open the course document and find LESSON 12](materials/Harness_Engineering_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Introduction_to_Claude_Skills%2520Videos.zip).
- **Do:** Inspect the skill example, its structure, activation conditions, and instructions.
- **Code:** [Claude Skills lesson](repositories/cd14715/lesson-08-claude-skills).
- **Finish when:** You can explain what expertise belongs in a skill and when it should activate.

### Lesson 12 — Create Claude Skills

- **Focus:** Create and combine reusable skills, including workflows with structured, type-safe outputs.
- **Materials:** [Open the course document and find LESSON 13](materials/Harness_Engineering_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Create_Claude_Skills%2520Videos.zip).
- **Do:** Complete the skill exercise, then try it on more than one task it is meant to handle.
- **Code:** [Claude Skills lesson](repositories/cd14715/lesson-08-claude-skills).
- **Finish when:** The skill is discoverable, scoped to its purpose, and behaves consistently on repeat use.

### Lesson 13 — Configure Claude Code for a Multi-Surface Monorepo Team

- **Focus:** Build modular instructions, path-scoped rules, a read-only review command, a forked deploy-check skill, and guidance on choosing a workflow.
- **Materials:** [Open the course document and find LESSON 14](materials/Harness_Engineering_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Configure_Claude_Code_for_a_Multi-Surface_Monorepo_Team%2520Videos.zip).
- **Do:** Complete the four cumulative exercises and run the project's validator.
- **Code:** [Monorepo Team exercises](repositories/cd15315/Configure%20Claude%20Code%20for%20a%20Multi-Surface%20Monorepo%20Team).
- **Finish when:** The validator accepts the configuration and you can explain which rules apply to each file surface.

### Lesson 14 — Build a Multi-Shift Quality Monitoring System with Claude Orchestration

- **Focus:** Build scheduled monitoring with tiered state, a push-work-down pipeline, crash recovery, and forked scratchpads.
- **Materials:** [Open the course document and find LESSON 15](materials/Harness_Engineering_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Build_a_Multi-Shift_Quality_Monitoring_System_with_Claude_Orchestration%2520Videos.zip).
- **Do:** Complete the four numbered exercises and test the documented interruption/recovery scenario.
- **Code:** [Multi-Shift Monitoring exercises](repositories/cd15315/Build%20a%20Multi-Shift%20Quality%20Monitoring%20System%20with%20Claude%20Orchestration).
- **Finish when:** Checks pass, state writes meet the exercise requirements, and interrupted work recovers as designed.

### Lesson 15 — Project: Harness Engineering with Claude and Claude Code

- **Focus:** Run, verify, and defend the design of four working systems using evidence from your own runs.
- **Materials:** [Open the course document and find LESSON 16](materials/Harness_Engineering_Complete_Materials.md).
- **Do:** Follow the project README, run each system, save verification output, and write the requested reflection brief.
- **Code:** [Harness Engineering project](repositories/cd15315/Project-Harness%20Engineering%20with%20Claude%20and%20Claude%20Code).
- **Finish when:** Your brief explains each system's design using your own run evidence.
