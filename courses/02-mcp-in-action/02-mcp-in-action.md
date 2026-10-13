# Course 2 — MCP in Action

**Syllabus order:** 2 of 4 · **Estimated course time:** 11 hours · **Lessons:** 12

**Course materials:** [Complete lesson materials](materials/MCP_In_Action_Complete_Materials.md)  
**Video archives:** Direct downloads are linked under lessons when available.
**Local code:** [cd15828 exercise repo](repositories/cd15828/) | [cd14712 exercises and project starter](repositories/cd14712/) | [shared cd14715 classroom lessons](../01-harness-engineering/repositories/cd14715/)  
**Upstream repositories:** [cd15828 exercise repo](https://github.com/udacity/cd15828-Claude-AI-MCP-in-Action) | [cd14712 exercises and project starter](https://github.com/udacity/cd14712-exercises) | [shared cd14715 classroom lessons](https://github.com/udacity/cd14715-claude-code-classroom)

Build MCP servers and clients, connect MCP tools to Claude agents, then add governance and an end-to-end project. Follow the lessons below in order. Each lesson links to its materials and to the matching local exercise folder. Read the exercise README, start in its starter folder, and use the documented verification command before consulting the solution folder.

For local runs, follow each project's README for its language version, dependencies, and environment setup. API-backed exercises need your own Anthropic API access and a local environment variable; Vocareum credentials require course workspace access. Some exercises use fixtures or mocks and can run without a live API key. Never commit credentials.

The cd14715 classroom lessons are shared with Course 1, so they live once in that course's repositories folder.

## Lessons

> **Numbering:** Plan lessons start at 0; linked course materials retain the syllabus labels such as `LESSON 1`.

### Lesson 0 — Introduction to MCP in Action

- **Focus:** Review the course outcomes, prerequisites, repositories, workspace, and API access.
- **Materials:** [Open the course document and find LESSON 1](materials/MCP_In_Action_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Introduction_to_MCP_in_Action%2520Videos.zip).
- **Do:** Locate both code repositories and note which course modules each one supports. Confirm where your course workspace provides credentials.
- **Code:** [cd15828 exercises](repositories/cd15828) · [cd14712 demos](repositories/cd14712).
- **Finish when:** You know where to find the lesson videos, exercise starters, and project workspace.

### Lesson 1 — MCP Fundamentals

- **Focus:** Understand the integration problem MCP solves, its core concepts, and common uses.
- **Materials:** [Open the course document and find LESSON 2](materials/MCP_In_Action_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/MCP_Fundamentals%2520Videos.zip).
- **Do:** Follow the job-search assistant walkthrough. Trace a request from user through the host and server to the returned information.
- **Code:** [Workflow Analysis exercises](repositories/cd14712/Exercise-Workflow_Analysis).
- **Finish when:** You can explain why MCP is useful and identify the pieces involved in the walkthrough.

### Lesson 2 — MCP Architecture & Roles

- **Focus:** Learn host, client, and server roles, JSON-RPC communication, transports, and the lifecycle of an MCP interaction.
- **Materials:** [Open the course document and find LESSON 3](materials/MCP_In_Action_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/MCP_Architecture___Roles%2520Videos.zip).
- **Do:** Work through the architecture exercise. Draw a complete request/response path and label roles, messages, and transport.
- **Code:** [MCP Architecture exercises](repositories/cd14712/Exercise-MCP-Architecture).
- **Finish when:** Your diagram distinguishes host/client/server and shows how a request reaches a server and returns.

### Lesson 3 — MCP Server Features

- **Focus:** Distinguish server tools, resources, and prompts and how each enables a model or agent workflow.
- **Materials:** [Open the course document and find LESSON 4](materials/MCP_In_Action_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/MCP_Server_Features%2520Videos.zip).
- **Do:** Review the server examples and classify each capability as an action, retrievable context, or reusable prompt template.
- **Code:** [Calculator Server exercises](repositories/cd14712/Exercises-Calculator-Server).
- **Finish when:** You can choose the right server feature for a concrete need and explain the choice.

### Lesson 4 — MCP Client Features

- **Focus:** Learn roots, sampling, and elicitation and how clients use them to scope access or coordinate interactions.
- **Materials:** [Open the course document and find LESSON 5](materials/MCP_In_Action_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/MCP_Client_Features%2520Videos.zip).
- **Do:** Inspect the examples and note who initiates each feature, what is exposed or requested, and what boundary it provides.
- **Code:** [cd14712 demos and exercises](repositories/cd14712).
- **Finish when:** You can explain the difference between roots, sampling, and elicitation and identify a practical use for each.

### Lesson 5 — Building MCP Servers

- **Focus:** Build a FastMCP calculator server that provides tools, mathematical constants as resources, and calculation prompts.
- **Materials:** [Open the course document and find LESSON 6](materials/MCP_In_Action_Complete_Materials.md).
- **Do:** Follow the calculator-server exercise README. Try normal inputs and at least one invalid input; run the documented checks.
- **Code:** [Calculator Server exercises](repositories/cd14712/Exercises-Calculator-Server).
- **Finish when:** The server exposes the intended capabilities and its documented checks pass.

### Lesson 6 — Integrating MCP Servers

- **Focus:** Connect Claude Agent SDK agents to MCP servers for tasks such as code analysis and structured retrieval.
- **Materials:** [Open the course document and find LESSON 7](materials/MCP_In_Action_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Integrate_MCP_Servers%2520Videos.zip).
- **Do:** Run the MCP-agent exercise and trace server configuration, connection, discovered tools, and one completed tool call.
- **Code:** [MCP Agent exercises](repositories/cd14712/Exercise-mcp-agent).
- **Finish when:** The agent reaches the server and you can explain how its tools became available to the agent.

### Lesson 7 — Build an Inventory Agent with MCP Tools

- **Focus:** Build a production-minded inventory agent with structured tool results, differentiated descriptions, tool-choice policy, and a built-in-vs-custom selection framework.
- **Materials:** [Open the course document and find LESSON 8](materials/MCP_In_Action_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Build_an_Inventory_Agent_with_MCP_Tools%2520Videos.zip).
- **Do:** Complete the four cumulative steps in order: tool result envelopes, tool descriptions, distribution and choice, then tool selection.
- **Code:** [Inventory Agent project](repositories/cd15828/Build%20an%20Inventory%20Agent%20with%20MCP%20Tools).
- **Finish when:** The scoped checks pass and the agent can distinguish retry, stop, and escalation outcomes.

### Lesson 8 — Introduction to Custom Tools in Claude Agent SDK

- **Focus:** Learn how custom tools give agents access to private data, APIs, and domain-specific actions.
- **Materials:** [Open the course document and find LESSON 9](materials/MCP_In_Action_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Introduction_to_Custom_Tools_in_Claude_Agent_SDK%2520Videos.zip).
- **Do:** Review the custom-tool example and identify its input shape, implementation boundary, and returned result.
- **Code:** [Custom tools classroom lesson](../01-harness-engineering/repositories/cd14715/lesson-06-custom-tools).
- **Finish when:** You can describe how the tool is registered and what its input and output contract should guarantee.

### Lesson 9 — Implementing Custom Tools in Claude Agent SDK

- **Focus:** Create, integrate, and test custom tools for real-world tasks.
- **Materials:** [Open the course document and find LESSON 10](materials/MCP_In_Action_Complete_Materials.md).
- **Video:** [Download lesson videos (.zip)](videos/Implement_Custom_Tools_in_Claude_Agent_SDK%2520Videos.zip).
- **Do:** Implement the lesson exercise. Test a normal request, malformed input, and a tool failure; inspect what the agent receives.
- **Code:** [Custom tools classroom lesson](../01-harness-engineering/repositories/cd14715/lesson-06-custom-tools).
- **Finish when:** The tool is connected to the agent, validates inputs, and passes the exercise's documented checks.

### Lesson 10 — Implement MCP Governance with Scoped Config and an Audited Agent Loop

- **Focus:** Govern MCP configuration and tools, prevent secret leaks in CI, and audit every tool call.
- **Materials:** [Open the course document and find LESSON 11](materials/MCP_In_Action_Complete_Materials.md).
- **Do:** Complete the project steps in order: scoped configuration/CI gate, governed tools, then the audited loop.
- **Code:** [MCP Governance project](repositories/cd15828/Implement%20MCP%20Governance%20with%20Scoped%20Config%20and%20an%20Audited%20Agent%20Loop).
- **Finish when:** Checks pass, the secret gate catches unsafe literals, and each tool run leaves an audit entry.

### Lesson 11 — Project: PriceScout: Agentic Analyst

- **Focus:** Build PriceScout, an agent that uses custom scraper and database servers to investigate competitor pricing.
- **Materials:** [Open the course document and find LESSON 12](materials/MCP_In_Action_Complete_Materials.md).
- **Do:** Use the project starter and workspace instructions. Run one complete pricing request and inspect its source evidence and result.
- **Code:** [PriceScout Project Starter](repositories/cd14712/Project-Starter) · [MCP course repo](repositories/cd15828).
- **Finish when:** The agent uses the required servers and produces an analysis whose pricing evidence can be traced.

## Course wrap-up

Keep the passing verification output for the Inventory Agent and Governance projects, plus an end-to-end PriceScout run. Those artifacts make the project's design and reliability easier to explain.
