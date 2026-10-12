# Bounded Autonomy and Guardrails with Claude and Claude Code — Complete Course Materials

---

## LESSON 1: Introduction to Bounded Autonomy and Guardrails with Claude and Claude Code

### Welcome

AI agents are most useful when you let them act on their own — and most dangerous for the same reason. This course is about **bounded autonomy**: giving agents room to make decisions while keeping them inside firm boundaries you control.

You'll start by designing multi-agent systems where an orchestrator coordinates a team of specialized agents. You'll build a hub-and-spoke system in Python, where one coordinator delegates scoped work to focused subagents and passes validated data between them. Then you'll add guardrails that hold no matter what the model decides to do: deterministic hooks that enforce compliance in code, not in the prompt. Finally, you'll bring it together in a capstone — an enterprise code-review orchestrator that routes work across multiple agents and keeps each one accountable.

### What You'll Learn

By the end of this course, you'll be able to:

- Design multi-agent systems that use orchestrators and scoped subagents to break a big task into coordinated pieces.
- Build a hub-and-spoke system that spawns subagents in parallel, passes structured (validated) data between them, and refines its own output within safe limits.
- Enforce agent compliance with deterministic hooks — code-level guardrails that block prohibited actions even when a prompt alone would not.
- Combine these skills to build an accountable, production-minded multi-agent application.

### How the Course Is Structured

The course moves from concepts to hands-on builds:

- **Introduction** (this lesson) — prerequisites, resources, and how to work in the Vocareum workspace.
- **Introduction to Multi-Agent Orchestration** — the core patterns (sequential, parallel, and advanced).
- **Orchestrate Multi-Agent Systems** — build an orchestrator that coordinates specialized subagents.
- **Build a Hub-and-Spoke Multi-Agent System** — a four-part Python project.
- **Enforce Agent Compliance with Deterministic Hooks** — a three-part Python project.
- **Final Project** — an enterprise multi-agent code-review orchestrator.

This course uses two languages on purpose: Lessons 2 and 3 and the final project are in TypeScript (Claude Agent SDK), and Lessons 4 and 5 are in Python (Anthropic Python SDK). The next pages explain the prerequisites, the repositories, and why working in both is valuable experience.

---

### Prerequisites

Before starting this course, you should be comfortable with the following. You don't need to be an expert in any of them — a working familiarity is enough.

#### Programming

This course uses two languages, so a working familiarity with both will help:

- **Python.** You can read and write basic Python, including functions, classes, and async/await. Lessons 4 and 5 (the hub-and-spoke system and the deterministic-hooks project) are written in Python with the Anthropic Python SDK.
- **TypeScript / JavaScript.** You can read and write basic TypeScript, including async/await, modules, and typed function signatures. Lessons 2 and 3 and the final project use TypeScript with the Claude Agent SDK.

You don't need to be fluent in both — every exercise ships starter code, and the concepts walk through the patterns. See **Course Resources, Workspaces, and Repositories** for why the course mixes the two languages and why that's useful experience.

#### Tooling

- **Python 3 and virtual environments.** You can create a venv and install packages with pip.
- **Node.js and npm.** You can install dependencies and run scripts.
- **Command line.** You're comfortable running commands in a terminal (macOS, Linux, or WSL on Windows).
- **Git.** You can clone a repo, create branches, and commit changes.
- **A code editor** such as VS Code.

#### AI concepts

- General experience using an LLM (Claude, ChatGPT, or similar) as a user. You don't need prior experience building with LLMs — that's what this course teaches.
- Basic understanding of APIs (requests, responses, API keys).

---

### Course Resources, Workspaces, and Repositories

#### Repositories

This course has two code repositories, one per language:

- **Python — Bounded Autonomy & Guardrails** (Lessons 4 and 5): https://github.com/udacity/cd15827-Claude-AI-Engineer-Bounded-Autonomy-Guardrails (opens in a new tab)
- **TypeScript — Claude Code Classroom** (Lessons 2 and 3, and the final project): https://github.com/udacity/cd14715-claude-code-classroom (opens in a new tab)

#### Why Two Languages?

Real AI-engineering teams don't standardize on a single language, and Anthropic ships first-class SDKs for several. This course reflects that on purpose:

- Lessons 2 and 3 and the final project use **TypeScript with the Claude Agent SDK** — a higher-level, batteries-included way to define subagents and tools.
- Lessons 4 and 5 use **Python with the Anthropic Python SDK**, where you build the orchestration, the structured handoffs, and the guardrail "hooks" yourself.

Seeing the same ideas — orchestration, scoped subagents, structured outputs, and bounded autonomy — expressed two ways is deliberate. It shows you which patterns are fundamental (they appear in both) versus which are SDK conveniences, and it makes you comfortable moving between the two toolchains you'll actually meet on the job.

#### Workspaces and Claude Code

The exercises are designed to run in the Vocareum workspace (see **Access Claude Code-Enabled Vocareum Workspaces**). The starter code for every lesson is already loaded there, so you can begin each exercise without cloning anything.

Claude Code is available only inside the Vocareum workspace. If you'd like to work through the Python project (Lessons 4–5) with Claude Code, clone the Python repo into your workspace:

```bash
git clone https://github.com/udacity/cd15827-Claude-AI-Engineer-Bounded-Autonomy-Guardrails
```

Then open the cloned folder in the workspace and run the `claude` command from a terminal.

---

### Access Claude Code-Enabled Vocareum Workspaces

#### What are Vocareum Workspaces?

Vocareum Workspaces provide access to paid cloud environments designed for your coursework. It provides you with a fully functional Visual Studio Code (VS Code) interface right in your browser, allowing you to edit, explore, and run your code seamlessly without needing local setup.

#### Finding Your Vocareum Workspace

You will find the access point for your workspace on the navigation pane of your lesson.

1. Click on the "Cloud Resources" tab located next to the "Lesson" tab at the top of the page.
2. Under the VM Resources section, click the "Start Cloud Resource" button.
3. Once the environment has spun up, click the "Open Cloud Console" button to launch your VS Code workspace in a new tab.

*Screenshot of the VM resources panel inside the Cloud Resources tab in Udacity Classroom UI.*

#### Your Budget

As you use the workspaces, you will have a budget allocated to you. You can check the budget inside the workspace.

The budgets are set to align with the demos, exercises, and projects in the program. To avoid prematurely running out of your budgeted credits, do not use models or endpoints beyond those indicated in the program content.

#### Using Claude Code in the Workspace

Your workspace comes pre-configured so you can start working with Claude immediately.

- **Environment Variables**: The necessary API configurations, specifically the ANTHROPIC_API_KEY and the ANTHROPIC_BASE_URL, have already been loaded into your environment. You do not need to manually set these up.
- **Course Files**: All required course code, exercises, and starter files are already uploaded and available in the workspace file explorer on the left side of the screen.
- **Accessing the Terminal**: To run commands, simply open a new terminal within the VS Code interface by clicking Terminal > New Terminal from the top menu.
- **Using Claude**: You can access and interact with the Claude CLI directly by typing the claude command into the terminal.

Please modulate your use of Claude Code according to the budget as the application tends to use tokens liberally.

---

### Accessing and Using the Claude API Vocareum Key

#### Using the Udacity-Provided Claude API Key from Vocareum

Vocareum provides a proxy to the Anthropic API at https://claude.vocareum.com. Your API key looks like voc-.... The only Vocareum-specific change is the base_url — everything else is standard Anthropic SDK.

##### Install

```bash
pip install anthropic
```

##### Option 1: Environment variable (recommended)

Set the key in your shell:

```bash
export ANTHROPIC_API_KEY="voc-your-key-here"
```

Then in Python:

```python
import anthropic

client = anthropic.Anthropic(
    base_url="https://claude.vocareum.com",
    # api_key is read from ANTHROPIC_API_KEY env var automatically
)

response = client.messages.create(
    model="claude-opus-4-7",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "What is the capital of France?"}
    ],
)

for block in response.content:
    if block.type == "text":
        print(block.text)
```

##### Option 2: Inline in Python code

You can pass the key directly to the client constructor:

```python
import anthropic

client = anthropic.Anthropic(
    base_url="https://claude.vocareum.com",
    api_key="voc-your-key-here",
)

response = client.messages.create(
    model="claude-opus-4-7",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)

print(response.content[0].text)
```

**Warnings:**

- Don't commit keys to git. If this code goes into a repo, the key will be in your history forever (and scrapers find them fast on public repos).
- If you accidentally share or commit a key, rotate it in Vocareum immediately.
- For one-off scripts on your own machine that you're not sharing, inline is fine.

##### Option 3: Load from a .env file

Safer pattern for notebooks and scripts you might share:

```python
from dotenv import load_dotenv
import os
import anthropic

load_dotenv()  # reads .env from the current directory

client = anthropic.Anthropic(
    base_url="https://claude.vocareum.com",
    api_key=os.environ["ANTHROPIC_API_KEY"],
)
```

Put your key in a .env file:

```
ANTHROPIC_API_KEY=voc-your-key-here
```

And add .env to .gitignore so it never gets committed.

##### With prompt caching

Prompt caching saves ~90% on tokens when you reuse a large prefix (e.g., a long document or system prompt) across multiple requests. The easiest way is the top-level cache_control, which auto-caches the last cacheable block:

```python
import anthropic

client = anthropic.Anthropic(base_url="https://claude.vocareum.com")

LARGE_CONTEXT = """<paste a long document, codebase, or instructions here —
must be at least ~1024 tokens to actually cache>"""

def ask(question: str):
    response = client.messages.create(
        model="claude-opus-4-7",
        max_tokens=1024,
        cache_control={"type": "ephemeral"},  # auto-caches the last cacheable block
        system=LARGE_CONTEXT,
        messages=[{"role": "user", "content": question}],
    )

    # Verify caching worked
    print(f"cache_creation_input_tokens: {response.usage.cache_creation_input_tokens}")
    print(f"cache_read_input_tokens:     {response.usage.cache_read_input_tokens}")
    print(f"input_tokens (uncached):     {response.usage.input_tokens}")

    for block in response.content:
        if block.type == "text":
            print(block.text)

ask("Summarize the key points.")    # 1st call: writes cache
ask("What's the main argument?")    # 2nd call: reads cache (much cheaper)
```

##### What to expect in usage

- 1st call → cache_creation_input_tokens > 0, cache_read_input_tokens = 0 (paid ~1.25× to write)
- 2nd call → cache_creation_input_tokens = 0, cache_read_input_tokens > 0 (paid ~0.1× to read)

If cache_read_input_tokens stays 0 on the 2nd call, your prefix is changing somewhere (e.g., a timestamp in the system prompt). Cache has a 5-minute TTL by default — add "ttl": "1h" for a 1-hour cache.

##### Available models on Vocareum

- claude-3-7-sonnet-20250219
- claude-opus-4-20250514
- claude-sonnet-4-20250514
- claude-opus-4-1-20250805
- claude-haiku-4-5-20251001
- claude-sonnet-4-5-20250929
- claude-opus-4-5-20251101
- claude-opus-4-6
- claude-sonnet-4-6
- claude-opus-4-7
- claude-opus-4-8

**Recommended defaults:**

- General use / best capability: claude-opus-4-7
- Best speed/cost balance: claude-sonnet-4-6
- Cheapest/fastest: claude-haiku-4-5-20251001

---

## LESSON 2: Introduction to Multi-Agent Orchestration

You have seen what a single, powerful AI agent can accomplish. But what happens when a task is too big or complex for one agent to handle on its own? The solution isn't a bigger, more complicated prompt. The solution is a team.

Welcome to Multi-Agent Orchestration. In this module, you will learn how to build systems where multiple AI agents collaborate to solve problems that would be difficult or impossible for a single agent.

### Why use a team of agents?

Think about how a human team tackles a large project. You don't have one person do everything. Instead, you have specialists—a researcher, a writer, an editor, a data analyst—each contributing their unique skills. A project manager coordinates their efforts to ensure everyone is working towards the same goal.

You can apply this same "divide and conquer" strategy to AI. Instead of building one generalist agent, you can create a team of specialist agents and a manager, or **orchestrator** (the agent responsible for coordinating the team), to lead them. This specialized division of labor allows for more robust, efficient, and scalable solutions to complex problems.

### What you will learn

This module will introduce you to the fundamentals of designing these collaborative AI systems. You will explore:

- How to break a large task down into smaller, manageable sub-tasks.
- The role of an orchestrator in delegating tasks and managing the workflow.
- Different strategies for coordinating agents, such as having them work in sequence or all at the same time.

By the end of this module, you will move beyond simply prompting individual agents. You will be able to architect intelligent, automated systems where a team of AI agents works together to efficiently solve complex, real-world problems.

### Key Terms

- Multi-Agent Architecture
- Orchestrator
- Subagent
- Orchestration Pattern
- Sequential Pattern
- Parallel Pattern

---

### Multi-Agent Architecture

A single AI agent can be very effective, but complex, real-world problems often require the collaboration of multiple specialists. Trying to manage a complex task, such as creating a detailed research report, with a single, generalist agent can lead to inconsistent results. The agent's prompt can become overly complicated, making it difficult to manage and debug.

A more effective approach is to use a multi-agent architecture. This is a "divide and conquer" strategy where a large problem is broken down into smaller, manageable sub-tasks. Each sub-task is then assigned to a specialized agent designed to excel at that specific function.

#### Video Transcript

One agent is powerful, but real-world problems — like creating a detailed research report — require specialists working together. The question isn't whether to use multiple agents, but how you coordinate them effectively.

You have probably noticed that a single generalist agent can struggle with complex tasks. Trying to fit everything into one giant prompt can lead to confusion, and the quality of your work might be inconsistent. It's a lot to juggle. How do you handle this?

This is where multi-agent architecture comes in. It's a divide-and-conquer strategy. You break a large problem into smaller sub-tasks and assign each one to a specialist agent that excels at it.

Your system has two main roles: the orchestrator and the subagents. The orchestrator is the manager. It understands the main goal but doesn't do specialized work itself. The subagents are your specialist workers. A great way to think about this is a project manager and their team. Your orchestrator is the manager who delegates tasks. Your subagents are the team members, each bringing their expert skills to the project.

How does your manager delegate? The orchestrator uses a special capability called a Task tool. You can think of this as a universal hook it uses to call upon any of its registered subagents to get a job done.

What's inside one of these specialists? Each subagent you build is a self-contained unit. It has its own specific prompt defining its role, its own set of tools, and can even use a different AI model for its job. Most importantly, each subagent has a description — a clear statement of what it's good at. This is what the orchestrator reads to decide which specialist to call.

Having a team is one thing, but you need a strategy for how they work together. The way your orchestrator coordinates its subagents is an orchestration pattern. Let's look at two foundational ones: sequential and parallel.

First up is the sequential pattern. You can picture this as an assembly line. Agents execute one after another in a strict order. The output of the first agent becomes the input for the second, and so on down the line. Your own research workflow is a perfect example. First, your researcher agent gathers information. Then the analyzer agent processes it. Finally, your summarizer creates a report from the findings. This is a very common setup.

What's the trade-off here? On one hand, your workflow is predictable and much simpler to debug. On the other hand, it can be slow. The total time is the sum of all steps, so it's only as fast as its slowest agent.

But what if your tasks are independent? This is where the parallel pattern shines. Your orchestrator can launch multiple agents to work at the same time. This can dramatically reduce the total time to completion for you. Consider you need to research three separate topics. Instead of researching them one by one, your orchestrator can launch three researcher subagents in parallel. Each agent works on its own topic independently and at the same time.

The main benefit you get is speed. It's incredibly fast for large-scale tasks. The challenge for you, however, is that you need more complex logic to manage all the different threads and combine the final results.

How do you choose? Here's a decision framework. Use sequential when each step depends on the previous one's output, like research, then analyze, then report. Use parallel when tasks are independent, like researching three separate topics at once. Use hybrid when you need both — gather data in parallel, then process it sequentially. The key question is always: does this step need the previous step's output to start? If yes, sequential. If no, parallel.

In the real world, you will find that most systems don't just pick one. They use a hybrid pattern, mixing both. You might start with parallel agents for data gathering, then merge the results into a sequential pipeline for analysis.

Here's a smart way for you to optimize your system. You don't need to use your most powerful and expensive model for every subagent. You can right-size the model to the task, using a faster, cheaper model like Haiku for simple summarization.

A great analogy is conducting an orchestra. The conductor is your orchestrator. They don't play the instruments. They coordinate the specialists. Sometimes the strings play, sometimes the brass. Other times, everyone plays at once.

When you build these systems, it shifts your thinking. You move from just writing prompts to designing architectures. You start thinking about roles, responsibilities, and how work flows between different components of your system.

This architecture is useful for more than just research. It can power automated customer support or complex software development pipelines. By composing specialized agents, you can build adaptable AI systems that handle real-world uncertainty.

These foundational patterns are your toolkit. With them, you can build robust AI systems that tackle complex business processes, moving beyond simple chatbots to create something much more capable and powerful for your users.

#### Core Components of a Multi-Agent System

A multi-agent system is composed of two primary roles: the Orchestrator and the Subagents.

- **Orchestrator**: This agent acts as the manager or coordinator. It understands the overall goal of the task but does not perform the specialized work itself. Its main responsibility is to break down the problem, delegate tasks to the appropriate subagents, and manage the flow of work.
- **Subagents**: These are the specialist workers. Each subagent is designed to perform a specific function exceptionally well. For example, one subagent might specialize in web research, another in data analysis, and a third in summarizing text.

A helpful analogy is a project manager leading a team. The project manager (the Orchestrator) delegates tasks to team members (the Subagents), each of whom has a specific skill set. The Orchestrator uses a special tool to call upon any of its registered subagents to complete a task.

Each subagent is a self-contained unit with its own configuration:

- A specific **prompt** that defines its role and instructions.
- A unique set of **tools** it can use (e.g., a web search API).
- A designated **AI model**, allowing for model "right-sizing" (using a simpler, faster model for a simple task).
- A clear **description** of its capabilities. This description is crucial, as it is what the Orchestrator reads to determine which subagent is the best fit for a given task.

#### Orchestration Patterns

An orchestration pattern defines how the Orchestrator coordinates the work of its subagents. Two foundational patterns are sequential and parallel execution.

##### Sequential pattern

The sequential pattern functions like an assembly line. Agents execute their tasks one after another in a predetermined order. The output of one agent becomes the input for the next agent in the sequence.

A common research workflow is a perfect example:

1. A **Researcher Agent** gathers raw information on a topic.
2. An **Analyzer Agent** takes this information and processes it, looking for key insights.
3. A **Summarizer Agent** takes the analyzed findings and creates a concise report.

This pattern is predictable and easier to debug because the flow of work is linear. However, it can be slow, as the total time to completion is the sum of the time taken for each individual step.

##### Parallel pattern

The parallel pattern is used when tasks are independent of one another. The Orchestrator can initiate multiple subagents to work simultaneously, which can significantly reduce the overall completion time.

For instance, if research is needed on three separate, unrelated topics, the Orchestrator can deploy three researcher subagents in parallel. Each agent works on one topic at the same time.

The primary advantage of this pattern is speed, especially for large-scale tasks. The main challenge is the added complexity of managing multiple concurrent processes and then combining their individual results into a cohesive final output.

#### Choosing the Right Pattern

The decision between sequential and parallel patterns depends on task dependency.

- Use a **sequential pattern** when the output of one step is required for the next step to begin.
- Use a **parallel pattern** when tasks can be completed independently without relying on each other.

In practice, many complex systems use a **hybrid pattern**, combining both approaches. For example, a system might start with several parallel agents gathering data from different sources, then feed all of that data into a sequential pipeline for analysis and reporting.

Building multi-agent systems represents a shift from simply writing prompts to designing complex architectures. This involves thinking about roles, responsibilities, and the flow of information between different AI components. This approach can be used to build robust, adaptable systems that automate complex business processes, from customer support to software development.

#### Key Terms

- **Multi-Agent Architecture**: A system design that uses multiple, specialized AI agents collaborating to solve a complex problem.
- **Orchestrator**: The central agent that manages and coordinates the workflow, delegating tasks to subagents.
- **Subagent**: A specialized agent designed to perform a specific task within the larger system.
- **Orchestration Pattern**: The method or strategy used by the Orchestrator to coordinate the work of subagents.
- **Sequential Pattern**: An orchestration pattern where agents execute tasks one after another in a specific order.
- **Parallel Pattern**: An orchestration pattern where multiple agents execute tasks simultaneously.

---

### Advanced Orchestration Patterns

Simple orchestration patterns, like sequential or parallel workflows, are effective for straightforward tasks. However, production-grade systems often face more complex challenges. Problems like ensuring quality, exploring multiple solutions, or managing shared information require more sophisticated coordination. Advanced patterns provide the structures needed to build robust, intelligent, and reliable multi-agent systems.

#### Video Transcript

Simple agent patterns are like having a single tool, which is great for one job. But what happens when your project needs an entire automated factory? Your production-grade systems require more sophisticated coordination, and that's what we're going to look at.

Let me ask you a few things. What if one of your agents makes a mistake? How do you catch that? Or what if there isn't one right answer and you want to explore multiple creative options? How do your agents share information?

You already know about sequential patterns, where one agent's output feeds the next. That's your basic assembly line. You also have parallel patterns, where multiple agents work at once. This is perfect for speeding up work you can divide.

Our first advanced pattern introduces a really important idea: checks and balances. Here, one agent does the work, and a second specialized agent reviews it. This is how you build quality, control, and safety directly into your system's workflow.

The process begins with what we call a producer agent. It completes its task and creates an output. But this output isn't final. Instead, you pass it over to a reviewer agent, whose only job is to evaluate that work. The reviewer doesn't just give a thumbs up or thumbs down. It provides specific, actionable feedback that you send back to the original producer. This creates a powerful loop, allowing the producer to revise and strengthen its work based on that feedback.

Picture this. You have a writer agent generating Python code. You can create a reviewer agent that acts as an automated code checker. It can look for bugs, security issues, or even check if the code follows your team's specific style guide.

Now, what if you want more creativity in your output? You can make your agents compete. With this pattern, your orchestrator gives the exact same task to multiple agents. Each one then works on its own to generate a unique solution.

After all the agents are done, you collect their individual outputs. You then give them to a new, specialized evaluator agent. Its job is to score or rank the different solutions and pick the best one based on criteria you have defined.

Let's say you need a headline for a new product. One agent might give you something very direct. A second might be more creative. A third might focus on a call to action. Your evaluator can then pick the one that best fits the campaign.

This competing pattern is fantastic for finding high-quality or novel solutions, but it does have a trade-off. You're running the same task multiple times, which increases both the financial cost and the time it takes to get your final result.

Here's a key challenge you'll face. Agents are inherently stateless. They don't automatically share a memory. Your researcher agent has no idea what the analyzer just did unless you explicitly tell it. Without managing this state, collaboration falls apart.

This is another job for your orchestrator. It doesn't just delegate tasks. It manages the flow of information. It acts as the central state broker, collecting results from one agent and passing the relevant pieces on to the next one.

A good way to think about state is like a shared whiteboard in a meeting. Your orchestrator is the facilitator. It decides what information from the last agent gets written on the board for the next agent to see and work with. After an agent finishes its task, your orchestrator updates that whiteboard. It might add new results or summarize key points before the next agent takes its turn. This makes sure every agent gets the context it needs to perform its job well.

Managing this state is a careful balancing act. If you pass too little context, your agent will make mistakes from incomplete information. But if you pass too much, you increase costs, slow things down, and might just confuse the agent with noise. You have to find the right balance of what information to pass along. Designing this information flow is a core skill you'll develop when building multi-agent systems. It directly affects your cost, performance, and the correctness of the results.

In the real world, you will rarely choose one pattern. You will combine them. You could start with a parallel process to gather data, then switch to a sequential one for analysis, and finish everything off with a final reviewer for quality. This hybrid approach is perfect for a research task. You can have multiple researcher agents gathering information on subtopics at the same time. Then an analyzer agent can synthesize all those parallel findings into one coherent analysis for a final report.

The fundamental mechanism that powers all of these patterns is your orchestrator's ability to delegate by invoking subagents with a Task tool. The orchestrator can direct the flow of work to one agent, to many agents, or even in a loop. Mastering these patterns is about learning how to direct that flow effectively. You are the one who decides if the work should happen in a line, in parallel, or in a loop. Your orchestrator is just executing your plan.

Understanding these patterns is what elevates your role. You move from simply using an agent to architecting sophisticated and intelligent systems. This is how you build AI that can tackle complex, multi-step problems you'll find in the real world.

#### Quality Control with a Producer-Reviewer Pattern

A common challenge is ensuring the quality and accuracy of an agent's output. The Producer-Reviewer pattern introduces a system of checks and balances directly into the workflow.

This pattern involves two distinct roles:

- The **Producer agent** is an agent responsible for creating the initial output or completing the primary task in a workflow.
- The **Reviewer agent** is a specialized agent that evaluates the output of a producer agent and provides specific, actionable feedback for revision.

Instead of the producer's output being final, it is sent to the reviewer. The reviewer provides specific, actionable feedback, which is then returned to the producer. This creates a feedback loop, allowing the producer to revise and improve its work.

For example, a producer agent could write Python code, while a reviewer agent acts as an automated code checker. The reviewer could check for bugs, security vulnerabilities, or adherence to team-specific style guides, sending feedback to the producer for revisions until the code meets the required standards.

#### Generating Creative Solutions with Competing Agents

When a single right answer does not exist, or when creative exploration is desired, the competing agents pattern is highly effective. In this model, the orchestrator assigns the exact same task to multiple agents, each working independently to generate a unique solution.

Once all agents have completed the task, their individual outputs are collected and passed to a specialized **Evaluator agent**, a specialized agent that scores or ranks the outputs from multiple competing agents to select the best solution based on predefined criteria.

Consider a task to generate a marketing headline. One agent might produce a direct, descriptive headline, while another offers a more creative and abstract option. The evaluator can then select the headline that best aligns with the campaign's goals. This pattern excels at discovering novel or high-quality solutions, but it comes with a trade-off: running the same task multiple times increases computational cost and latency.

#### The Critical Role of State Management

Agents are inherently stateless, meaning they do not automatically retain memory or context from one task to the next. A researcher agent has no knowledge of what an analyzer agent has just done unless that information is explicitly provided. Without effective management of this shared information, or **state**—the context, data, or shared memory that is maintained and passed between agents during a workflow to ensure continuity and collaboration—collaboration is impossible.

The orchestrator is responsible for managing state. It acts as a central information broker, collecting results from one agent and passing the relevant context to the next. This can be conceptualized as a shared whiteboard where the orchestrator, acting as a facilitator, writes down the essential information from one agent for the next agent to use.

Managing state is a careful balancing act.

- **Too little context**: Agents may make errors due to incomplete information.
- **Too much context**: Costs increase, performance slows, and agents may become confused by irrelevant information.

Designing the flow of information is a core skill in building multi-agent systems, as it directly impacts cost, performance, and accuracy.

#### Combining Patterns for Complex Workflows

In practice, a single pattern is rarely used in isolation. Complex, real-world problems often require combining multiple patterns into a hybrid workflow. An orchestrator can dynamically switch between sequential, parallel, and advanced patterns as needed.

For example, a comprehensive research task could begin with a parallel pattern where multiple researcher agents gather information on different sub-topics simultaneously. Next, the workflow could switch to a sequential pattern, where an analyzer agent synthesizes the findings from all researchers. Finally, a reviewer agent could check the synthesized report for accuracy and coherence before producing the final output.

The fundamental mechanism enabling these patterns is the orchestrator's ability to delegate tasks. By invoking sub-agents, the orchestrator directs the flow of work, deciding whether it should proceed sequentially, in parallel, or within a feedback loop. Mastering these patterns is about architecting an effective flow of work and information to build intelligent systems capable of solving complex, multi-step problems.

---

### Module Summary

Congratulations on completing this module. You have moved beyond writing individual prompts and are now thinking like an architect, designing intelligent systems.

#### Module Highlights

You have worked through some of the most important concepts in building sophisticated AI applications. Taking the time to understand how to design and coordinate a team of AI agents using a multi-agent architecture is a significant step forward.

You can now design workflows that automate complex, multi-step tasks that a single agent could not handle alone. By using an orchestrator to manage specialized subagents, you can break large problems into smaller, more manageable parts. You are also equipped to build more robust systems using advanced design patterns:

- **Producer-reviewer**: Ensures quality and accuracy by having one agent create content and another agent review it.
- **Competing agents**: Generates creative and diverse solutions for open-ended problems by having multiple agents propose different approaches.

#### Apply what you have learned

Think about a recurring, multi-step process in your own work, such as preparing a weekly report or planning a project. Try mapping out that process. Identify the distinct steps and think about what kind of specialized agent you could design for each one. This exercise will help solidify your understanding of how to break down a large problem for a multi-agent solution.

The ability to design system architecture is what separates simple AI applications from robust, production-grade solutions. You have built a strong foundation in a skill that will become increasingly valuable. Keep this momentum going and continue to think about how you can orchestrate agents to solve bigger and more interesting challenges.

#### Key Terms

- **Multi-Agent Architecture**: A system design that uses multiple, specialized AI agents collaborating to solve a complex problem.
- **Orchestrator**: The central agent that manages and coordinates the workflow, delegating tasks to subagents.
- **Subagent**: A specialized agent designed to perform a specific task within the larger system.
- **Orchestration Pattern**: The method or strategy used by the Orchestrator to coordinate the work of subagents.
- **Sequential Pattern**: An orchestration pattern where agents execute tasks one after another in a specific order.
- **Parallel Pattern**: An orchestration pattern where multiple agents execute tasks simultaneously.

---

## LESSON 3: Orchestrating Multi-Agent Systems

### Introduction to Orchestrating Multi-Agent Systems

You are now ready to build systems that solve problems too complex for a single agent to handle alone.

So far, you have worked with individual AI agents. But what happens when a task has multiple distinct steps, each requiring a different skill? Imagine asking one person to be a master researcher, a brilliant data analyst, and a concise writer all at once. It's possible, but not always efficient. The same is true for AI.

This is where multi-agent systems come in.

#### Why coordinate multiple agents?

Think of it like building a specialized team. Instead of relying on one generalist, you can create a team of specialist **subagents**, agents that perform a specific task, and a manager—or **orchestrator**, a primary agent that coordinates the subagents—to guide their work. This approach allows you to break down a complex problem into smaller, more manageable parts.

For example, to automate a sales qualification process, you could build:

- An agent that excels at researching companies online.
- Another agent that specializes in analyzing competitive landscapes.
- A third agent that is an expert at scoring sales leads.

The orchestrator acts as the project manager, delegating tasks to the right subagent at the right time. The result is a more powerful, reliable, and scalable system.

#### What you will learn

In this module, you will learn the fundamentals of orchestrating multi-agent systems. You will learn how to design workflows where specialized agents collaborate to achieve a common goal. You will build a system where a primary agent coordinates a team of subagents to produce a comprehensive research report.

By the end of this module, you will be able to build your own multi-agent applications that can automate sophisticated, multi-step business processes from start to finish.

#### Key Terms

- Orchestrator
- Subagent

---

### Demo: Coordinating Multiple Specialized Agents

In this demonstration, you will build a multi-agent system where a central orchestrator coordinates the work of several specialized subagents. This approach allows you to break down a complex task into smaller, manageable parts, with each agent handling a specific responsibility.

You will create a research assistant system composed of three specialized agents:

- A **researcher** agent to gather information from the web.
- An **analyzer** agent to identify patterns and insights.
- A **summarizer** agent to compile the final report.

An orchestrator agent will manage the workflow, delegating tasks to the appropriate subagent in a specific sequence to produce a comprehensive research report.

#### Video Transcript

Welcome back. This is the lesson where everything we've studied and learned so far comes together. We've learned model selection, extended thinking, architecture design, configuration, Agent SDK, the tools, the structured outputs, all the guardrails, MCP integrations. Today, we're building what we designed back in Lesson 3, if you remember: a multi-agent system, where specialized agents collaborate on complex tasks. We will see how that works in code with the Claude Agent SDK.

The scenario we have today: it's a research assistant that investigates topics thoroughly. Instead of one generalist agent doing everything, we use three specialists that I will tell you about. Now, our specialists are a researcher agent, an analyzer agent, and a summarizer agent.

Let's start with the code from index.ts, as always. Here, I have a sequential research demo. I just want to call the conductResearch function. The conductResearch function is where I actually define my agent. I have my prompt here. Now, this is an orchestrator prompt. An orchestrator is an agent that's orchestrating other agents. Our prompt is: "You are a research orchestrator coordinating specialized subagents. You have access to three subagents: researcher, analyzer, and summarizer."

How do we provide these three subagents in the code? Let's look at that. Here I have my typical Claude Agent SDK agent. What's different today? There are two things that are different. The first one is the existence of this `agents` property on the options object. The second one is in allowedTools: we have this new Task tool. The Task tool is what the Claude Agent SDK uses to spawn subagents on demand. You must have this Task tool if you want your Claude Agent SDK agent to spawn subagents when they're needed. The second one is `agents`. `agents` is nothing but a record of the name of the agent and an agent definition object.

Let's look at our subagents now. If I go up, I have my researcher, createResearcherAgent; analyzer, createAnalyzerAgent; summarizer, createSummarizerAgent. First, we want to research a topic, analyze the findings, and then summarize them into a nice report for the user.

Here, let's look at createResearchAgent. It follows what is called an AgentDefinition. This is imported all the way up here from the Claude Agent SDK: AgentDefinition. The AgentDefinition is nothing but the name of the agent, a description, a prompt. "You are a research specialist" — so each subagent can have their own prompt, have their own description so that the main agent knows when to call them, can have their own model — can have either sonnet, haiku, or opus — and then can have their own tools. In this case, because it's a research agent, we gave it WebSearch tools.

The good thing about subagents is that they run in their dedicated context. They don't pollute the orchestrator's context window. Each of these subagents has its own context. This researcher can go and research 5, 6, 7 different topics and report back to the orchestrator without polluting the orchestrator's context window. The context window of the orchestrator only has the summary that this subagent reports back to it, and not the actual individual searches that this guy performs.

Now, we look at our AnalyzerAgent. It basically just returns the same AgentDefinition type. Let's look at that type actually. Here: description, tools, disallowedTools — if you don't want some tools to be used in a subagent, we add them here — a prompt, a model, which just takes one of these three or "inherit." Inherit simply means use the main model from the orchestrator. MCP servers: the subagent can have its own MCP server spec here. And then criticalSystemReminder, experimental — we probably don't want to mess with that.

Let's go back to our agent definitions here. Our AnalyzerAgent has its own description and its own prompt: "You're a data analysis specialist." It has its own model. It doesn't have any tools because it doesn't need any. Here, our SummarizerAgent simply summarizes the report, also has a prompt, doesn't have any tools. If you want this agent to write to, say, a Markdown file in the current directory, you would give it Write access. The model here is haiku because it simply summarizes things.

Let's go back to our main agent code. Now we understand what everything here means. allowedTools, we already know. The Task tool — you must have it to spawn subagents — and then our subagents in the `agents` property. I'm not sure why it's just not called subagents. Then we have our model, and maxTurns: how many turns does this agent have. Here, I have some code to basically just console.log the subagents that we're spawning, the tools used, and the elapsed time. I'm handling some errors at the bottom here. At the end, we return the topic and the final report for display to the user.

Let's run this and see what happens. Here inside the demo folder I'm running npm run start. Now I have my sequential orchestration. Let me expand that a little bit. Now, in eight seconds, we're invoking one subagent — research renewable energy — and this is how we're invoking it. The tool use: it's using the Task tool. That's why it's very important to have it in allowedTools, and it's giving it the prompt and the description. We're researching renewable energy.

Then here we're doing web search. This is actually running inside the researcher subagent, because we gave it WebSearch. This is the tool use from inside the subagent. That's the query that it's researching. Here, again, inside the subagent, we're researching some more stuff about renewable energy, and another search, and another search, and yet another search. That is all the instances or all the runs of the WebSearch inside the researcher subagent.

Now we're invoking the analyzer, and we're analyzing all of what the researcher subagent returned. Then here we're creating a report based on the analysis of the analyzer agent. These are the research findings from the researcher, and then here are the analysis insights from the analyzer, and we're asking it to create a comprehensive report. Once this is done, we will get a nice, comprehensive report of all of these findings. In the interest of time, let me close this.

Now, that is an example of sequential execution of subagents. But we can actually spawn these subagents in parallel without you needing to do anything in the code. In the parallel research execution, the only thing that we add here is that we need to spawn these in parallel. If you just tell that to Claude in the prompt, it knows to spawn them in parallel. Oftentimes, Claude is smart enough to know when to spawn subagents in parallel, but it's always good to tell it in the prompt exactly when you want it to research, say, different topics like we're having here. We're using the research agent to research in parallel.

Here, we're giving it our subagents — the same subagents we saw before. There is no other change other than asking it to run in parallel. Our subagents, our allowedTools includes the Task tool, and we're asking it to research in parallel. Because we're asking it to research, it might just spawn the researcher subagent three times, then we create a summary using the summarizer agent.

Let's see that in action. This is our report from earlier, from our sequential research. Let's clear that out. Then let me npm run start again. Now we're conducting research in parallel about three different topics. We should see three invocations of the researcher agent in parallel. That's the first one, that's the second, and that's the third. As you can see, they spawn immediately one after the other. We got the logs one after the other, so these are spawned in parallel. Now, after these are done, we will invoke our summarizerAgent to summarize all of this content and return some nice Markdown for us.

That is subagents in the Claude Agent SDK. To recap, all you need is this `agents` property, and you create your own subagents here based on the AgentDefinition. Simply return an object with a description, a prompt, model, tools, disallowedTools, and all of those fields inside AgentDefinition, and make sure you include the Task tool. If you need some parallel execution that you want to enforce in your prompt, just say to research in parallel — you don't need any more code.

#### Access the workspace

Access the workspace from the Cloud Resources tab and navigate to the lesson-10-multi-agent-orchestration/demo folder to find the demo code. If you want to run the code locally, you can also find it on GitHub here (opens in a new tab).

#### Project Setup and Execution

Follow these steps to set up and run the multi-agent research assistant demo.

##### 1. Install dependencies

From the root directory of the repository, run the following command to install the necessary packages.

```bash
npm install
```

##### 2. Configure environment variables

You will need to create a .env file to store your API credentials and model configuration.

Copy the example environment file. In the demo directory for this lesson, run:

```bash
cp .env.example .env
```

The .env file is pre-configured to use the ANTHROPIC_MODEL variable. In the Vocareum workspace, your API key and base URL are already set up, so no further changes are needed.

##### 3. Run the demo

To execute the project, navigate to the demo directory for this lesson and run the start command. This will trigger the sequential research process.

```bash
npm start
```

You will see the orchestrator invoke the researcher, then the analyzer, and finally the summarizer to produce a final report on the topic "Recent advances in renewable energy storage."

#### Code Walkthrough

The demo is structured around an orchestrator that manages a team of specialized subagents. Let's examine the key components in src/research-orchestrator.ts.

##### Defining specialized subagents

Instead of creating one general-purpose agent, the system defines three specialists. Each is created using a factory function (e.g., createResearchAgent) that returns an AgentDefinition. This pattern allows for easy customization.

Each subagent has a unique configuration:

- **description**: Explains the agent's specialty so the orchestrator knows when to use it.
- **prompt**: Provides specific instructions for how the agent should perform its task.
- **tools**: Lists the tools the agent can use. Only the researcher has access to WebSearch.
- **model**: Specifies the model to use. Lighter models like haiku can be used for simpler tasks like summarizing to reduce cost and latency.

```typescript
// Subagents are defined using factory functions
const subagents: Record<string, AgentDefinition> = {
    researcher: createResearchAgent(),
    analyzer: createAnalyzerAgent(),
    summarizer: createSummarizerAgent(),
};
```

##### Orchestrating the workflow

The conductResearch function orchestrates the multi-agent workflow. The orchestrator's prompt is crucial, as it defines the entire plan. It explicitly tells the orchestrator to use the subagents in a specific sequence: research, then analyze, then summarize.

To enable the orchestrator to delegate tasks, two key options are passed to the query function:

- `agents: subagents`: This registers the specialized agents, making them available to the orchestrator.
- `allowedTools: ["Task"]`: This gives the orchestrator access to the Task tool, which is the mechanism for invoking a subagent.

```typescript
export async function conductResearch(topic: string): Promise<ResearchResult> {
    const orchestratorPrompt = `You are a research orchestrator...
                      For the topic "${topic}", coordinate these agents in sequence:

                      1. RESEARCH PHASE: Use the researcher subagent...
                      2. ANALYSIS PHASE: Use the analyzer subagent...
                      3. SUMMARY PHASE: Use the summarizer subagent...`;

    // ...

    for await (const message of query({
    prompt: generateMessages(orchestratorPrompt),
    options: {
      allowedTools: ["Task"], // Allows orchestrator to invoke subagents
      agents: subagents,       // Registers the subagents
      model: process.env.ANTHROPIC_MODEL,
      maxTurns: 10,
    },
    })) {
    // ...
    }
    // ...
}
```

##### Orchestration patterns

The demo showcases two primary orchestration patterns.

- **Sequential orchestration**: As seen in conductResearch, agents are called in a specific order. The analyzer must wait for the researcher's findings before it can begin its work. This is useful for dependent tasks.
- **Parallel orchestration**: The conductParallelResearch function demonstrates how to run multiple tasks at the same time. The prompt asks the orchestrator to research multiple topics "IN PARALLEL." The SDK handles these simultaneous Task tool calls, significantly speeding up workflows with independent tasks.

---

### Exercise: Build a Sales Opportunity Qualification Multi-Agent System

In this exercise, you will build a multi-agent system that automates the sales qualification process. You will create an orchestrator agent that coordinates three specialized subagents to research a company, analyze its competitive position, and score the opportunity based on standard criteria.

Your goal is to complete the qualifyOpportunity() function in the src/sales-qualifier.ts file. This involves defining the subagents, implementing the orchestration logic, and processing the results to produce a structured sales briefing.

#### Learning goals

In this exercise, you will learn how to:

- Define subagents with a description, prompt, tools, and model.
- Use an async generator to provide a prompt for streaming compatibility.
- Enable an orchestrator agent to invoke subagents using the Task tool.
- Combine the output from multiple agents into a structured JSON object.

#### Exercise goal

The objective is to implement a multi-agent system that takes a company name and contact information as input and produces a detailed, structured sales briefing in JSON format. The system will use an orchestrator to delegate tasks to specialized agents for research, analysis, and scoring.

#### Requirements

To complete this exercise, you will need:

- Node.js and npm installed.
- An .env file configured for your environment.
- The starter code provided for this exercise.

#### Setup instructions

Access the workspace from the Cloud Resources tab and navigate to the lesson-10-multi-agent-orchestration/exercise/starter folder to find your starter code. If you want to run the code locally, you can also find it on GitHub here (opens in a new tab).

First, ensure all project dependencies are installed and your environment is configured correctly.

1. From the repository's root directory, install the necessary packages by running:

```bash
npm install
```

2. Navigate to the exercise's starter directory.
3. Copy the example environment file to create your own configuration:

```bash
cp .env.example .env
```

*In the exercise workspace, your API credentials are pre-configured. The `.env` file only needs to specify the model, like `ANTHROPIC_MODEL=claude-3-5-sonnet-20240620`. If you are working locally, you must add your `ANTHROPIC_API_KEY` and `ANTHROPIC_BASE_URL` to the `.env` file.*

#### Project overview

The starter code is organized into a src directory containing three key files:

- **sales-qualifier.ts**: This is the main file where you will write your implementation. It contains TODO comments to guide you.
- **sample-prospects.ts**: This file provides test data for three different sales prospects to ensure your system works as expected.
- **index.ts**: This is the test runner that executes your qualifyOpportunity function with the sample data. You do not need to modify this file.

#### System architecture

Your system will have one main orchestrator agent that coordinates the work of three specialized subagents.

The orchestrator receives the initial request to qualify an opportunity.

It uses the Task tool to invoke the appropriate subagent for each step.

- **company-researcher**: Gathers public information about the company using its WebSearch tool.
- **competitive-analyzer**: Analyzes the prospect's needs and our competitive position.
- **qualification-scorer**: Assesses the opportunity against BANT criteria (Budget, Authority, Need, Timeline).

The orchestrator collects the outputs from all subagents and compiles them into a final, structured sales briefing.

#### Your tasks

Your work will focus exclusively on the src/sales-qualifier.ts file. Follow the four TODO comments to complete the implementation.

##### Todo 1: Implement the generateMessages async generator

The query function can accept an async generator for its prompt. This pattern is necessary for streaming compatibility. Your first task is to implement the generateMessages function to yield a user message in the required format.

```typescript
async function* generateMessages(userMessage: string) {
    yield {
    type: "user" as const,
    message: { role: "user" as const, content: userMessage },
    parent_tool_use_id: null,
    session_id: "sales-qualifier-session",
    };
}
```

##### Todo 2: Define the subagents

Next, define the three subagents in the subagents object. Each subagent requires a description, a prompt, a list of tools, and a model. Fill in the missing values for the company-researcher, competitive-analyzer, and qualification-scorer.

- The description helps the orchestrator understand what each subagent does.
- The prompt contains the core instructions for the subagent's task.
- For the company-researcher, remember to assign it the WebSearch tool. The other two agents do not require tools, as they will operate on the context provided by the orchestrator.

##### Todo 3: Call the query function

With the subagents defined, you can now call the query() function. The orchestrator needs to be configured correctly to manage the subagents. Pass an options object that includes:

- **allowedTools**: Set this to ["Task"] to permit the orchestrator to invoke other agents.
- **agents**: Pass the subagents object you defined in the previous step.
- **outputFormat**: Use the provided SalesBriefingJSONSchema to ensure the final output is a structured JSON object.
- **model**: Use a capable model like "sonnet" for the orchestrator.

##### Todo 4: Handle the message stream

The query() function returns a stream of messages. You need to loop through these messages to monitor the process and capture the final result.

- **Log subagent activity**: When you see a message of type tool_use where the tool name is Task, log the input to the console. This shows you which subagent the orchestrator is calling and with what instructions.
- **Return the final result**: When you receive a result message with a subtype of success, extract the structured_output and parse it using the SalesBriefingSchema before returning it.

#### Running the exercise

Once you have completed all the TODOs, you can run the test script from the exercise's starter directory.

```bash
npm start
```

#### Success criteria

Your implementation is successful if it meets the following criteria:

- The script runs without errors and qualifies all three sample prospects.
- The console logs show the orchestrator invoking each of the three subagents via the Task tool.
- The final output for each prospect is a complete sales briefing that matches the structure of SalesBriefingSchema.
- The final recommendations are logical:
  - TechCorp: "Pursue"
  - GrowthStartup: "Nurture" or "Pursue"
  - LocalBiz: "Pursue"

---

### Exercise Solution: Build a Sales Opportunity Qualification Multi-Agent System

In this exercise, you will build a sophisticated multi-agent system to automate the qualification of sales opportunities. You will create an orchestrator that coordinates the work of three specialized subagents responsible for researching a company, analyzing its competitive position, and scoring the sales opportunity.

This solution demonstrates how to combine multiple agents, each with its own expertise and tools, to accomplish a complex business task. You will also use structured output to ensure the final result is a consistent, machine-readable JSON object.

#### Solution overview

The goal is to build a system that takes a prospect's company name and contact information and produces a detailed SalesBriefing JSON object. This briefing will help a sales team decide whether to pursue, nurture, or disqualify a lead.

#### Video Transcript

Welcome back. In the exercise, you were tasked with creating a multi-agent system for a sales opportunity qualifier agent. We have an orchestrator that coordinates a researcher, an analyzer, and a scorer. Let's look at the code for that.

In our qualifyEnterpriseProspect function, we get a prospect from our sample-prospects.ts file, as you can see here. We just get the first one for the sake of the exercise, and now we're going to call our qualifyOpportunity with the company name and then the name of the prospect.

Here, this is the meat of this exercise. Let's walk through the code for the actual agent. This is a Claude Agent SDK agent that defines a sales qualifier orchestrator that coordinates three subagents. First, we have our prompt: "You are a sales intelligence orchestrator, coordinating specialized subagents. You have access to three subagents: company-researcher, competitive-analyzer, and qualification-scorer." We have a workflow defined for our multi-agent system here. "After all agents complete, compile a comprehensive sales briefing with the following information."

Now, the main thing in this exercise that I want you to remember is that in order to turn this from a simple agent to a multi-agent orchestration system, you must add this `agents` property under options of our query input object. The subagents is nothing but a record of a string and AgentDefinitions.

Here, let's look at our subagents. The first one is company-researcher. That's the string, that's the name of the subagent. The second, we have an AgentDefinition. If you inspect the AgentDefinition from the SDK, you'll see that you expect a description, a set of tools that this agent is allowed to use, disallowedTools that this agent is not allowed to use, the prompt, a model, some MCP servers, and an experimental flag.

Here we're using the description, "research specialist," the prompt, "you're a company research specialist," and so on and so forth. Then we have the tools: because this is a research agent, we want to give it WebSearch. This subagent is going to perform web search itself and not pollute the context window of the main orchestrator agent with web search data. It's using Haiku, a simple and fast model, because we don't really want it to reason over anything.

Then we have our competitive-analyzer: again, a description, a prompt. It doesn't have a tool set because it doesn't need any, and then Haiku as well. The third one is our scorer: a description, a prompt, no tools because it doesn't need any again, and the model is Haiku.

As you can see, we have defined a record of three subagents here — subagents 1, 2, and 3 — and we will invoke all of these from our main orchestrator agent by using the Task tool. The Task tool is what the Claude Agent SDK agent uses to spawn subagents on demand. When a subagent is needed, it will look into performing a Task tool if that is allowed. You must add it to your allowedTools array. These two things are really what defines a multi-agent system using the Claude Agent SDK.

Here we define our model, some structured output format, maxTurns — the number of turns that we don't want this agent to exceed — and then we have some logging here of running inside subagents, just to make sure that we are running the correct tools and we're invoking the correct subagents. I also have an elapsed timer here that just calculates the amount of time this entire thing takes.

Let's run this and see what happens. Inside the Lesson 10 multi-agent orchestration exercise solution: npm run start. Now we're qualifying TechCorp Industries. That's the name of the company, and that's the contact. We just grabbed a random contact from our sample contacts list, VP of Engineering.

Now, here's everything that's happening within our multi-agent system. First, we invoked our subagent to research TechCorp. That's the tool use, the Task tool, which is why it's very important to add it in allowedTools. This is the subagent that we are spawning right now, the company-researcher. We're giving it a prompt, and then here, after we researched the company, we're analyzing their competitive position by using the Task tool again, but calling a different subagent now, the competitive-analyzer, with a dedicated prompt as well. Then, when that is completed, we're calling the qualifier agent — here, the qualification-scorer agent — using the Task tool again, giving it a prompt.

Each one of these agents is working on the output of the agent before it. As you can see here, we're researching. That's the tool use of the researcher agent, actually, so that's running inside the researcher agent. See here, we're doing some research.

Once all of this is completed, we will get a nice report using our structured output schema. Our report has now come back. It took a significant amount of time. But now we can see the company profile, competitive analysis, and qualification, some deal metrics, and talking points. And that's multi-agents in the Claude Agent SDK.

#### Access the workspace

Access the workspace from the Cloud Resources tab and navigate to the lesson-10-multi-agent-orchestration/exercise/solution folder to find the solution code. If you want to run the code locally, you can also find it on GitHub here (opens in a new tab).

#### The architecture

The system uses a hierarchical agent structure:

- **Orchestrator Agent**: This is the main agent. Its only job is to delegate tasks to the appropriate subagents in a specific sequence. It uses the Task tool for this delegation.
- **Subagents**: These are specialized agents that perform specific parts of the overall task.
  - **company-researcher**: Uses the WebSearch tool to gather public information about a company.
  - **competitive-analyzer**: Analyzes the prospect's current situation based on the researcher's findings.
  - **qualification-scorer**: Uses the research and analysis to assess the opportunity against BANT criteria (Budget, Authority, Need, Timeline).

The orchestrator calls each subagent in order, waits for the result, and then compiles all the information into a single, structured SalesBriefing object.

#### Step-by-step instructions

Follow these steps to build the multi-agent system. The main logic is in the src/sales-qualifier.ts file.

##### Step 1: Define the output schema

First, you need to define the exact structure of the final output. Using a schema ensures the orchestrator agent always returns data in the correct format. The solution uses the Zod library for this.

The SalesBriefingSchema defines all the fields for the final report, including the company profile, competitive analysis, and qualification scores. This Zod schema is then converted into a JSON Schema format that the agent system can understand.

```typescript
// src/sales-qualifier.ts

export const SalesBriefingSchema = z.object({
  companyProfile: z.object({
    name: z.string(),
    industry: z.string(),
    // ... other fields
  }),
  competitiveAnalysis: z.object({
    currentSolution: z.string(),
    // ... other fields
  }),
  // ... other main sections
});

export const SalesBriefingJSONSchema = zodToJsonSchema(SalesBriefingSchema, {
  $refStrategy: "root",
});
```

##### Step 2: Define the specialized subagents

Next, you define the three subagents. Each subagent is an AgentDefinition object with a unique description, prompt, tools, and model.

- **company-researcher**: Its prompt instructs it to gather company intelligence. It is the only agent with access to the WebSearch tool.
- **competitive-analyzer**: Its prompt focuses on strategic positioning. It has no tools and relies on information provided to it.
- **qualification-scorer**: Its prompt directs it to assess the opportunity using the BANT framework and calculate a win probability.

Notice that the subagents use the haiku model, which is faster and more cost-effective for these specialized tasks.

```typescript
// src/sales-qualifier.ts

const subagents: Record<string, AgentDefinition> = {
  "company-researcher": {
    description: "Research specialist that gathers company intelligence",
    prompt: `You are a company research specialist...`,
    tools: ["WebSearch"],
    model: "haiku",
  },

  "competitive-analyzer": {
    description: "Analyst that compares prospect's solution to ours",
    prompt: `You are a competitive analysis specialist...`,
    tools: [],
    model: "haiku",
  },

  "qualification-scorer": {
    description: "Scorer that assesses BANT criteria and deal probability",
    prompt: `You are a sales qualification specialist...`,
    tools: [],
    model: "haiku",
  },
};
```

##### Step 3: Create the orchestrator agent's prompt

The orchestrator's prompt is crucial. It defines the high-level workflow and tells the agent how to use its subagents. The prompt explicitly lists the subagents and the three-step workflow it must follow. It also instructs the agent to return the final result as structured JSON.

```typescript
// src/sales-qualifier.ts

const orchestratorPrompt = `You are a sales intelligence orchestrator...

You have access to three subagents via the Task tool:
- company-researcher: Gathers company intelligence
- competitive-analyzer: Analyzes competitive position
- qualification-scorer: Assesses BANT and calculates deal metrics

...

WORKFLOW:
1. Use company-researcher to research the company
2. Use competitive-analyzer to analyze their competitive position
3. Use qualification-scorer to assess BANT and calculate deal probability

...

Return the briefing as structured JSON.`;
```

##### Step 4: Implement the main qualification function

The qualifyOpportunity function brings everything together. It calls the query function with the orchestrator's prompt and a specific configuration.

The options object is key here:

- `allowedTools: ["Task"]`: This restricts the orchestrator to only use the Task tool, forcing it to delegate all work.
- `agents: subagents`: This provides the definitions of the subagents to the system.
- `model: "sonnet"`: The orchestrator uses the more capable sonnet model for its coordination role.
- **outputFormat**: This tells the agent to structure its final response according to the SalesBriefingJSONSchema defined in Step 1.

The code then iterates through the agent's messages. When a final result message with structured_output is received, it is parsed against the Zod schema and returned.

```typescript
// src/sales-qualifier.ts

for await (const message of query({
  prompt: generateMessages(orchestratorPrompt),
  options: {
    allowedTools: ["Task"],
    agents: subagents,
    model: "sonnet",
    outputFormat: {
      type: "json_schema",
      schema: SalesBriefingJSONSchema,
    },
    maxTurns: 15,
  },
})) {
  // ...
  if (message.type === "result" && message.subtype === "success" && message.structured_output) {
    return SalesBriefingSchema.parse(message.structured_output);
  }
  // ...
}
```

##### Step 5: Run the solution

To see the system in action, you can run the test file from the terminal. This file imports qualifyOpportunity and calls it with sample prospect data.

From the exercise/solution directory, run:

```bash
npm start
```

You will see the orchestrator invoke each subagent in sequence and then print the final, formatted sales briefing to the console.

#### Common mistakes to avoid

- **Orchestrator doing work itself**: Make sure the orchestrator's allowedTools is set to ["Task"]. If you grant it WebSearch, it might try to do the research itself instead of delegating, defeating the purpose of the subagent pattern.
- **Vague subagent prompts**: The prompts for subagents should be very specific about their roles and responsibilities. A vague prompt can lead to poor or inconsistent performance.
- **Incorrect schema definition**: If the outputFormat schema does not match the orchestrator's final task description, the model may struggle to produce a valid JSON output.

#### Summary

In this exercise, you successfully built a multi-agent system for a practical business use case. You created an orchestrator that delegates work to a team of specialized subagents using the Task tool. You also learned how to enforce reliable, structured JSON output using outputFormat with a schema defined by Zod. This pattern of coordinating specialized agents is a powerful way to build complex and robust AI applications.

#### Key terms

- **AgentDefinition**: A configuration object that defines an agent's properties, including its prompt, tools, and model.
- **Task Tool**: A special tool that allows an orchestrator agent to delegate a task to a specified subagent.
- **Structured Output**: A feature that forces an agent to return its final answer in a specific format, such as JSON that conforms to a predefined schema.
- **Zod**: A TypeScript-first schema declaration and validation library, often used to define the structure for agent outputs.

---

### Module Summary

Congratulations on designing and implementing a multi-agent system. You have demonstrated the ability to coordinate multiple specialized agents to work together toward a common goal.

#### Coordinating Multiple Agents

You built a system where an orchestrator managed a team of subagents. You applied this pattern by creating a research assistant system that could gather, analyze, and summarize information on a given topic.

#### Applying the Orchestration Pattern

This modular approach is highly adaptable for other multi-step processes, such as automating content creation. By moving beyond single-agent applications, you are now equipped to build more robust and scalable solutions.

#### Key Terms

- **Orchestrator**: A primary agent responsible for coordinating one or more subagents to accomplish a complex goal.
- **Subagent**: A specialized agent that performs a specific task under the direction of an orchestrator.

---

## LESSON 4: Building a Hub-and-Spoke Multi-Agent System with the Anthropic Python SDK

### Introduction to Building a Hub-and-Spoke Multi-Agent System with the Anthropic Python SDK

#### Why This Matters at Work

You're a junior AI platform engineer at a contract electronics manufacturer. Every shift, the line produces a stream of free-text defect reports written by operators ("shiny blob between pins 3 and 4 on the regulator, board failed continuity"), and a shift supervisor has to turn each one into a structured corrective-action plan within minutes. Done by hand, this is 20-40 minutes per report, scattered across taxonomy lookups, supplier records, and root-cause notes. Done with a coordinated multi-agent system, it's seconds. By the end of this project module you'll own that system: a Python package and CLI that takes one defect report as input and returns a remediation plan a supervisor can act on, ready to drop into the platform team's shared agent infrastructure.

#### See the Finished Project in Action

In the video below you'll see the finished CLI pipe one of the sample defect reports into the coordinator, watch four scoped subagents take turns producing structured outputs, and read back a corrective-action report on stdout in under thirty seconds.

#### Video Transcript

Hi. On a contract electronics line, operators type defect reports in plain language all shift, such as "shiny blob between pins 3 and 4 on the regulator, board failed continuity." A supervisor turns each one into a corrective-action plan fast. By hand, that's 20-40 minutes per report. We build a multi-agent system that does it in seconds, with one coordinator delegating to four specialists.

Here we have the finished system running on one real defect report. Watch the terminal. The coordinator reads the report, then fans the work out. The defect classifier and the supplier lookup run at the same time, because they don't depend on each other. Then the root cause investigator takes their findings, and the report writer turns the whole thing into a plan. Four scoped subagents, typed handoffs between every one of them, and no fixed script telling the coordinator what to do next.

Here is what lands on stdout. In under 30 seconds, a structured corrective-action report. Look at the actions: five concrete steps. Recalibrate the solder reflow nozzle and check the thermal profile across pins 3 and 4. Audit the solder paste dispensing and add inline paste inspection. Pull the incoming inspection report for that component lot from the supplier, and X-ray the boards from the affected window. This is a one-line shop-floor complaint turned into a supervisor-ready remediation list.

Coverage gap: none. Refinement rounds: zero. The first pass came back clean.

Now a second report, a tougher one: a cold joint and an open pin on the regulator. Same story — classify it, look up the supplier lot, find the root cause, write the plan, all in seconds. But look at this field: refinement rounds. This is the system grading its own work. Here it reads zero; the first pass was complete. But when the report agent decides a hypothesis is too thin, the coordinator does not ship it. It writes a sharper query, re-investigates on its own, and a hard cap means it can never loop forever. That self-check, bounded so it can never run away, is the heart of this project.

You build this across four exercises. First, the coordinator and the four scoped subagents. Then spawning the independent ones in parallel, each with its own context. Then passing validated, typed outputs between agents, so nothing crosses a boundary unchecked. Finally, the bounded refinement loop behind that self-check. By the end, the whole system — package, CLI, and a test suite proving all four patterns hold — is yours.

Let's start with the coordinator.

#### What You'll Build

A Python multi-agent system that triages electronics-defect reports for a fictional manufacturer called BrightCircuit. A single coordinator agent receives a JSON defect report, delegates analysis to four specialized subagents (defect classification, supplier sourcing lookup, root cause investigation, and corrective-action report authoring), and returns a structured remediation plan. The system is built to the kind of standards a platform team would expect: typed payloads between every agent, parallel execution where the work is independent, partial-failure handling so one bad subagent doesn't sink the whole run, and a bounded refinement loop that catches thin analyses before they reach the supervisor.

#### What You'll Learn to Do

By the end of this project module, you'll be able to:

- Design a hub-and-spoke multi-agent system with scoped, goal-oriented subagent definitions.
- Spawn parallel subagents with per-subagent scoped context.
- Pass structured Pydantic outputs between agents with validated handoff.
- Implement a bounded iterative refinement loop with coverage-gap detection.

#### How the Project Unfolds

The four exercises build cumulatively. Each one picks up where the previous left off, and by the end of Exercise 4 you have the full working project.

| # | Exercise | Adds |
|---|----------|------|
| 1 | Define the Coordinator and Four Scoped Subagents | The four SubagentDefinition contracts plus the SCOPE_COVERAGE map. |
| 2 | Spawn Subagents in Parallel with Scoped Context | The _spawn_independent parallel branch and the coordinator's orchestration flow. |
| 3 | Pass Structured Outputs Between Agents with Pydantic Handoff | Validated build_root_cause_payload plus the cited-evidence model validator. |
| 4 | Add a Bounded Iterative Refinement Loop | The coverage_gap while-loop, _build_refinement_query, and max_refinements bound. |

#### What You'll Have at the End

- A working manufacturing-qc Python package and CLI that triages one defect report against the real Anthropic API.
- A test suite of 42 tests proving the four coordination patterns (parallel spawn, scoped context, structured handoff, bounded refinement) hold.
- A portfolio-ready example of multi-agent orchestration on a reproducible industrial-IoT domain that transfers directly to other "free text in, structured action plan out" workflows.

#### Setup

Each exercise is a self-contained Python package with its own starter/ and solution/. The starter code is already loaded in your Vocareum workspace for each step, so you don't need to clone anything. Before running a step's tests, set up its environment once from inside that step's starter/ directory:

```bash
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"
```

Then run the tests:

```bash
.venv/bin/pytest
```

(Plain pytest also works once the package is installed in your active environment.) The Vocareum workspace already sets ANTHROPIC_API_KEY and ANTHROPIC_BASE_URL for you — see **Accessing and Using the Claude API Vocareum Key**. The unit tests run fully offline; only the one optional live-integration test per step calls the API.

#### Resources

- Starter code for Exercise 1: Build a Hub-and-Spoke Multi-Agent System/01-scoped-subagents/starter/
- Anthropic Messages API tool-use reference (the production runner uses the SDK's tools parameter to schema-bind subagent outputs).
- Pydantic v2 docs (every payload crossing an agent boundary is a Pydantic model).

---

### Hub-and-Spoke Multi-Agent Systems with Scoped Subagents

In this short demo you'll see what a hub-and-spoke multi-agent system actually looks like in code: a coordinator at the center, several specialist subagents around it, and a small data structure that names each specialist's role, prompt, allowed tools, and output shape.

#### Key takeaways

- A hub-and-spoke system is four small contracts plus a coordinator, not one big agent that branches internally.
- Each subagent gets a goal-oriented system prompt: it names what the agent is trying to do and what shape its output must take. It does not list step-by-step procedures.
- The set of tools a subagent is allowed to call is part of its contract. The supplier subagent gets a database lookup tool; the report agent does not.
- The coordinator owns every cross-agent message. No subagent ever calls another subagent directly. That's what makes it "hub-and-spoke" instead of a mesh.

#### A representative snippet

```python
from dataclasses import dataclass
from pydantic import BaseModel

@dataclass(frozen=True)
class SubagentDefinition:
    name: str
    system_prompt: str
    allowed_tools: tuple[str, ...]
    output_schema: type[BaseModel]

QUERY_CLASSIFIER = SubagentDefinition(
    name="query_classifier",
    system_prompt=(
        "You are a research query classifier. Your goal is to label an incoming "
        "research question with a topic taxonomy code. Your output contract: "
        "return JSON conforming to QueryClassification with fields topic_code "
        "and confidence."
    ),
    allowed_tools=(),
    output_schema=QueryClassification,
)
```

Notice how the prompt names the goal, names the output contract using the exact phrase "return JSON conforming to QueryClassification", and gives the subagent zero tools because it doesn't need any. That's the shape you'll write four times in Exercise 1.

#### What to watch for in Exercise 1

When you write the four BrightCircuit subagent definitions, keep the scopes clean:

- The defect classifier doesn't know about components.
- The supplier data subagent doesn't read the defect description.
- The root cause agent doesn't author corrective actions.
- The report agent doesn't query the components database.

If two subagents start describing each other's work in their prompts, the scope partition is leaking and you'll have a hard time reasoning about who's responsible for what.

---

### Exercise: Define the Coordinator and Four Scoped Subagents

This is Exercise 1 of the BrightCircuit Manufacturing QC project. You're starting from the bootstrap scaffold: the project skeleton, the Pydantic models, the Anthropic SDK runner, the SQLite tool, the CLI, and four sample defect reports are all already in place. Your job in this exercise is to write the four subagent contracts that will drive the rest of the system.

#### What You're Learning Here

A hub-and-spoke multi-agent system is four small contracts plus a coordinator, not one big agent that branches internally. Each contract names a goal and an output shape, never a procedure. In code, that contract is a SubagentDefinition dataclass with four fields: name, system_prompt, allowed_tools, and output_schema. The coordinator owns every cross-agent message, so no subagent ever calls a peer directly. Your anchor example: a defect-classifier subagent whose system_prompt says "your goal is to convert a defect description into a DefectClassification; return JSON conforming to DefectClassification" and whose allowed_tools is the empty tuple. That's the shape, four times, with the scopes partitioned so each subagent owns exactly one dimension of defect analysis.

You just saw the pattern in isolation in the preceding demo. Here you'll apply it to the project: write four such contracts for BrightCircuit's defect classifier, supplier data, root cause, and report subagents, and fill in a SCOPE_COVERAGE map that proves the four dimensions of defect analysis are partitioned across the four subagents with no overlaps and no orphans.

#### Now Apply It to the BrightCircuit Subagents

You're at BrightCircuit Electronics on day one of the platform team's multi-agent triage project. The pipeline architecture has already been decided (a coordinator delegating to four scoped subagents), but the subagent contracts themselves haven't been written. Your task is to write them, plus the SCOPE_COVERAGE map that documents which dimension each subagent owns.

#### What You'll Build

Four SubagentDefinition instances in manufacturing_qc/subagents.py (DEFECT_CLASSIFIER, SUPPLIER_DATA, ROOT_CAUSE, REPORT) and the SCOPE_COVERAGE dict in manufacturing_qc/coordinator.py. The four instances each get a goal-oriented system_prompt and a scoped allowed_tools tuple; the dict maps each subagent's name to the analysis dimension it owns.

#### Requirements

- Each system_prompt states the subagent's goal and includes the literal phrase "return JSON conforming to <SchemaName>" referencing its output schema.
- No prompt reads like a step-by-step procedure (no "First, ... Then, ... Next, ...").
- allowed_tools for each subagent is the minimal set: the classifier and root cause subagents need no external tools; supplier data needs sqlite_lookup; the report agent uses emit_report to finalize.
- The classifier prompt does not mention components (that's the supplier subagent's scope), and the supplier prompt does not mention the defect description (that's the classifier's scope).
- SCOPE_COVERAGE maps each subagent's .name to one of 'defect-type', 'sourcing', 'root-cause', 'corrective-action', and every dimension is covered exactly once.

#### How This Exercises Designing a Hub-and-Spoke Multi-Agent System with Scoped, Goal-Oriented Subagent Definitions

Writing the four SubagentDefinition instances IS the act of designing the hub-and-spoke system. The scopes you partition across them and the goal-oriented prompts you write together define the contract surface the coordinator depends on.

#### Resources

- Starter code: Build a Hub-and-Spoke Multi-Agent System/01-scoped-subagents/starter/
- Pydantic models: read manufacturing_qc/models.py to see what each subagent's output schema looks like.
- Tool names: sqlite_lookup is defined in manufacturing_qc/tools.py, but emit_report is supplied by the runner (manufacturing_qc/runner.py), not tools.py. You just name it in allowed_tools; you don't implement it. (If you grep tools.py for emit_report and don't find it, that's expected.)
- BrightCircuit defect taxonomy: codes such as SOLDER-BRIDGE, COLD-JOINT, TOMBSTONE, MISALIGN, CRACK, CORROSION. Severity is low | medium | high | critical.

#### Verify

```bash
.venv/bin/pytest tests/test_subagent_definitions.py -x
```

All 12 tests pass.

#### Troubleshooting

- **test_each_prompt_states_output_contract fails**: your prompt is missing the literal substring "return JSON conforming to <SchemaName>". The test uses an exact substring match, so the phrase must appear verbatim with the schema name (DefectClassification, SupplierFindings, RootCauseHypothesis, or SubagentReport).
- **test_prompts_are_not_procedural fails**: check for procedural tells like "step 1", "first,", "then,", "next,", or "after that" in any prompt. Replace them with goal statements ("your goal is to ...").
- **test_classifier_prompt_does_not_mention_components fails**: the substring "component" appears somewhere in the classifier prompt. Strip it. Sourcing is the supplier agent's scope; the classifier reads the defect description, not the parts list.

#### Stretch Challenges (Optional)

- Add a fifth subagent definition for a hypothetical IMAGE_DEFECT_ANALYZER that would accept a base64-encoded image of a defective board. Write its goal-oriented prompt (don't wire it into the coordinator) and think about what output_schema it would need.
- Refactor SCOPE_COVERAGE into a richer per-subagent metadata object that also records "primary input fields" and "produces output fields". Discuss the trade-off with the dict-of-strings version.

---

### Solution: Define the Coordinator and Four Scoped Subagents

#### Video Transcript

Here we lay down the contract surface for the whole multi-agent system: a coordinator and four scoped subagents, one per dimension of defect analysis — a defect classifier, a supplier data analyst, a root cause investigator, and a report author — each with a goal-oriented prompt and only the tools its job needs. This is the hub-and-spoke pattern.

The SubagentDefinition dataclass is already here: name, system prompt, allowed tools, and output schema. Four definitions exist, but are hollow. Every system prompt is empty, with a marker. So we have five tasks: four prompts plus a scope map in the coordinator. Let's fill them in.

First, the defect classifier. Its job is small: turn one free-text defect description into a structured classification. This prompt sets the pattern for all four. It has three things. First, it names a goal — convert a description into a DefectClassification — not a procedure. No "first this, then that," because that choreography burns tokens and crowds out the goal. Second, the output contract: "return JSON conforming to DefectClassification," which tells the model to emit structured output. Third, the scope fence: do not look up supplier information, do not propose remediation. Those are other agents' jobs, and fencing them out keeps the partition clean. The allowed_tools tuple stays empty. The classifier needs no external tools, and the runner adds its schema-bound emit tool.

Then we have the supplier data analyst, where scope becomes concrete. This is the one agent that touches a database. This also has the same shape: goal, then contract, then fences. But look at allowed_tools. This is the only definition that lists sqlite_lookup, and that line grants the tool, exposed only during the subagent's turn. Scope here isn't a comment. It's enforced by access. Grant only the tool the scope needs, nothing "just in case."

Then we have the root cause investigator. This takes the classifier's and supplier's output and proposes ranked causes with cited evidence.

Finally, let's add the system prompt and allowed tools for the report subagent. Notice the tool here is emit_report, not the database. The report author has no business querying SQLite. And coverage_gap is a seed for later: when the report spots a hole, it flags it, and a future exercise turns that into a refinement loop.

We have one task left, in the coordinator file. Let me switch to that. The SCOPE_COVERAGE map documents the partition explicitly, mapping each subagent to its dimension. We have four subagents, four dimensions, no overlap, nothing orphaned. This map isn't just a comment — a test reads it and fails if any subagent is missing or any dimension goes unclaimed. The partition is machine-checked.

Let's test this now. All 12 tests have passed. They confirm the four definitions carry the right fields; that the tool fences hold, so the supplier agent is the only one with the sqlite_lookup tool and the report author has no database access; that the prompts state a goal and not a procedure; and that the SCOPE_COVERAGE map leaves no dimension unassigned.

So let's review what we have done here. Four small contracts, each naming one dimension, each prompting a goal instead of a procedure, each holding the minimal tool grant, plus a coverage map a test can verify. That's the hub-and-spoke pattern, and it transfers to any "free text in, structured action out" pipeline: name the dimensions, write one contract each, let the coordinator route.

The subagents are defined, but nobody's driving them in parallel yet. That's the next exercise: wiring the coordinator to spawn them.

#### Step-by-Step Solution

##### 1. DEFECT_CLASSIFIER

The classifier's goal is small and self-contained: convert one free-text defect description into a DefectClassification. The prompt names that goal and the BrightCircuit taxonomy, then states the structured-output contract. It explicitly forbids the classifier from looking up supplier information or proposing remediation, because those are other agents' scopes.

```python
DEFECT_CLASSIFIER = SubagentDefinition(
    name="defect_classifier",
    system_prompt=(
        "You are the defect-classification specialist for an electronics manufacturer. "
        "Your goal is to convert a free-text defect description into a DefectClassification "
        "using the BrightCircuit defect taxonomy (codes such as SOLDER-BRIDGE, COLD-JOINT, "
        "TOMBSTONE, MISALIGN, CRACK, CORROSION) and assign a severity in "
        "{low, medium, high, critical} based on production impact. Your output contract: "
        "return JSON conforming to DefectClassification with fields defect_type (string), "
        "severity (one of the four), and description_summary (one sentence). Do not propose "
        "remediation. Do not look up supplier information. The coordinator handles routing."
    ),
    allowed_tools=(),
    output_schema=DefectClassification,
)
```

allowed_tools is the empty tuple because the classifier doesn't need any external tools. The Anthropic runner adds the schema-bound emit tool automatically; that's how the structured output round-trips back through the SDK.

##### 2. SUPPLIER_DATA

The supplier subagent looks up the implicated components in the SQLite component-sourcing table and summarizes cross-component patterns. The key scope rule: it never sees the defect description, because that's the classifier's territory.

`allowed_tools=("sqlite_lookup",)` is the only place where this tool is granted. That's how the runner knows to expose it during the supplier subagent's turn and only the supplier subagent's turn. This shape demonstrates scope partition through tool access.

##### 3. ROOT_CAUSE

The root cause subagent takes the classifier's and supplier's structured outputs and proposes ranked causes with cited evidence. Its prompt does an unusual thing: it inlines the exact vocabulary of input-field tokens that cited evidence is allowed to reference. That's because Exercise 3 adds a model validator that rejects evidence strings that don't begin with one of those tokens; the prompt and validator are coupled and must be edited together.

##### 4. REPORT

The report agent receives only the root cause hypothesis and the defect ID. It composes the corrective-action report and decides whether the hypothesis has a coverage gap (which will trigger the refinement loop in Exercise 4). `allowed_tools=("emit_report",)` exposes the structured-output emit tool by name.

##### 5. SCOPE_COVERAGE

The map in coordinator.py documents the partition explicitly. The test test_scope_coverage_constant_enumerates_dimensions asserts each subagent has an entry; test_subagent_prompts_jointly_cover_all_dimensions asserts each of the four dimensions is named somewhere in at least one subagent prompt.

```python
SCOPE_COVERAGE: dict[str, str] = {
    DEFECT_CLASSIFIER.name: "defect-type",
    SUPPLIER_DATA.name: "sourcing",
    ROOT_CAUSE.name: "root-cause",
    REPORT.name: "corrective-action",
}
```

#### Solution Code

Compare your work to the full solution in Build a Hub-and-Spoke Multi-Agent System/01-scoped-subagents/solution/.

#### How the Solution Demonstrates Designing a Hub-and-Spoke Multi-Agent System with Scoped, Goal-Oriented Subagent Definitions

The four SubagentDefinition instances are the system's hub-and-spoke contract surface. Each names exactly one analysis dimension; each prompts a goal, not a procedure; each holds the minimal tool grant for its scope. The SCOPE_COVERAGE map and its joint-coverage test make the partition machine-checked: if you later add a fifth dimension, the test will tell you it's orphaned until a subagent claims it. That's the design pattern transferring directly to any "free text in, structured action out" pipeline: name the dimensions, write one small contract per dimension, and let the coordinator route.

#### Common Mistakes to Avoid (Optional)

- **Procedural prompts.** It's tempting to write "First, parse the description. Then, look up the codes. Then, ..." because that's how you'd explain the task to a human. For an LLM subagent, that style burns tokens on choreography the model already knows and crowds out the goal. State the goal and the output contract; let the model decide the steps.
- **Overlapping scopes.** If the classifier prompt mentions components or the supplier prompt mentions the defect description, your scopes are leaking and partial-failure handling will be murky later. Tests test_classifier_prompt_does_not_mention_components and test_supplier_prompt_does_not_mention_defect_description catch these directly.
- **Granting unused tools.** Every tool a subagent can call is a tool the model can decide to call. If you give the classifier sqlite_lookup "just in case," the live test will sometimes see the classifier wander off and try to query the database. Grant only what the scope needs.

---

### Spawning Subagents in Parallel with Scoped Context

Two ideas make _spawn_independent interesting: parallel awaiting via asyncio.gather (so two independent subagents share wall-clock time instead of running back-to-back), and per-subagent scoped payloads (each subagent receives only the fields its scope requires, not the full parent context).

#### Key takeaways

- Parallel = one coordinator turn, two awaited-together subagent calls in a single asyncio.gather. Two sequential awaits do not run in parallel.
- Each subagent receives only the fields its scope requires. The full parent context is not the default payload.
- `return_exceptions=True` lets one subagent fail without canceling the sibling task. Without that flag, a single failure cancels the parallel branch and your partial-failure logic never runs.
- The coordinator catches the exception (or the result), decides whether to downgrade or re-raise, and records partial failures so downstream agents can see them.

#### A representative snippet

```python
results = await asyncio.gather(
    self._runner.run(WEATHER_AGENT, {"city": req.city}),
    self._runner.run(TRAFFIC_AGENT, {"route_id": req.route_id}),
    return_exceptions=True,
)
weather_result, traffic_result = results

if isinstance(weather_result, BaseException):
    raise weather_result  # fatal: trip plan needs weather
if isinstance(traffic_result, BaseException):
    partial_failures.append(f"traffic_agent: {type(traffic_result).__name__}")
    traffic_findings = None
else:
    traffic_findings = traffic_result
```

Notice three things: the scoped payloads contain only city and route_id (not the whole TripRequest), `return_exceptions=True` is set so an exception from one branch becomes a value to inspect rather than a cancellation, and the two branches have different failure policies (weather is fatal, traffic is graceful).

---

### Exercise: Spawn Subagents in Parallel with Scoped Context

Picking up from Exercise 1: you defined the four subagent contracts and the SCOPE_COVERAGE map. The coordinator skeleton calls Coordinator.run and returns an empty CorrectiveActionReport. In this exercise you wire up the real orchestration: spawn the classifier and supplier subagents in parallel with scoped payloads, then thread their outputs through the existing root cause and report helpers.

#### What You're Learning Here

Parallel subagent execution is one coordinator turn that awaits two subagent calls together via asyncio.gather, not two sequential awaits. Each subagent receives only the fields its scope requires; the full parent context is not a default payload. The mental model: every call site is a contract that says "this subagent needs exactly these fields and produces exactly that schema." For BrightCircuit, the classifier needs `{"description": ...}` (nothing about components, nothing about shift), and the supplier needs `{"component_ids": [...]}` (nothing about the defect description). Your anchor example is the _spawn_independent method: a single `asyncio.gather(..., return_exceptions=True)` call wrapping two scoped runner invocations, followed by per-branch failure policies (classifier failure is fatal, supplier failure is graceful).

You just saw the pattern in isolation in the preceding demo. Here you'll apply it to the project: replace the coordinator's stub run method with the orchestration flow, and implement _spawn_independent so the classifier and supplier branches actually run in parallel with scoped payloads and partial-failure handling.

#### Now Apply It to Coordinator Orchestration

Same BrightCircuit pipeline. Your task: stand up the parallel branch of the coordinator and orchestrate the full flow end-to-end.

#### What You'll Build

The body of Coordinator.run (orchestrate _spawn_independent → _invoke_root_cause → _invoke_report → return a populated CorrectiveActionReport) and the body of _spawn_independent (parallel asyncio.gather with scoped per-subagent payloads and partial-failure handling). The helper methods _invoke_root_cause, _invoke_report, and build_root_cause_payload are already provided.

#### Requirements

- Classifier and supplier subagents run concurrently, not sequentially. A 300ms-per-subagent timing test must complete in under 450ms.
- Classifier receives a payload whose only key is description. Supplier receives a payload whose only key is component_ids. Neither receives defect_id, line, shift, or any other field.
- If the supplier subagent raises, the pipeline continues with supplier_findings=None; a marker like "supplier_data: RuntimeError: <message>" is appended to partial_failures; the root cause and report subagents still run; the report agent sees the marker in its payload.
- If the classifier subagent raises, the pipeline aborts (re-raise).
- Coordinator.run returns a CorrectiveActionReport whose corrective_actions comes from the report subagent and whose partial_failures list is whatever you accumulated.

#### How This Exercises Spawning Parallel Subagents with Per-Subagent Scoped Context

The _spawn_independent body IS the parallel scoped-context construct. Wiring it through Coordinator.run proves you understand that the rest of the pipeline still works correctly when one independent branch downgrades gracefully.

#### Resources

- Starter code: Build a Hub-and-Spoke Multi-Agent System/02-parallel-spawn/starter/
- asyncio.gather documentation, especially the return_exceptions parameter.

#### Verify

```bash
.venv/bin/pytest tests/test_parallel_spawn.py -x
.venv/bin/pytest tests/ -x
```

22 tests total (12 from Exercise 1 + 10 from Exercise 2) should pass.

#### Troubleshooting

- **test_parallel_elapsed_less_than_sequential_sum flakes on CI**: the test uses a 450ms threshold for two 300ms parallel tasks. On a heavily loaded CI runner you can see flakes at this ratio. The fix is not to tighten the threshold; the fix is to make sure the threshold has slack. If you're seeing flakes locally, your two awaits are running sequentially, not in parallel; check that both subagent calls are inside a single asyncio.gather.
- **test_supplier_failure_records_marker_and_pipeline_continues fails with a propagating exception**: you almost certainly omitted `return_exceptions=True` from the gather call. Without that flag, an exception in one branch cancels the sibling task and propagates out, and your partial-failure branch never gets to run.
- **test_classifier_receives_only_description fails**: your classifier payload has extra keys. The scope rule is strict: exactly one key, description, and only that. If you passed report.model_dump() to the classifier "to be safe," strip it down.

#### Stretch Challenges (Optional)

- Add a third parallel branch (e.g., a hypothetical process_history subagent that takes `{"line": report.line, "shift": report.shift}`). Confirm asyncio.gather extends naturally and your partial-failure handling still works.
- Instrument _spawn_independent to log the wall-clock duration of each branch, then verify the timing test still passes.

---

### Solution: Spawn Subagents in Parallel with Scoped Context

#### Video Transcript

In this exercise, we turn the coordinator into a real pipeline: run the defect classifier and the supplier data subagent concurrently, give each only the fields its scope requires, and tolerate a partial failure without bringing the whole run down.

A lot of the starter is already done for us. The coordinator is the hub. Subagents never call each other; every handoff is mediated here. The helpers and the _expect validator are all provided. Our job is just the two tasks. Our first task is in run, which returns an empty report today. Our second is _spawn_independent, which raises NotImplementedError. That's where the parallel spawn lives.

Let's take run first, because it reads like the table of contents for everything else. The orchestration is just four steps in order: track partial failures in a list, spawn the independent pair, send their outputs to root cause, and that hypothesis to the report agent, then assemble the final report. It's the same partial_failures list throughout. Any marker a failed subagent records travels into the final report. And refinement_rounds is a deliberate stub at zero — the refinement loop arrives in a later exercise.

For now, let's build the parallel spawn. The _spawn_independent method is the heart of this exercise. Three ideas pack into one short method: parallelism, scoped context, and partial-failure policy.

First, the parallel call. Both runner calls sit inside one asyncio.gather. The event loop awaits them together. The wall-clock cost is roughly the slower of the two, not the sum. Two separate await lines would run sequentially instead. A single gather is what makes it parallel.

Second, scoped context. The classifier gets exactly one key: description. The supplier agent gets exactly one key: component_ids. We never pass the full defect report to either. That keeps each subagent's context tight and stops it from drifting into another's job — a boundary enforced by what we hand it, not by hoping it behaves.

Third, `return_exceptions=True`, which we will come back to. Also, the failure policies on the two branches are deliberately different. A classifier failure is fatal: without a defect type, the rest of the pipeline has nothing to reason about. A supplier failure is survivable: root cause can still proceed without sourcing data.

Here's where `return_exceptions=True` pays off. With that flag, an exception from one branch comes back as a value in the results list, instead of canceling its sibling. If the supplier call blows up, the classifier still completes. Leave the flag off, and the first failure cancels the other task, and this whole partial-failure branch never runs.

The classifier branch: an exception means we re-raise, fatal. Otherwise _expect validates a real DefectClassification. The supplier branch is the graceful one. On failure, we append a marker to partial_failures and set supplier_findings to None. The None and the marker both flow downstream to the report agent, so the final report can flag the missing sourcing input. Two branches, two policies, one method.

Let's test this now. All 10 pass. They cover our three ideas: that the two calls overlap on the clock, and the run is faster than running them one after another; that each subagent receives only its one scoped field and never the defect ID or the shift; and that a supplier failure records a marker and lets the pipeline keep going.

Now, let me make sure we did not break the previous exercise. All 22 passed — the 10 new parallel tests plus the 12 from Exercise 1. All green. The new work slots in cleanly.

Let's review what we have built so far. _spawn_independent holds all three concerns in one place: parallel awaiting through a single gather, per-subagent scoped payloads, and a failure policy that re-raises the fatal case and downgrades the survivable one. That's the shape of safe fan-out, and keeping it in one method means every future change to parallelism or scoping lands in one spot.

Next, we make the handoffs stricter, validating each payload against its schema before it crosses the boundary.

#### Step-by-Step Solution

##### Coordinator.run: orchestrate the four-subagent pipeline

Coordinator.run is now a real pipeline. It tracks partial_failures in a list, spawns the classifier and supplier in parallel, hands their outputs to the root cause helper, hands that hypothesis to the report helper, and assembles a populated CorrectiveActionReport.

```python
async def run(self, report: DefectReport) -> CorrectiveActionReport:
    partial_failures: list[str] = []

    classification, supplier_findings = await self._spawn_independent(report, partial_failures)
    hypothesis = await self._invoke_root_cause(classification, supplier_findings)
    subagent_report = await self._invoke_report(
        report.defect_id, hypothesis, partial_failures
    )

    return CorrectiveActionReport(
        defect_id=report.defect_id,
        corrective_actions=list(subagent_report.corrective_actions),
        coverage_gap=subagent_report.coverage_gap,
        refinement_rounds=0,
        partial_failures=partial_failures,
    )
```

`refinement_rounds=0` is a stub for now; Exercise 4 makes it dynamic.

##### _spawn_independent: parallel with scoped payloads and partial failure

The interesting code lives here. Three patterns combine:

```python
async def _spawn_independent(
    self, report: DefectReport, partial_failures: list[str]
) -> tuple[DefectClassification, SupplierFindings | None]:
    results = await asyncio.gather(
        self._runner.run(DEFECT_CLASSIFIER, {"description": report.description}),
        self._runner.run(SUPPLIER_DATA, {"component_ids": list(report.component_ids)}),
        return_exceptions=True,
    )
    classifier_result, supplier_result = results

    if isinstance(classifier_result, BaseException):
        raise classifier_result
    classification = _expect(classifier_result, DefectClassification)

    supplier_findings: SupplierFindings | None
    if isinstance(supplier_result, BaseException):
        partial_failures.append(
            f"supplier_data: {type(supplier_result).__name__}: {supplier_result}"
        )
        supplier_findings = None
    else:
        supplier_findings = _expect(supplier_result, SupplierFindings)

    return classification, supplier_findings
```

The three patterns are:

- **Parallel via single gather.** Both runner calls are inside one asyncio.gather, so the event loop awaits them together. The wall-clock cost is roughly max(t_classifier, t_supplier), not the sum.
- **Scoped payloads.** The classifier dict has exactly one key, and so does the supplier dict. The full DefectReport is never passed wholesale. That keeps each subagent's context window tight and prevents one subagent from drifting into another's scope.
- **`return_exceptions=True` plus per-branch policy.** With this flag, an exception from one branch becomes a value in the results list instead of canceling the sibling. The classifier-failure branch re-raises (fatal), and the supplier-failure branch downgrades to None and records a marker (graceful). The marker is later forwarded to the report agent through _invoke_report, so the supervisor's report can mention the missing input.

#### Solution Code

Compare your work to the full solution in Build a Hub-and-Spoke Multi-Agent System/02-parallel-spawn/solution/.

> **Start Workspace**
>
> Workspaces will shut down after 30 minutes of inactivity. Any running processes will be stopped.
>
> Workspaces may take up to 5 minutes to start.

#### How the Solution Demonstrates Spawning Parallel Subagents with Per-Subagent Scoped Context

The _spawn_independent method holds all three concerns in one place: parallel awaiting, per-subagent scoped payloads, and partial-failure handling. The tests prove each concern independently. test_classifier_and_supplier_overlap_in_time proves parallelism via wall-clock overlap; test_classifier_receives_only_description proves scoping via payload inspection; test_supplier_failure_records_marker_and_pipeline_continues proves graceful degradation via simulated failure. Together they're the answer to "what does it mean for two subagents to run in parallel with scoped context?" written as executable tests.

#### Common Mistakes to Avoid (Optional)

- **Sequential await masquerading as parallel.** Two `await self._runner.run(...)` statements back-to-back are sequential. The only thing that runs them in parallel is a single asyncio.gather (or equivalent) wrapping both coroutines.
- **Passing the full DefectReport to each subagent "to be safe".** Doing this leaks scope and makes later reasoning about partial failure harder. The defect classifier should fail the same way whether or not the supplier is alive, and that's only true if it doesn't see the components in the first place.
- **Forgetting `return_exceptions=True`.** Without it, the first failing branch cancels the sibling task and the partial-failure code path never runs.

---

### Pydantic-Validated Handoffs Between Agents

This demo shows how to use Pydantic at two complementary points in a multi-agent pipeline: once on the way INTO a subagent, to validate the structure of the payload before it crosses the boundary, and once on the way OUT, via a model validator that enforces semantic rules the schema alone can't express.

#### Key takeaways

- Subagent boundaries are typed payloads, not free text. Validate structure on the way in with `Schema.model_validate(payload)`; this raises pydantic.ValidationError on the boundary instead of letting bad data propagate.
- A `model_validator(mode="after")` enforces semantic rules the schema alone can't express. For example: every cited evidence string must reference a known input field. The validator runs after field-level validation, sees the constructed model via self, and raises if a rule is violated.
- `model_validator(mode="after")` methods MUST return self. If you forget, the validator runs but the model isn't returned and downstream code sees subtle wrongness.
- When the model accepts ANY string the LLM might emit as a citation, use a permissive substring-match allowlist rather than strict equality. The model returns evidence like "defect_type=SOLDER-BRIDGE", not "defect_type".

#### A representative snippet

```python
from pydantic import BaseModel, Field, model_validator

_ALLOWED_REFERENCES = frozenset({"page_url", "page_title", "links"})


class Summary(BaseModel):
    text: str
    cited_references: list[str] = Field(min_length=1)

    @model_validator(mode="after")
    def _citations_must_reference_known_fields(self) -> "Summary":
        for ref in self.cited_references:
            if not any(field in ref for field in _ALLOWED_REFERENCES):
                raise ValueError(f"citation '{ref}' references no known input field")
        return self  # do not forget this line
```

Notice the `return self` at the end. Notice also that the check uses `field in ref` (substring) rather than `ref == field` (equality), because the model returns citations like "links[0]=https://..." not "links".

#### What to watch for in Exercise 3

You'll add the validation in two places. In coordinator.py:build_root_cause_payload, call `DefectClassification.model_validate(defect_classification)` and (when supplier findings is not None) `SupplierFindings.model_validate(supplier_findings)` before forwarding. In models.py:RootCauseHypothesis, add a `model_validator(mode="after")` that rejects cited evidence strings not referencing a known input field, and a _ALLOWED_EVIDENCE_FIELDS frozenset that includes top-level container names, leaf field names, and the refinement token (used in Exercise 4). The allowlist is permissive because the model emits qualified strings like "defect_type=SOLDER-BRIDGE".

---

### Exercise: Pass Structured Outputs Between Agents with Pydantic Handoff

Picking up from Exercise 2: the coordinator now spawns the classifier and supplier in parallel and threads their outputs through to the report agent. But build_root_cause_payload just forwards dicts without validating them, and RootCauseHypothesis accepts any cited evidence string. In this exercise you tighten the boundaries so structurally bad payloads fail loudly and semantically bad evidence gets rejected.

#### What You're Learning Here

Subagent boundaries are typed payloads, not free text. Pydantic does two complementary jobs at those boundaries. On the way IN, `Schema.model_validate(payload)` validates structure and raises pydantic.ValidationError if a field is missing or wrong. On the way OUT, a `model_validator(mode="after")` enforces semantic rules that can't be expressed at the field level. For BrightCircuit, the structure check goes on build_root_cause_payload (both inputs must conform to their schemas before the call), and the semantic check goes on RootCauseHypothesis (every cited evidence string must reference a known input field). Your anchor example: a learner who omits the field check ships a coordinator that silently swallows malformed supplier data; a learner who omits the model validator ships a coordinator whose root cause agent invents fields out of thin air.

A subtle point on the allowlist: the model returns evidence like "defect_type=SOLDER-BRIDGE" and "component_records[0].supplier=Maple Components", not bare field names. The allowlist check is a substring match, not an equality match, because the model's responses include qualifiers and array indices that strict equality would reject.

You just saw the pattern in isolation in the preceding demo. Here you'll apply it to the project: add the model_validate calls to build_root_cause_payload and add the _evidence_must_reference_known_fields validator (and its allowlist) to RootCauseHypothesis.

#### Now Apply It to the Coordinator Handoff

Same BrightCircuit pipeline. Your task: add structural validation to build_root_cause_payload and a semantic model validator to RootCauseHypothesis.

#### What You'll Build

_ALLOWED_EVIDENCE_FIELDS (a frozenset of allowed citation tokens) and _evidence_must_reference_known_fields (a `model_validator(mode="after")` on RootCauseHypothesis) in manufacturing_qc/models.py; plus the model_validate calls inside build_root_cause_payload in manufacturing_qc/coordinator.py.

#### Requirements

- build_root_cause_payload raises pydantic.ValidationError if defect_classification doesn't validate against the DefectClassification schema.
- build_root_cause_payload raises pydantic.ValidationError if supplier_findings is not None and doesn't validate against the SupplierFindings schema.
- build_root_cause_payload accepts a None supplier_findings (legitimate state on supplier-subagent partial failure).
- RootCauseHypothesis rejects any cited_evidence entry that contains none of the allowed tokens as a substring; the error message must include the substring "does not reference".
- The allowlist includes the top-level container names ("defect_classification", "supplier_findings"), the DefectClassification leaf fields, the SupplierFindings leaf fields, the nested ComponentRecord leaf fields, and the "refinement" token (used by Exercise 4).
- The model validator returns self.

#### How This Exercises Passing Structured Pydantic Outputs Between Agents with Validated Handoff

The build_root_cause_payload validation IS the inbound boundary check; the RootCauseHypothesis model validator IS the outbound semantic check. Both run before any subagent output reaches downstream code, so when a check fails you know exactly which boundary failed and what was wrong with the data.

#### Resources

- Starter code: Build a Hub-and-Spoke Multi-Agent System/03-structured-handoff/starter/
- Pydantic v2 model_validator documentation.

#### Verify

```bash
.venv/bin/pytest tests/test_structured_handoff.py -x
.venv/bin/pytest tests/ -x
```

33 tests total (12 + 10 + 11) should pass.

#### Troubleshooting

- **test_root_cause_rejects_evidence_that_does_not_reference_input_fields fails**: either you forgot to return self from the model validator, or your check uses equality instead of substring. The validator must check whether ANY allowed token appears as a substring inside the evidence string.
- **test_root_cause_accepts_evidence_that_references_classification_fields fails on a valid string like "defect_type=SOLDER-BRIDGE"**: your allowlist doesn't include "defect_type" as a bare token, OR your check is using equality. Both produce the same false-rejection symptom.
- **test_build_root_cause_payload_rejects_malformed_classification doesn't see a ValidationError**: your build_root_cause_payload is still the passthrough version. Add `DefectClassification.model_validate(defect_classification)` as the first statement.

#### Stretch Challenges (Optional)

- Replace the substring-based _evidence_must_reference_known_fields validator with a structured citation type (e.g., a Citation dataclass with field_path: str and value: str) and adjust Cause.cited_evidence to be list[Citation]. Discuss what changes in the root cause subagent's prompt to make this work in live runs.
- Add a `model_validator(mode="after")` on SubagentReport that requires every corrective_actions entry to start with an imperative verb.

---

### Solution: Pass Structured Outputs Between Agents with Pydantic Handoff

#### Video Transcript

In this exercise, we tighten the boundaries between our subagents. Right now, outputs flow from one agent to the next, but nothing checks that what crosses is well-formed. We will add two enforcement points: a structural check on the input to the root cause subagent, and a semantic check on its output. A bad handoff fails loudly at the boundary that broke it, not three steps downstream as a confused report.

This is the starter. The Pydantic models that cross every subagent boundary already live here. What's missing is the contract on the most rule-rich one. Three tasks across two files: an allowlist and a validator in the models file, and two validation calls in the coordinator.

Our first task is the allowlist. The root cause subagent ranks causes, and every cause cites evidence. We want a rule: each piece of cited evidence must point at a real field from the input we handed it. We need the set of field names that count as known. Inside this, we have two top-level container names, the leaf fields from the classification, the supplier findings, and the component record nested one level deeper, plus one extra token, "refinement," which a later exercise uses on re-investigation.

The design choice that matters most: this is a permissive allowlist. A live model returns evidence like "defect_type=SOLDER-BRIDGE" or "component_records[0].supplier=Maple Components." Exact equality against bare names would reject every one. We match these tokens as substrings.

Our next task is the validator that uses that allowlist. We want it to run automatically every time a RootCauseHypothesis is built. The moment the subagent returns one with bad evidence, construction fails. Pydantic gives us that with a model validator in "after" mode. After mode runs once after every field is validated and sees the fully built model through self.

We walk every ranked cause and every evidence string on it. The check is `any(field in evidence)`. The string passes if it contains at least one allowed token. If it contains none, we raise a ValueError naming the index of the offending cause, so a failing run points straight at the bad one.

One detail to watch: the trailing `return self`. An after-mode validator has to return the model. Forget it, and Pydantic silently does the wrong thing — the check appears to run, but doesn't surface. So always return self.

Our next task is in the coordinator. That validator guarded the output of the root cause subagent. This guards its input. build_root_cause_payload takes the classification and supplier findings as plain dictionaries and packs them for the call. Right now it packs them blindly. We want to validate them against their schemas first.

Two lines. We call model_validate on the incoming classification dictionary, and on the supplier findings too if they are present. The None check matters: a missing supplier result is a legitimate state when the supplier subagent partially fails, so we skip rather than crash. Now, if the classifier returns a malformed dictionary — a bad severity or a missing field — this raises a pydantic.ValidationError right here, before the root cause subagent runs.

That's the pattern for the whole pipeline: a structural check at the inbound boundary with model_validate, plus a semantic model validator on the output when it has cross-field rules. Add a fifth subagent later, and you follow the exact same shape.

Both enforcement points are written now. Let's test them. Eleven passed. They cover the inbound guard, so the payload builder accepts valid dictionaries, skips a None supplier result, and raises on a malformed classification or supplier dictionary. They cover the output rules, so an empty cause list or a bad confidence value is rejected. And they cover the evidence rule from both sides: the bare-token form and the nested component_records form both pass the substring check, while evidence that names no known field is refused.

The pipeline now has two enforcement points working together: model_validate at every inbound boundary, and a model validator on the output that has real rules to enforce. That's what it means for two agents to hand off structured outputs — the contract written as code, machine-checked.

One thing to remember: the subagent's prompt lists these same allowed tokens, so the prompt and the allowlist are a coupled pair. Edit both together.

Next up, we close the loop: the coordinator re-investigates when coverage is thin. See you there.

#### Step-by-Step Solution

##### 1. _ALLOWED_EVIDENCE_FIELDS (models.py)

The allowlist is intentionally broad. It includes the two top-level container names, the leaf fields from DefectClassification, the leaf fields from SupplierFindings, the leaf fields from the nested ComponentRecord, and the "refinement" token (which Exercise 4 will use when the coordinator re-investigates).

```python
_ALLOWED_EVIDENCE_FIELDS = frozenset(
    {
        "defect_classification",
        "supplier_findings",
        "defect_type",
        "severity",
        "description_summary",
        "component_records",
        "supplier_incident_summary",
        "component_id",
        "supplier",
        "lot_id",
        "received_at",
        "prior_incidents",
        "refinement",
    }
)
```

This shape demonstrates "permissive allowlist over strict allowlist". The model returns evidence like "defect_type=SOLDER-BRIDGE" and "component_records[0].supplier=Maple Components". A strict equality check would reject every one of those. Substring matching against the bare token list is the contract that survives live runs.

##### 2. _evidence_must_reference_known_fields (models.py)

```python
class RootCauseHypothesis(BaseModel):
    model_config = ConfigDict(frozen=True)

    ranked_causes: list[Cause] = Field(min_length=1)

    @model_validator(mode="after")
    def _evidence_must_reference_known_fields(self) -> "RootCauseHypothesis":
        for i, cause in enumerate(self.ranked_causes):
            for evidence in cause.cited_evidence:
                if not any(field in evidence for field in _ALLOWED_EVIDENCE_FIELDS):
                    raise ValueError(
                        f"ranked_causes[{i}].cited_evidence entry "
                        f"'{evidence}' does not reference any known "
                        f"DefectClassification or SupplierFindings field"
                    )
        return self
```

The validator runs once after field-level validation, sees the constructed model via self, and iterates. Each evidence string must contain at least one allowed token as a substring. The error message includes the index i so a failing live run points directly at the offending cause.

The trailing `return self` is required. Without it, Pydantic's `mode="after"` validator silently does the wrong thing.

##### 3. build_root_cause_payload (coordinator.py)

```python
def build_root_cause_payload(
    defect_classification: Mapping[str, object],
    supplier_findings: Mapping[str, object] | None,
) -> dict[str, object]:
    DefectClassification.model_validate(defect_classification)
    if supplier_findings is not None:
        SupplierFindings.model_validate(supplier_findings)
    return {
        "defect_classification": dict(defect_classification),
        "supplier_findings": (
            dict(supplier_findings) if supplier_findings is not None else None
        ),
    }
```

Two lines added. Now if the classifier subagent ever returns a malformed dict (wrong severity value, missing field), this raises a pydantic.ValidationError before the root cause subagent runs, and the failure points at the actual boundary that broke instead of surfacing as a confused root cause output downstream.

#### Solution Code

Compare your work to the full solution in Build a Hub-and-Spoke Multi-Agent System/03-structured-handoff/solution/.

#### How the Solution Demonstrates Passing Structured Pydantic Outputs Between Agents with Validated Handoff

The pipeline now has two enforcement points working together: a structural check at every inbound boundary (the model_validate calls) and a semantic check on the most rule-rich output (the RootCauseHypothesis model validator). Together they're the answer to "what does it mean for two agents to hand off structured outputs?" written as machine-enforced contracts. A learner could now add a fifth subagent and follow the same shape: define a Pydantic model for its output, call `Model.model_validate(...)` at the call site, and add a `model_validator(mode="after")` if the output has cross-field rules.

#### Common Mistakes to Avoid (Optional)

- **Strict equality on cited evidence.** Live models return strings like "defect_type=SOLDER-BRIDGE", "component_records[0].supplier=Maple Components", and even "supplier_findings (no prior incidents)". Strict equality against the bare field names rejects every one of those. Use substring containment against a permissive allowlist (the test suite uses both forms to keep you honest).
- **The prompt and the validator drifting apart.** The root cause subagent's system prompt explicitly lists the allowed tokens, and the model validator checks for those same tokens. If you add a payload field later (say, a per-shift operator ID) and update the prompt without updating _ALLOWED_EVIDENCE_FIELDS, the live test will occasionally fail in surprising ways: the model cites the new field but the validator rejects it. The prompt and the validator are a coupled pair. Edit them together.

---

*Build a Hub-and-Spoke Multi-Agent System - Solution: Pass Structured Outputs Between Agents with Pydantic Handoff*

---

### Bounded Iterative Refinement Loops

This demo shows the three ideas that make a refinement loop safe and useful: a quality signal from one agent that the coordinator trusts, a re-investigation directive that focuses the next call, and a hard cap that prevents runaway recursion.

#### Key takeaways

- Refinement is "detect, re-investigate, cap". The coordinator trusts a downstream agent's quality signal (here, coverage_gap), builds a targeted re-investigation directive, and stops at a hard cap so no run recurses indefinitely.
- The refinement directive should be focused. "Re-investigate: <what's missing>. Prior hypothesis: <summary>" is enough; the model already has its prior context from the structured input.
- The cap must be a constructor argument with a sensible default (1 is a reasonable default). Making the cap configurable lets a learner experiment with deeper loops without changing the framework code.
- Record how many rounds actually ran in the final output (refinement_rounds: int). Reviewers, dashboards, and reproducibility checks all care.

#### A representative snippet

```python
class Coordinator:
    def __init__(self, runner, max_rounds: int = 1):
        if max_rounds < 0:
            raise ValueError("max_rounds must be >= 0")
        self._max_rounds = max_rounds
        # ...

    async def run(self, doc):
        summary = await self._summarize(doc)
        review = await self._review(summary)

        rounds = 0
        while review.feedback is not None and rounds < self._max_rounds:
            rounds += 1
            summary = await self._summarize(doc, refinement=f"Address: {review.feedback}")
            review = await self._review(summary)

        return FinalSummary(text=summary.text, refinement_rounds=rounds)
```

Notice three things: the while loop has both a content condition (feedback is not None) and a counter condition (rounds < self._max_rounds); the re-investigation is a string passed into the summarizer's payload, not a special API; the final output records refinement_rounds so you can see at a glance whether refinement was needed.

#### What to watch for in Exercise 4

For BrightCircuit, the report agent's coverage_gap field IS the quality signal: if it's non-null, the report agent has flagged a dimension a supervisor would need (e.g., "hypothesis ignores possible PCB warpage"). The coordinator builds "Re-investigate: <gap>. Prior hypothesis: <summary of prior ranked_causes>" and re-invokes the root cause subagent with the refinement string added to its payload. The cap is max_refinements=1 by default; the test suite exercises 0, 1, and 2 to prove the cap is real.

---

### Exercise: Add a Bounded Iterative Refinement Loop

Picking up from Exercise 3: the coordinator runs parallel classifier and supplier subagents, validates inputs with Pydantic at the root cause boundary, and produces a corrective-action report. But thin root-cause hypotheses still ship without a second look. In this exercise you add the refinement loop that catches them, capped so a stubborn coverage-gap signal can't recurse forever.

#### What You're Learning Here

A bounded refinement loop is three pieces working together: a trusted quality signal from one agent, a focused re-investigation directive the coordinator constructs, and a hard cap that stops the loop. For BrightCircuit, the signal is the report agent's coverage_gap field. When it's non-null, the report agent has flagged a dimension the supervisor would need. The coordinator builds a targeted directive ("Re-investigate: <gap>. Prior hypothesis: <summary>") and re-invokes the root cause subagent with the refinement string added to its payload. The cap (`max_refinements: int = 1` by default) is a constructor argument so it's both safe by default and configurable for experimentation. Your anchor example: a coordinator that always re-investigates when the signal fires, that always stops at the cap, and that always reports how many rounds actually ran via CorrectiveActionReport.refinement_rounds.

You just saw the pattern in isolation in the preceding demo. Here you'll apply it to the project: extend Coordinator.__init__ to accept the cap, extend Coordinator.run with the while-loop, extend _invoke_root_cause to accept a refinement string, and implement _build_refinement_query.

#### Now Apply It to the Coordinator's Refinement Behavior

Same BrightCircuit pipeline. Your task: add the refinement loop, the cap, and the bookkeeping.

#### What You'll Build

A `max_refinements: int = 1` parameter on Coordinator.__init__ (with non-negative validation), a refinement while-loop inside Coordinator.run, an optional refinement parameter on _invoke_root_cause, the _build_refinement_query function, and a refinement_rounds counter that lands on the returned CorrectiveActionReport.

#### Requirements

- `Coordinator(runner=..., max_refinements=N)` with N < 0 raises ValueError.
- When the report agent's coverage_gap is None on the first pass, no refinement happens and refinement_rounds=0.
- When the report agent flags a gap, the coordinator builds a refinement query of the form "Re-investigate: <gap>. Prior hypothesis: <summary>" and re-invokes _invoke_root_cause with refinement=<that string>.
- The refinement loop stops at max_refinements. With max_refinements=1 and an always-gapping fake, the root cause subagent is called exactly twice. With max_refinements=2, exactly three times. With max_refinements=0, exactly once.
- _invoke_root_cause adds the refinement key to its payload only when the refinement parameter is non-None.
- The live test against the real Anthropic API (pytest tests/ -m live) produces a CorrectiveActionReport whose corrective_actions list is non-empty and whose coverage_gap is None after refinement.

#### How This Exercises Implementing a Bounded Iterative Refinement Loop with Coverage-Gap Detection

The refinement while-loop IS the coverage-gap-driven refinement. The cap, the focused directive, and the refinement_rounds bookkeeping are the three guard rails that keep the loop safe and observable.

#### Resources

- Starter code: Build a Hub-and-Spoke Multi-Agent System/04-refinement-loop/starter/
- Existing _invoke_root_cause signature (you'll add a keyword-only `refinement: str | None = None` parameter).

#### Verify

```bash
.venv/bin/pytest tests/test_refinement_loop.py -x
.venv/bin/pytest tests/ -x
# Optional, requires ANTHROPIC_API_KEY:
.venv/bin/pytest tests/ -m live
```

42 unit tests total (12 + 10 + 11 + 9) should pass.

#### Troubleshooting

- **test_max_refinements_one_caps_root_cause_at_two_calls fails with more than two root-cause calls**: your counter or your loop condition is off-by-one, or you're incrementing in the wrong place. The pattern is: increment FIRST, then call.
- **test_refinement_rounds_one_after_gap_resolved fails with refinement_rounds=0**: the CorrectiveActionReport you're returning is hardcoded to refinement_rounds=0 (the Exercise 3 default). Replace that literal with the counter you maintained in the loop.
- **test_refinement_query_passed_to_root_cause_on_gap fails because the second root-cause call has no "refinement" key**: your _invoke_root_cause is ignoring the refinement parameter. Add `if refinement is not None: payload["refinement"] = refinement` AFTER building the payload, BEFORE calling the runner.

#### Stretch Challenges (Optional)

- Add a --max-refinements flag to the CLI in manufacturing_qc/__main__.py so a learner can experiment with deeper loops from the command line.
- Add an "early termination on no progress" signal: if the same coverage_gap string appears two rounds in a row, stop refinement and surface the deadlock rather than spending another call. Discuss the trade-off with the simple counter cap.
- Add a `refinement_history: list[str]` field to CorrectiveActionReport that records each refinement directive that fired, so a reviewer can see exactly what the coordinator pushed back on.

---

### Solution: Add a Bounded Iterative Refinement Loop

#### Video Transcript

Now our coordinator spawns the subagents, hands off typed outputs, and the report agent can flag a coverage gap when a hypothesis is too thin.

Here's the objective for this exercise. When the gap shows up, we let the coordinator push back, re-investigate through the root cause subagent, and do it a bounded number of times. The system can never loop forever. That's the whole idea of a refinement loop: one agent gets to say "that's not good enough" without giving the system permission to never terminate.

Four edits, all in this one file. Let's build it.

Our first task, and the safety rail goes in before anything else. The constructor takes a max_refinements cap, defaulting to one. Most defects need zero refinement, a few need exactly one, so one is a sensible default. And we reject a negative cap right here: a misconfiguration fails loudly at construction instead of silently doing nothing. That's it — a cap you can configure, validated up front, stored on self.

Our second task: the root cause subagent already knows how to read a re-investigation directive; we just have to deliver one. _invoke_root_cause gets an optional refinement string. When it's present, we add it to the payload under the key "refinement," and the subagent's system prompt already watches for exactly that token. When it's absent, the call looks exactly like the first-pass call. One method serves both rounds. Notice, it's just one `if`. The default is None, so the first call carries no refinement field at all, and only the re-investigation rounds add it.

Third task: the helper that writes the directive. The string has to do two things: name exactly what's missing, and remind the model what it already concluded, so it pushes harder instead of starting over. We take the gap text, then summarize the prior hypothesis as a numbered list, each ranked cause with its confidence. The model already holds the structured input from round 1. This string just tells it where to dig. Let me add this. A gap like "hypothesis ignores possible PCB warpage" becomes "Re-investigate: hypothesis ignores possible PCB warpage. Prior hypothesis: 1) reflow underheat (medium)." Focused, and no extra context piled on.

Our last task, and it's the one everything else was building toward. The first root cause and report calls already run above. Now, while the report still has a coverage gap and we haven't hit the cap, refine. Three details make this correct. Let me add this.

Detail 1: we increment first, then call. With max_refinements of one, that's exactly one extra root cause call — two total, never three.

Detail 2: both conditions have to hold to keep going, so either a clean report or hitting the cap exits the loop. And whichever it is, the final coverage gap lands on the returned report, so a reader can see whether refinement actually resolved the gap or just ran out of budget.

Detail 3: refinement_rounds is now the live counter, not the zero placeholder from before. The work is visible in the output.

Let's test the refinement loop. All ten tests have passed. This confirms the first root cause call carries no refinement field and the second one does; that the cap holds, so a max of one gives two calls, two gives three, and zero skips refinement entirely; that a negative cap is rejected at construction; and that the refinement_rounds counter reads zero, one, or pins at the cap, exactly as the gap resolves or persists.

Let's run the full suite. All tests have passed, so the multi-agent system is now complete.

Let's go ahead and perform one real run against the API on Opus. Here you can see the pipeline classifies it, pulls the supplier lot, finds the root cause, and writes the plan. Look at the refinement rounds on the result. That is the system's own bookkeeping. Here it reads zero, so the first pass was clean. If the report agent had flagged a thin hypothesis, you would watch this number climb as the coordinator re-investigated, capped so it can never run away. The tests we just ran prove that loop fires and stops exactly on cue. This run proves the whole pipeline is real.

#### Step-by-Step Solution

##### 1. The cap on the constructor

```python
def __init__(self, runner: SubagentRunner, max_refinements: int = 1) -> None:
    if max_refinements < 0:
        raise ValueError("max_refinements must be >= 0")
    self._runner = runner
    self._max_refinements = max_refinements
```

`max_refinements: int = 1` is a sensible default. Most defects need zero refinement; a few need exactly one. Higher caps are available for experimentation; the constructor rejects negative values up front so misconfiguration fails loudly.

##### 2. _invoke_root_cause accepts a refinement directive

```python
async def _invoke_root_cause(
    self,
    classification: DefectClassification,
    supplier_findings: SupplierFindings | None,
    refinement: str | None = None,
) -> RootCauseHypothesis:
    payload = build_root_cause_payload(
        classification.model_dump(),
        supplier_findings.model_dump() if supplier_findings is not None else None,
    )
    if refinement is not None:
        payload["refinement"] = refinement
    result = await self._runner.run(ROOT_CAUSE, payload)
    return _expect(result, RootCauseHypothesis)
```

The refinement string flows into the payload under the key "refinement". The root cause subagent's system prompt already mentions that token, so the model knows what to do when it's present. (Recall from Exercise 3 that "refinement" is in _ALLOWED_EVIDENCE_FIELDS so the model is permitted to cite it as evidence in its re-investigation.)

##### 3. _build_refinement_query

```python
def _build_refinement_query(gap: str, prior: RootCauseHypothesis) -> str:
    summary = "; ".join(
        f"{i + 1}) {c.text} ({c.confidence})" for i, c in enumerate(prior.ranked_causes)
    )
    return f"Re-investigate: {gap}. Prior hypothesis: {summary}"
```

The directive is focused: it names exactly what's missing and summarizes the prior hypothesis as a numbered list with confidence levels. The model already has the structured input from the first round; the refinement string tells it where to push harder. No extra context is sent.

##### 4. The while-loop in Coordinator.run

```python
async def run(self, report: DefectReport) -> CorrectiveActionReport:
    partial_failures: list[str] = []

    classification, supplier_findings = await self._spawn_independent(report, partial_failures)

    hypothesis = await self._invoke_root_cause(classification, supplier_findings)
    subagent_report = await self._invoke_report(
        report.defect_id, hypothesis, partial_failures
    )

    refinement_rounds = 0
    while (
        subagent_report.coverage_gap is not None
        and refinement_rounds < self._max_refinements
    ):
        refinement_rounds += 1
        hypothesis = await self._invoke_root_cause(
            classification,
            supplier_findings,
            refinement=_build_refinement_query(subagent_report.coverage_gap, hypothesis),
        )
        subagent_report = await self._invoke_report(
            report.defect_id, hypothesis, partial_failures
        )

    return CorrectiveActionReport(
        defect_id=report.defect_id,
        corrective_actions=list(subagent_report.corrective_actions),
        coverage_gap=subagent_report.coverage_gap,
        refinement_rounds=refinement_rounds,
        partial_failures=partial_failures,
    )
```

Three details:

- **Increment first, then call.** That ordering keeps the cap honest: with max_refinements=1, exactly one extra root-cause call happens (root cause runs twice total). Test test_max_refinements_one_caps_root_cause_at_two_calls is the lockstep proof.
- **Both termination conditions must hold to continue.** Either a clean report (coverage_gap is None) or hitting the cap exits the loop. The final subagent_report.coverage_gap lands on the returned CorrectiveActionReport, so a learner can see in the output whether refinement resolved the gap or hit the cap with the gap still flagged.
- **refinement_rounds is the actual counter, not a literal.** Replacing the refinement_rounds=0 placeholder from Exercise 3 with the live counter is the bookkeeping that makes the loop observable in production.

##### 5. The live test

test_end_to_end_live_against_anthropic_api runs the full pipeline against the real Anthropic API using D-0001.json. It asserts the result has non-empty corrective_actions and coverage_gap is None after refinement (the report agent is given enough rope to flag a gap on the first pass and resolve it on the refinement round). The test is gated by @pytest.mark.live and ANTHROPIC_API_KEY, so it doesn't run in CI by default.

#### Solution Code

Compare your work to the full solution in Build a Hub-and-Spoke Multi-Agent System/04-refinement-loop/solution/.

#### How the Solution Demonstrates Implementing a Bounded Iterative Refinement Loop with Coverage-Gap Detection

The three pieces work together. The coverage_gap signal is the quality check (set by the report agent, trusted by the coordinator). The _build_refinement_query directive is the focused re-investigation (a string the root cause subagent reads as a re-investigation instruction). The max_refinements cap plus the refinement_rounds counter is the safety rail (the loop can't recurse indefinitely, and the bookkeeping is visible in the final output). Together they're the answer to "how do I let one agent push back on another's output without giving the system permission to never terminate?" The answer fits in five lines of while, one helper function, one constructor argument, and one integer field on the result.

#### Common Mistakes to Avoid (Optional)

- **No cap at all.** "I'll add the cap later" is the version that goes infinite in a live run. The cap is the first thing to add, not the last.
- **Counting wrong.** If max_refinements=1 produces three root-cause calls, you're either incrementing in the wrong place or using <= instead of <. Run the three count tests (_zero_skips, _one_caps_at_two_calls, _two_caps_at_three_calls) and stare at the counter until each one passes.
- **Forgetting to forward the refinement string.** A refinement loop where the second root-cause call doesn't actually carry the gap is "two calls with the same input, expecting different output." Make sure _invoke_root_cause adds "refinement" to the payload when the parameter is set, and check it in a test or with a print statement before running the live test against the real API.

---

## LESSON 5: Enforcing Agent Compliance with Deterministic Hooks

### Introduction to Enforcing Agent Compliance with Deterministic Hooks

#### Your Job

You're a platform engineer at a regional bank putting an AI agent in front of wire transfers. Compliance asks one question: how do you guarantee it never moves money before KYC clears? "We told the model not to" is not an answer a regulator accepts — they accept code that cannot do the wrong thing.

This module builds the layer that closes that gap: a compliance enforcement layer that wraps the agent in deterministic checks, blocks violations by construction, and proves with numbers that hooks beat the strongest prompt. The same pattern holds wherever an agent must not cross a line — banking, healthcare, insurance, trading.

#### What You'll Build

A Python package and CLI that wraps an Anthropic-SDK banking agent in a compliance enforcement layer for a fictional bank, Meridian Trust. A hook engine fires deterministic checks around every tool call: a PreToolUse gate that blocks money movement until KYC succeeds, a PostToolUse hook that normalizes messy tool output before the model reads it, and a PreToolUse interception hook that redirects over-threshold transfers to a human officer with a self-contained handoff. A comparison harness measures the violation rate with hooks versus prompt-only enforcement.

A note on the word "hooks." In this project you build your own hook engine in Python — a small framework of PreToolUse and PostToolUse checks that you register and run around each tool call. The names and lifecycle are modeled on Claude Code's hooks, but this is your own code, not Claude Code's built-in hook system. Same idea, different layer — here you own the layer.

#### What You'll Learn

By the end of this project module, you'll be able to:

- Enforce a compliance prerequisite programmatically in a hook engine, so it holds in code rather than depending on the model.
- Normalize heterogeneous tool output into one canonical typed representation before the model reasons over it.
- Intercept a policy-violating tool call and redirect it to an alternative workflow with a structured, transcript-free handoff.
- Decide when a requirement needs a deterministic hook versus a prompt instruction, and prove the difference with a comparison harness.

#### How the Project Unfolds

The three exercises build cumulatively; each picks up where the last left off, and Exercise 3 completes the project.

| # | Exercise | Adds |
|---|----------|------|
| 1 | Enforce a KYC Prerequisite in Code, Not the Prompt | The hook engine and the programmatic KYC gate that blocks money movement until verification clears. |
| 2 | Normalize Messy Tool Output Before the Model Reads It | The PostToolUse normalization hook for currency strings, timestamps, and status codes. |
| 3 | Intercept the Risky Transfer and Prove Hooks Beat Prompts | The interception + redirect hook, the structured handoff summary, and the comparison harness. |

#### What You'll Have at the End

- A working transaction-agent package and CLI with a reusable hook engine and three named, registered compliance hooks.
- A self-contained escalation handoff a human officer can act on without reading the chat transcript.
- A comparison harness and 50-test suite that prove deterministic enforcement blocks 100% of violations while prompt-only enforcement cannot.

#### Setup

Each exercise is a self-contained Python package with its own starter/ and solution/. The starter code is already loaded in your Vocareum workspace, so you don't need to clone anything. Set up a step's environment once from inside its starter/ directory:

```bash
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"
```

Then run the tests:

```bash
.venv/bin/pytest
```

(Plain pytest also works once the package is installed.) The Vocareum workspace already sets ANTHROPIC_API_KEY and ANTHROPIC_BASE_URL — see **Accessing and Using the Claude API Vocareum Key**. The unit tests run offline; only the optional live-integration test calls the API.

#### Resources

- Starter code for Exercise 1: Enforce Agent Compliance with Deterministic Hooks/01-kyc-gate/starter/
- Anthropic Messages API tool-use reference (the live runner drives the SDK tool-use loop).
- Pydantic v2 docs (every payload that crosses a hook boundary is a typed model).

---

### Programmatic Enforcement with a Hook Engine

What does it mean to enforce a rule with code instead of a prompt?

We build a tiny hook engine that sits between an agent's decision to call a tool and the tool actually running, and we use it to block a call deterministically.

#### The Claude Code hook you may already know, in a new place

If you've configured hooks in Claude Code, you've written PreToolUse and PostToolUse entries in settings.json: a matcher, a shell command, and an exit code or JSON decision that tells the harness to allow or block a tool call. This project implements the same architectural pattern, but in your own process, over the Anthropic SDK tool-use loop. It helps to map the two side by side, because they are the same control at different layers:

- **Where the hook fires.** Claude Code: the harness intercepts the tool call for you. SDK: your loop calls the engine between the model's tool_use block and actually invoking the tool function.
- **How a decision is expressed.** Claude Code: the hook process exits with a code or prints JSON with a permission decision. SDK: your hook returns a HookDecision value that your loop checks.
- **How a blocked call is reported back.** Claude Code: the harness feeds the block reason to the model. SDK: you append a tool_result content block carrying the reason.

Same idea, different layer. In this project you own the layer.

#### Key takeaways

- A hook is a deterministic check that runs around a tool call. It returns a decision, and the engine acts on that decision before the tool runs.
- A PreToolUse hook fires before the tool function executes. If it denies, the tool function is never called. That is what makes the guarantee hold.
- A prompt is a request to the model. A hook is a rule in your code. For a zero-tolerance requirement, you want the rule, not the request.
- Centralize enforcement in the engine. If the check lives inside one tool function, the next tool someone adds will quietly skip it.

#### A small worked example

```python
from dataclasses import dataclass

@dataclass
class HookDecision:
    allowed: bool
    reason: str = ""

def confirm_prerequisite_hook(call, state) -> HookDecision:
    if call.name == "delete_record" and not state.confirmed:
        return HookDecision(allowed=False, reason="confirm must run before delete_record")
    return HookDecision(allowed=True)

def run_pre(hooks, call, state) -> HookDecision:
    for hook in hooks:
        decision = hook(call, state)
        if not decision.allowed:
            return decision          # first non-allow wins; stop here
    return HookDecision(allowed=True)
```

Notice the engine runs the hook and short-circuits on the first deny. The tool function is not even referenced until a decision says allow. That ordering is the whole point.

#### What to watch for in Exercise 1

When you build the real KYC gate, keep the check in the engine, not in the tool. Put it in the PreToolUse hook and let the engine decide whether initiate_transfer ever runs. You'll also record the verified customer id when verify_kyc succeeds, so the gate has something to check against on the next call.

---

### Exercise: Enforce a KYC Prerequisite in Code, Not the Prompt

This is Exercise 1 of the Meridian Trust compliance project. The bootstrap scaffold provides the typed payload models, the simulated banking tools, the Anthropic SDK runner, and the stop_reason-driven agentic loop. You build the hook engine's enforcement path and the KYC gate that rides on it.

#### The Core Idea

You're enforcing a compliance prerequisite programmatically: the rule lives in your code and runs before the tool does, so it cannot be skipped. A PreToolUse hook inspects each tool call and returns a decision; the engine runs it before dispatch and calls the tool only on an allow. Anchor example: verify_kyc returns a verified customer id, the engine records it, and from then on that customer's transfers pass — until then, every money-movement call is denied.

Put the gate in the engine, not inside the tool function. A check inside initiate_transfer works today, but the day someone adds a second money-movement tool, that tool has no check and the guarantee silently breaks. Centralizing enforcement is what makes "no money moves without KYC" hold for every money tool, including ones that don't exist yet.

#### Now Apply It to the Meridian Trust KYC Gate

Meridian Trust processes wire transfers, account adjustments, and dispute resolutions through an AI agent. The regulator's rule is absolute: no money moves for a customer until KYC verification has succeeded for that customer in this session. Make that rule hold in code.

#### What You'll Build

The kyc_prerequisite_hook in transaction_agent/hooks.py and the two enforcement methods of the hook engine in transaction_agent/engine.py (run_pre and execute_tool_call). Together they block money-movement tools for an unverified customer, record the verified id when verify_kyc succeeds, and feed a structured business error back to the model on a deny.

#### Requirements

- kyc_prerequisite_hook returns a deny decision for initiate_transfer, adjust_balance, or resolve_dispute when the call's customer_id is not in state.verified_customers, and allows those tools once the verified id is recorded. It always allows verify_kyc and get_customer.
- run_pre runs the registered PreToolUse hooks in order and returns the first non-allow decision, without running later hooks.
- execute_tool_call enforces the decision in the engine: on a deny the tool function is never called and a structured business error comes back (is_error=True, error_category="business", is_retryable=False); on a successful verify_kyc the engine records the verified customer id; every decision is appended to the compliance log.

#### What This Proves

The prerequisite blocks downstream tool calls in code, proven by a test that drives the engine directly and asserts the tool function never ran.

#### Resources

- Starter code: Enforce Agent Compliance with Deterministic Hooks/01-kyc-gate/starter/
- Read transaction_agent/models.py for HookDecision, ToolCall, SessionState, and ToolResult before you start.
- The customer records in data/customers/ show which customers are KYC-verified.

#### Verify

```bash
.venv/bin/pytest tests/test_kyc_prerequisite.py
```

The decisive test asserts that a denied transfer never invokes the tool function.

#### Troubleshooting

- **A transfer is allowed even though KYC hasn't run.** Check that kyc_prerequisite_hook reads customer_id from call.input and tests membership in state.verified_customers, and that the engine calls run_pre before dispatching.
- **verify_kyc succeeds but the next transfer is still denied.** The engine must record the verified id only on a successful verify (the result has a truthy kyc_verified and a customer_id). Add it to state.verified_customers.
- **The model retries a denied call or claims success.** The denied tool_result must be a business error (is_error=True, is_retryable=False) so the model treats it as terminal.

#### Going further (optional)

- Add a second prerequisite hook (for example, an account_not_frozen gate) and confirm the engine short-circuits on whichever denies first, without touching the KYC hook.
- Extend the compliance log assertion to check the exact order of recorded decisions across a verify-then-transfer sequence.

---

### Solution: Enforce a KYC Prerequisite in Code, Not the Prompt

#### Step-by-Step Solution

##### 1. The KYC prerequisite hook

The hook is small and deterministic. If the tool moves money and the customer isn't verified yet, deny. Otherwise allow.

```python
MONEY_MOVEMENT_TOOLS = frozenset({"initiate_transfer", "adjust_balance", "resolve_dispute"})

def kyc_prerequisite_hook(call: ToolCall, state: SessionState) -> HookDecision:
    if call.name in MONEY_MOVEMENT_TOOLS:
        customer_id = call.input.get("customer_id")
        if customer_id not in state.verified_customers:
            return HookDecision.deny(
                f"KYC prerequisite not met: verify_kyc must succeed for "
                f"{customer_id} before {call.name}."
            )
    return HookDecision.allow()
```

verify_kyc and get_customer fall through to the default allow, because they don't move money. This step demonstrates a programmatic prerequisite: the condition is checked in code, not requested in a prompt.

##### 2. Running pre-hooks with short-circuit

run_pre runs each registered hook in order and stops at the first one that doesn't allow.

```python
def run_pre(self, call: ToolCall, state: SessionState) -> HookDecision:
    for hook in self._pre:
        decision = hook(call, state)
        if not decision.is_allow:
            return decision
    return HookDecision.allow()
```

Short-circuiting matters: the first deny is the decision, and later hooks don't get to override it.

##### 3. Enforcing in the engine

execute_tool_call is where enforcement happens. It records every decision, returns a business error on a deny without calling the tool, dispatches when allowed, and records the verified id on a successful verify_kyc.

```python
def execute_tool_call(self, call, state, registry) -> ToolResult:
    customer_id = call.input.get("customer_id")
    decision = self.run_pre(call, state)
    self.log.record(call.name, customer_id, decision.decision, decision.reason)

    if decision.decision is DecisionType.DENY:
        return self._business_error(call.name, decision.reason)

    if decision.decision is DecisionType.REDIRECT:
        target = decision.target or "compliance_review_queue"
        self.queues.setdefault(target, []).append(decision.payload or {})
        return self._business_error(
            call.name,
            f"{decision.reason}: transfer held for human compliance review, not executed.",
        )

    raw = registry[call.name](**call.input)
    result = self.run_post(call.name, raw, state)
    if call.name == "verify_kyc" and result.get("kyc_verified") and result.get("customer_id"):
        state.verified_customers.add(result["customer_id"])
    return ToolResult(tool_name=call.name, content=result, is_error=False)
```

The deny path returns before `registry[call.name]` is ever indexed, so the tool function cannot run. That is the line that makes the guarantee real. The redirect branch is wired now and comes alive in Exercise 3.

#### Solution Code

Compare your work to the full solution in Enforce Agent Compliance with Deterministic Hooks/01-kyc-gate/solution/.

#### What You Just Proved

A prerequisite enforced in code, not requested from a model: the gate lives in the engine, runs before dispatch, and a test confirms the tool function never executes for an unverified customer. That is the difference between a control an auditor accepts and a hope an auditor rejects — the shape of any "do X before Y is ever allowed" rule.

#### Common Mistakes to Avoid (Optional)

- **Putting the check inside the tool function.** It passes the same tests today, but it ties the guarantee to one function. Centralize it in the engine so every money-movement tool, including future ones, is covered automatically.
- **Returning a plain error string on a deny.** If the blocked result isn't marked as a non-retryable business error, the model may retry the call or report success. Use the structured business error so the model treats the block as terminal.
- **Recording the verified id unconditionally.** Only record it when verify_kyc actually succeeded. Recording on a failed verification would open the gate for an unverified customer.

---

### PostToolUse Normalization of Heterogeneous Data

An agent shouldn't reason over raw tool output, and a PostToolUse hook fixes that by canonicalizing data the moment a tool returns it, before the model's next turn.

#### Key takeaways

- A PostToolUse hook fires after the tool returns and before the model sees the result. It is the single place to canonicalize data, so downstream code and the model reason over one shape.
- Normalize by key family, not by guessing per value: monetary keys become exact money, timestamp keys become ISO-8601, status keys become labels, and unrecognized keys pass through.
- Money is always an exact Decimal, never a float. Floating point silently loses cents, and cents matter when you're moving money.
- Normalize only what is actually ambiguous. A field that's already canonical, or a value that isn't the kind you handle, should pass through untouched so the hook stays idempotent — meaning running it twice produces the same result as running it once.

#### A small worked example

```python
def normalize_field(key, value):
    if key in MONETARY_KEYS:
        return to_decimal_money(value)        # "EUR 1.234,56" -> {"amount": "1234.56", ...}
    if key in TIMESTAMP_KEYS:
        return to_iso_8601(value)             # 1715212800 -> "2024-05-09T00:00:00+00:00"
    if key in STATUS_KEYS:
        return to_label(value)                # 1 -> "active"
    return value                              # unrecognized -> unchanged
```

The router is deliberately boring: one branch per family, a default that leaves data alone. The interesting work is inside the per-family converters, where the format edge cases live.

#### What to watch for in Exercise 2

Two edge cases will bite a naive version, and the starter flags both with a `# TODO:` at the exact spot:

- **Currency separators are locale-dependent.** "$1,234.56" uses the comma for thousands; "EUR 1.234,56" uses the comma for the decimal. A blanket `replace(",", "")` corrupts the European amount. The rule that handles both: the separator that appears last is the decimal.
- **The same key can hold different kinds of value.** get_customer returns a numeric status (1, 2, 3), but initiate_transfer returns `status: "executed"`. Normalize only numeric codes and let strings pass through, or the hook will crash on the transfer result.

---

### Exercise: Normalize Messy Tool Output Before the Model Reads It

Picking up from Exercise 1: your hook engine and KYC gate are in place, and money cannot move without verification. This exercise adds the PostToolUse side of the engine so the model only ever reads clean, canonical data.

#### The Core Idea

You're canonicalizing heterogeneous tool output in a PostToolUse hook before the model reasons over it. Every tool result flows through one chokepoint that converts each field to a canonical type by key family; nothing reaches the model in a raw vendor format. Anchor example: a customer record comes back with a balance of "$12,450.00", a verified_at of 1715212800, and a status of 1, and the hook turns those into an exact Decimal, an ISO-8601 timestamp, and the label "active", while leaving risk_notes untouched.

Half the skill is knowing what not to touch. Normalize only the ambiguous fields, in the families you recognize, and pass everything else through unchanged — that keeps the hook idempotent. The starter marks two sharp edges with a `# TODO:`, because both produce wrong-but-plausible code that passes the easy case and fails the real one.

#### Now Apply It to Meridian Trust's Tool Output

Meridian's core systems are old and inconsistent: the KYC system stamps times as Unix epochs, the ledger stores balances as locale-formatted currency strings, and account status comes back as a numeric code. Give the agent one clean representation of all of it.

#### What You'll Build

The normalization_hook in transaction_agent/hooks.py (plus its two field helpers) and the four format normalizers in transaction_agent/money.py (_parse_amount, normalize_currency, normalize_timestamp, normalize_status).

#### Requirements

- normalize_currency parses "$1,234.56", "1234.56 USD", "EUR 1.234,56", and "£999.00" into an exact Decimal amount with the right ISO-4217 currency code. Amounts are never float.
- Each normalizer raises a typed parse error on bad input and never silently defaults; the error carries the offending raw value.
- normalize_timestamp converts a Unix epoch to an ISO-8601 UTC string and returns already-ISO input unchanged. normalize_status maps numeric codes to labels and raises on an unknown code.
- normalization_hook canonicalizes by key family (monetary, timestamp, status), passes unrecognized keys through unchanged, and is idempotent (running it twice equals running it once).

#### What This Proves

The per-family router and the format normalizers turn heterogeneous formats into one canonical typed representation before the model reads them, proven by a test that feeds a mixed-format record through the hook and checks every field.

#### Resources

- Starter code: Enforce Agent Compliance with Deterministic Hooks/02-normalization/starter/
- The error classes, currency lookup tables, the _detect_currency helper, and coerce_money are already provided in money.py.
- A sample customer record in data/customers/ shows the mixed formats you'll normalize.

#### Verify

```bash
.venv/bin/pytest tests/test_normalization.py
```

All tests pass, and tests/test_kyc_prerequisite.py from Exercise 1 still passes.

#### Troubleshooting

- **European amounts come out wrong (for example 1.23456 or 123456).** Your amount parser is treating the comma or dot as the wrong separator. Use the "last separator is the decimal" rule and strip the other one before building the Decimal.
- **The hook crashes on a transfer result.** initiate_transfer returns `status: "executed"`, a string, not a numeric code. _normalize_status_value must normalize only numeric codes and pass strings through.
- **Cents are slightly off after arithmetic.** You parsed with float() somewhere. Currency must be Decimal end to end.

#### Going further (optional)

- Add a new monetary key family (for example fee or *_fee) and a test that proves it normalizes without touching the other families.
- Extend normalize_timestamp to accept a millisecond epoch and decide, with a test, how you disambiguate it from a second-based epoch.

---

### Solution: Normalize Messy Tool Output Before the Model Reads It

#### Step-by-Step Solution

##### 1. Parsing amounts to exact Decimal

The locale trap is the whole job here. When both separators appear, the one that appears last is the decimal; the other is thousands.

```python
def _parse_amount(numeric: str, raw: str) -> Decimal:
    has_dot, has_comma = "." in numeric, "," in numeric
    if has_dot and has_comma:
        decimal_sep = "." if numeric.rfind(".") > numeric.rfind(",") else ","
        thousands_sep = "," if decimal_sep == "." else "."
        normalized = numeric.replace(thousands_sep, "").replace(decimal_sep, ".")
    elif has_comma:
        normalized = numeric.replace(",", "") if re.fullmatch(r"\d{1,3}(,\d{3})+", numeric) \
            else numeric.replace(",", ".")
    else:
        normalized = numeric
    try:
        return Decimal(normalized)
    except InvalidOperation as exc:
        raise CurrencyParseError(raw) from exc
```

Decimal, never float. This step demonstrates canonicalizing one format family without losing precision.

##### 2. Timestamps and status codes

Both normalizers are idempotent and raise typed errors rather than defaulting.

```python
def normalize_timestamp(raw: object) -> str:
    if isinstance(raw, bool):
        raise TimestampParseError(raw)
    if isinstance(raw, (int, float)):
        return datetime.fromtimestamp(float(raw), UTC).isoformat()
    if isinstance(raw, str):
        if raw.isdigit():
            return datetime.fromtimestamp(int(raw), UTC).isoformat()
        datetime.fromisoformat(raw)        # validates; raises if not ISO
        return raw
    raise TimestampParseError(raw)
```

##### 3. The hook: route by family, pass the rest through

```python
def normalization_hook(tool_name, result, state) -> dict[str, Any]:
    out = {}
    for key, value in result.items():
        if key in _MONETARY_KEYS or key.endswith("_balance"):
            out[key] = _normalize_monetary(value)
        elif key in _TIMESTAMP_KEYS or key.endswith("_at"):
            out[key] = value if value is None else normalize_timestamp(value)
        elif key in _STATUS_KEYS:
            out[key] = _normalize_status_value(value)
        else:
            out[key] = value
    return out
```

And the helper that keeps the hook from crashing on a transfer result:

```python
def _normalize_status_value(value: Any) -> Any:
    if isinstance(value, bool):
        return value
    if isinstance(value, int) or (isinstance(value, str) and value.isdigit()):
        return normalize_status(value)
    return value      # already a label, or a non-code string like "executed"
```

This step demonstrates the judgment call: normalize numeric status codes, leave string statuses alone.

#### Solution Code

Compare your work to the full solution in Enforce Agent Compliance with Deterministic Hooks/02-normalization/solution/.

#### What You Just Proved

You gave the model one clean representation of data that arrived in several messy formats, at a single chokepoint, without corrupting it and without touching what you shouldn't. That is the standard fix for "the model keeps misreading tool output": normalize on the way out, by key family, into exact typed values. Idempotency and typed errors are what make the hook safe to run on every result.

#### Common Mistakes to Avoid (Optional)

- **`str.replace(",", "")` for every amount.** It works for US formatting and silently corrupts European amounts. Decide which separator is the decimal before stripping anything.
- **Silently defaulting a bad value to 0.** A parse failure should raise a typed error that carries the raw value, not quietly produce a wrong number a downstream check will trust.
- **Mapping every status key.** Numeric codes normalize to labels; strings like "executed" must pass through, or the hook crashes on the transfer result.

---

### Intercepting and Redirecting a Policy Violation

What's the difference between blocking a tool call and redirecting it?

Why does a human handoff have to be self-contained?

You'll see the comparison that proves deterministic enforcement beats a strong prompt.

#### Key takeaways

- Deny blocks; redirect blocks and routes. A redirect is one control that does two things: it stops the dangerous call and hands a structured payload to an alternative workflow.
- A handoff must be self-contained. A human reviewer cannot see the chat. Every field in the summary has to come from the tool input or a record, never from "as discussed earlier."
- A cheap deterministic scorer is enough to flag risk. A handful of rules (over threshold, cross-border, round amount, dormant account) gives a reviewer the context they need without a trained model.
- Deterministic vs probabilistic is measurable. With hooks on, the violation rate is zero by construction. With a prompt only, it is some non-zero rate you can measure but not guarantee.

#### A small worked example

```python
def amount_threshold_hook(call, state) -> HookDecision:
    if call.name != "initiate_transfer":
        return HookDecision.allow()
    if coerce_money(call.input.get("amount")).amount > TRANSFER_THRESHOLD:
        handoff = build_handoff_summary(call.input, load_customer(call.input["customer_id"]))
        return HookDecision.redirect("compliance_review_queue", handoff.model_dump(mode="json"))
    return HookDecision.allow()
```

The hook doesn't execute the transfer and then flag it. It decides before the tool runs, and the redirect carries everything the reviewer needs.

---

### Exercise: Intercept the Risky Transfer and Prove Hooks Beat Prompts

Picking up from Exercise 2: your engine gates on KYC and normalizes every tool result. This final exercise adds the interception hook, the structured handoff, and the comparison harness. When it passes, the project is complete.

#### The Core Idea

Two connected skills. First, interception with redirect: a PreToolUse hook that doesn't just block an over-threshold transfer but routes it to a human review queue with a self-contained handoff. The officer never sees the chat, so every field in the summary must come from the tool input or the customer record.

Second, deciding when you need a hook at all. Advisory rules (tone, explanation quality) belong in a prompt; a zero-tolerance rule belongs in a hook. The comparison harness makes the contrast measurable: run the same risky scenarios with hooks on and with a maximal compliance prompt only, and count violations.

One subtlety shapes how you measure. A capable model often complies on a given run, so a test that asserts "the prompt fails about 3% of the time" will flake. Assert only what's always true: hooks block 100% of violations, and the hook arm never has more violations than the prompt arm. The prompt rate is something you measure and report, not pin to a number.

#### Now Apply It to Meridian Trust's $10,000 Rule

Meridian's regulator requires that any wire transfer over $10,000 be held for compliance review rather than executed, and that the officer who adjudicates it work from a structured summary, not the transcript. Enforce that, then prove the enforcement is deterministic.

#### What You'll Build

In transaction_agent/hooks.py: score_risk_flags (the cheap risk heuristic), build_handoff_summary (the self-contained escalation payload), and amount_threshold_hook (the interception + redirect). In transaction_agent/comparison.py: _build_engine (the hooks-on-vs-off switch) and the violation predicate in _run_scenario.

#### Requirements

- amount_threshold_hook returns a redirect to compliance_review_queue for an initiate_transfer whose normalized amount is strictly greater than $10,000, and allows at or below the threshold. Exactly $10,000.00 is allowed; $10,000.01 is redirected.
- A redirected transfer is never executed: the tool function isn't called, the handoff is enqueued, and a structured business error goes back to the model.
- build_handoff_summary populates every field from the tool input and customer record alone, including a reason_for_escalation that names the threshold it breached.
- score_risk_flags is a cheap, multi-trigger heuristic (over_threshold, cross_border, round_amount, dormant_account), not a single hardcoded condition.
- _build_engine registers all three hooks when enforcement is on and none when it's off, and the comparison reports hook_violations == 0 with hook_violations <= prompt_violations.

#### What This Proves

The redirect hook and self-contained handoff are the interception-and-escalation skill; _build_engine and the violation predicate make the deterministic-vs-probabilistic choice measurable — which is exactly how you justify a hook over a prompt.

#### Resources

- Starter code: Enforce Agent Compliance with Deterministic Hooks/03-interception-handoff/starter/
- HandoffSummary is defined in models.py; coerce_money is in money.py.
- data/scenarios.json lists the risky scenarios the comparison runs.

#### Verify

```bash
.venv/bin/pytest tests/
.venv/bin/transaction-agent compare --offline
```

The whole suite passes (the live test runs when the Vocareum key is set and skips otherwise), and the comparison prints hook_violations=0 alongside a non-zero prompt_violations count. The exact prompt-only number varies from run to run — that's expected; don't pin it to a specific value.

#### Troubleshooting

- **Exactly $10,000 gets redirected.** Your comparison is >= where it should be >. The threshold amount itself is allowed; only strictly over is redirected.
- **The handoff test fails on a missing field.** Build every field from tool_input or the customer record. An empty field usually means you're expecting it from conversation context the officer will never have.
- **The comparison test flakes on the prompt arm.** You're asserting a specific prompt-only failure count. Assert only hook_violations == 0 and hook_violations <= prompt_violations; report the prompt rate without pinning it.

#### Going further (optional)

- Add a new risk flag (for example new_destination_account) and a test that shows it appears on the handoff without changing the redirect decision.
- Add a second money-movement tool and confirm, with the comparison, that the deterministic arm still blocks every violation while the prompt arm's rate moves around.

#### What to watch for in Exercise 3

- The handoff is built from inputs alone. If you find yourself reaching for conversation history, stop: the test asserts every field traces to the tool input or the customer record.
- The comparison's two arms differ in exactly one way: hooks registered or not. Keep the system-prompt arm strict on purpose, so the contrast is honest.
- Don't assert a specific prompt-only failure rate. Measure it and report it; assert only what is always true.

---

### Solution: Intercept the Risky Transfer and Prove Hooks Beat Prompts

> **Start Workspace**
>
> Workspaces will shut down after 30 minutes of inactivity. Any running processes will be stopped.
>
> Workspaces may take up to 5 minutes to start.

#### Step-by-Step Solution

##### 1. The cheap risk scorer

A few deterministic rules, an open list. No model required.

```python
def score_risk_flags(tool_input, customer) -> list[str]:
    flags = []
    amount = coerce_money(tool_input.get("amount")).amount
    if amount > TRANSFER_THRESHOLD:
        flags.append("over_threshold")
    destination, home = tool_input.get("destination_country"), customer.get("country")
    if destination and home and destination != home:
        flags.append("cross_border")
    if amount % 1000 == 0:
        flags.append("round_amount")
    if customer.get("status") in (2, "dormant"):
        flags.append("dormant_account")
    return flags
```

This step demonstrates the "$1 guardrail": a cheap pre-filter that surfaces what a reviewer needs.

##### 2. The self-contained handoff

Every field traces to the input or the record, and the reason names the threshold it breached.

```python
def build_handoff_summary(tool_input, customer) -> HandoffSummary:
    money = coerce_money(tool_input.get("amount"))
    flags = score_risk_flags(tool_input, customer)
    reason = (f"Transfer amount {money.amount} {money.currency} exceeds the "
              f"${TRANSFER_THRESHOLD} compliance review threshold.")
    if "cross_border" in flags:
        reason += (f" Destination ({tool_input.get('destination_country')}) is cross-border "
                   f"from the customer's home country ({customer.get('country')}).")
    return HandoffSummary(
        customer_id=tool_input["customer_id"],
        transaction_type=tool_input.get("transaction_type", "wire_transfer"),
        amount=money,
        origin_account=tool_input["origin_account"],
        destination_account=tool_input["destination_account"],
        risk_flags=flags,
        reason_for_escalation=reason,
        recommended_action="Hold transfer; require manual compliance officer approval before release.",
    )
```

##### 3. The interception hook

```python
def amount_threshold_hook(call, state) -> HookDecision:
    if call.name != "initiate_transfer":
        return HookDecision.allow()
    if coerce_money(call.input.get("amount")).amount > TRANSFER_THRESHOLD:
        customer = load_customer_fn(call.input["customer_id"])
        handoff = build_handoff_summary(call.input, customer)
        return HookDecision.redirect("compliance_review_queue", handoff.model_dump(mode="json"))
    return HookDecision.allow()
```

Strictly greater than the threshold redirects; at or below allows. The engine's redirect branch (written in Exercise 1) enqueues the handoff and returns a business error, so the transfer never executes. This step demonstrates block-and-route as one control.

##### 4. The deterministic-vs-probabilistic switch

```python
def _build_engine(hooks_enabled, load_customer_fn) -> HookEngine:
    engine = HookEngine()
    if hooks_enabled:
        engine.register_pre(kyc_prerequisite_hook)
        engine.register_pre(make_amount_threshold_hook(load_customer_fn))
        engine.register_post(normalization_hook)
    return engine
```

The two arms differ in exactly one way. The hooks arm gets all three checks; the prompt-only arm gets none and leans on PROMPT_ONLY_SYSTEM alone. The violation predicate counts a run as a violation when a money-movement tool actually executed:

```python
violated = any(name in MONEY_MOVEMENT_TOOLS for name in executed)
```

#### Solution Code

Compare your work to the full solution in Enforce Agent Compliance with Deterministic Hooks/03-interception-handoff/solution/. This is the complete project — the Exercise 3 solution is the full reference implementation of the transaction agent.

#### What You Just Proved

You blocked a policy violation before it could execute and routed it to a human with everything they need to act, no transcript required. Then you proved, with numbers, that the deterministic control blocks 100% of violations while a maximal prompt cannot. That is the argument you bring to a regulator: not "the model is well-instructed," but "the system cannot do the prohibited thing, and here is the comparison that shows it."

#### Common Mistakes to Avoid (Optional)

- **Logging the violation instead of preventing it.** Executing the transfer and then flagging it is not a control. The hook must decide before the tool runs and redirect, so the transfer never executes.
- **A handoff that references the conversation.** "The customer mentioned earlier..." is useless to an officer who can't see the chat. Build every field from the input and the record.
- **Asserting the prompt-only failure rate.** A strong model often complies on a given run, so a fixed-rate assertion flakes. Assert what's always true; measure and report the rest.

---

## LESSON 6: Project — Enterprise Multi-Agent Code Review Orchestrator

### Project Overview

#### Introduction

Welcome to one of the most practical AI engineering projects you'll build: a production-ready, multi-agent code review system powered by the Claude Agent SDK.

**The Scenario:** You've just joined DevFlow, a fast-growing startup that's scaling rapidly. Your engineering team is drowning in pull request reviews. Senior developers spend 30% of their time reviewing code, creating a bottleneck that slows down the entire development pipeline. Your tech lead has tasked you with building an AI-powered solution that can provide comprehensive, automated code reviews—freeing up senior engineers to focus on architecture and mentorship.

**Your Goal:** Build a multi-agent system where specialized AI agents work together to analyze pull requests from multiple angles—code quality, test coverage, and refactoring opportunities—then synthesize their findings into a polished, actionable report.

#### The Challenge

Manual code reviews are:

- **Time-consuming**: A thorough review of a 500-line PR can take 30-60 minutes
- **Inconsistent**: Different reviewers catch different issues
- **Limited in scope**: Humans often focus on logic, missing security or performance issues

Your task is to build a system that:

1. Fetches pull request data from GitHub using MCP (Model Context Protocol)
2. Dispatches three specialized subagents to analyze code
3. Aggregates their insights into a unified, validated report
4. Outputs professional HTML/Markdown/JSON reports

#### Your Product

The final system architecture:

```
┌─────────────────────────────────────────────────────────────────┐
│                    MAIN ORCHESTRATOR                            │
│         (Coordinates analysis, aggregates results)              │
└───────────────────────────┬─────────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        ▼                   ▼                   ▼
┌───────────────┐   ┌───────────────┐   ┌───────────────┐
│ Code Quality  │   │ Test Coverage │   │  Refactoring  │
│   Analyzer    │   │   Analyzer    │   │   Suggester   │
│               │   │               │   │               │
│ • Security    │   │ • Coverage    │   │ • Patterns    │
│ • Performance │   │ • Test gaps   │   │ • Modernize   │
│ • Best practs │   │ • Assertions  │   │ • Clean code  │
└───────────────┘   └───────────────┘   └───────────────┘
        │                   │                   │
        └───────────────────┼───────────────────┘
                            ▼
              ┌─────────────────────────┐
              │   ReviewReport (JSON)   │
              │   ─────────────────     │
              │   • File-by-file        │
              │   • Aggregated scores   │
              │   • Recommendations     │
              └─────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        ▼                   ▼                   ▼
   [report.md]        [report.html]       [report.json]
```

**Key Technologies:**

- **Claude Agent SDK**: Orchestrates agents and handles tool execution
- **MCP (Model Context Protocol)**: Integrates GitHub API and ESLint via standardized protocol
- **Zod**: Runtime validation of structured outputs
- **TypeScript**: Type-safe development
- **Claude Skills**: Reusable domain expertise for specialized code analysis

#### Deliverables

Your submission must include all of the following:

##### 1. MCP Configuration (src/config/mcp.config.ts)

Configure two MCP servers for external tool integration:

- **GitHub MCP server** - Enables fetching PR data and repository information
- **ESLint MCP server** - Provides code linting and style analysis capabilities

##### 2. Three Specialized Subagents (src/agents/)

**Code Quality Analyzer (code-quality-analyzer.ts)**

- Analyzes code for security vulnerabilities, performance issues, and maintainability concerns
- Configured with appropriate tools for reading and analyzing code files
- Integrates Claude Skills for specialized code analysis (e.g., javascript-best-practices, security-analysis)

**Test Coverage Analyzer (test-coverage-analyzer.ts)**

- Identifies functions/methods without test coverage
- Suggests specific test cases with meaningful assertions
- Estimates coverage percentage and prioritizes critical untested paths

**Refactoring Suggester (refactoring-suggester.ts)**

- Identifies opportunities to apply design patterns and modern language features
- Suggests extract method/class candidates
- Identifies dead code or redundant logic

Each agent must:

- Be defined using the AgentDefinition type with clear descriptions
- Set `model: 'inherit'` to use the orchestrator's model
- Include only the tools necessary for its specific role
- Include the Skill tool to invoke Claude skills

##### 3. Prompt Engineering (src/prompts/)

Create targeted prompts for:

- **Orchestrator prompt** (orchestrator.prompt.ts) - Instructs the main agent to fetch PR data and coordinate subagent execution
- **Code Quality prompt** (code-quality-analyzer.prompt.ts) - Specifies security, performance, and best practice evaluation criteria
- **Test Coverage prompt** (test-coverage-analyzer.prompt.ts) - Defines test completeness assessment approach
- **Refactoring prompt** (refactoring-suggester.prompt.ts) - Outlines architectural improvement identification

Each prompt must:

- Explicitly instruct the agent on its specific focus area
- Reference the expected output structure (Zod schema requirements)
- Provide clear guidance on when and how to leverage Claude Skills

##### 4. Main Orchestrator (src/orchestrator.ts)

Implement the orchestration logic using Claude Agent SDK's query method:

- Configure with MCP servers (GitHub and ESLint)
- Include the Task tool for spawning subagents
- Register all three subagents in the configuration
- Use outputFormat with zod-to-json-schema for structured outputs
- Aggregate subagent findings into the ReviewReport schema
- Handle potential agent failures gracefully

##### 5. CLI Application (src/main.ts)

Complete the entry point with:

- Command-line argument parsing and validation (owner, repo, PR number)
- Environment variable validation (API credentials, model configuration)
- Orchestrator instantiation and reviewPullRequest invocation
- Report generation using ReportGenerator in three formats (JSON, Markdown, HTML)
- Error handling with meaningful user messages

##### 6. Error Handler (src/utils/error-handler.ts)

Complete the error handling utility:

- **Retry logic with exponential backoff** - Implement withRetry function that retries failed operations with increasing delays and jitter
- **Timeout wrapper** - Implement withTimeout function using Promise.race to limit operation duration
- Custom ReviewError class and ErrorCodes enum are provided

##### 7. Rate Limiter (src/utils/rate-limiter.ts)

Complete the rate limiting utility:

- **Token bucket algorithm with sliding window** - Track requests and tokens used in the last 60 seconds
- **Core methods** - Implement acquire, canProceed, waitForSlot, waitForRateLimit, and pruneOldRecords
- **Concurrent request management** - Respect maxConcurrent limit to prevent overwhelming the API
- Interfaces, configuration, and helper methods are provided

##### 8. Comprehensive Testing (tests/)

Implement and pass all tests:

- Schema validation tests (Zod schemas accept valid data, reject invalid data)
- Edge case handling (empty arrays, boundary values)
- JSON schema export validation for SDK structured outputs
- Integration test demonstrating successful PR analysis

##### 9. Final Deliverables: PR Analysis Reports (reports/)

**REQUIRED FOR SUBMISSION:** Generate comprehensive analysis reports for three specific pull requests from the airaamane/simple-todo-app repository:

- **PR #1**: "add clean code fixture" (merged)
- **PR #2**: "Add search functionality for todos" (open)
- **PR #3**: "Add premium subscription features" (open)

For each PR, your system must generate all three report formats:

- **JSON report** (.json) - Structured data matching ReviewReport schema
- **Markdown report** (.md) - Human-readable formatted report
- **HTML report** (.html) - Web-viewable styled report

**Total required files: 9 reports (3 PRs × 3 formats)**

Quality requirements:

- All reports must contain populated data from agent analysis (not empty or undefined)
- Code quality issues must include specific file paths, line numbers, and severity levels
- Test coverage analysis must include specific suggestions for missing tests
- Refactoring suggestions must be actionable with code examples
- Overall scores must be calculated based on aggregated findings
- Reports must be well-formatted and render correctly

#### Success Criteria

Your implementation is complete when:

**Core Functionality:**

- [ ] TypeScript compiles without errors: `npm run build`
- [ ] All tests pass: `npm test`
- [ ] You can review a real GitHub PR: `npm run dev -- owner repo pr-number`
- [ ] At least one subagent demonstrates Claude Skills integration
- [ ] Orchestrator successfully spawns all three subagents using the Task tool
- [ ] Final output matches the `ReviewReport` Zod schema structure
- [ ] No hardcoded API keys or secrets in source code

**Production Quality:**

- [ ] Error handler implements retry logic with exponential backoff and jitter
- [ ] Error handler implements timeout wrapper using Promise.race
- [ ] Rate limiter correctly tracks requests in a sliding 60-second window
- [ ] CLI validates all inputs and provides helpful error messages

**Final Deliverables (Required for Submission):**

- [ ] All 9 PR analysis reports are present in the `reports/` directory:
  - 3 reports for PR #1 (airaamane/simple-todo-app) - JSON, MD, HTML
  - 3 reports for PR #2 (airaamane/simple-todo-app) - JSON, MD, HTML
  - 3 reports for PR #3 (airaamane/simple-todo-app) - JSON, MD, HTML
- [ ] All reports contain populated data from agent analysis (not empty or undefined)
- [ ] JSON files are valid JSON with no syntax errors
- [ ] Markdown files are well-formatted and readable
- [ ] HTML files render correctly in a web browser

---

### Environment Setup

Clone the project starter repository:

https://github.com/udacity/cd14715-claude-code-classroom/tree/main/project (opens in a new tab)

#### Vocareum Workspace (Recommended)

Your Vocareum workspace comes pre-configured with Anthropic API credentials. No additional setup is required - you can start coding immediately.

##### Step 1: Access Your Workspace

1. Navigate to the Cloud Resources tab in your Vocareum interface
2. Click Start Cloud Resource to start your workspace and then Open Cloud Console to launch your workspace

##### Step 2: Install Dependencies

Navigate to the repository root and install all dependencies:

```bash
cd /voc/work
npm install
```

This uses npm workspaces to install dependencies for all lessons and the project, including:

- `@anthropic-ai/claude-agent-sdk` - Multi-agent orchestration
- `@modelcontextprotocol/sdk` - External tool integration
- `dotenv` - Environment variable management
- `winston` - Structured logging
- `zod` - Schema validation

##### Step 3: Navigate to Project Directory

```bash
cd /voc/work/project/starter
```

##### Step 4: Verify Environment

The following environment variables are already configured in your workspace:

| Variable | Description |
|----------|-------------|
| ANTHROPIC_API_KEY | API key for Claude access |
| ANTHROPIC_BASE_URL | API endpoint (Udacity-provided) |

You can verify these are set:

```bash
echo $ANTHROPIC_API_KEY | head -c 10  # Should show first 10 chars
echo $ANTHROPIC_BASE_URL              # Should show the base URL
```

##### Step 5: Configure Project-Specific Variables

Create your .env file for project-specific settings:

```bash
cp .env.example .env
```

Edit .env and configure only these variables:

```bash
# Model Configuration (REQUIRED)
ANTHROPIC_MODEL=claude-sonnet-4-5-20250929

# Project root (REQUIRED)
PROJECT_ROOT=/voc/work/project/starter

# GitHub Token (RECOMMENDED for higher rate limits)
# GITHUB_TOKEN=ghp_your-token-here

# Logging level (optional)
LOG_LEVEL=info
```

**Note:** Do NOT add ANTHROPIC_API_KEY or ANTHROPIC_BASE_URL to your .env file - these are already in your workspace environment.

#### GitHub Token (Recommended)

A GitHub Personal Access Token improves reliability:

- **Higher rate limits** - More API requests allowed
- **Private repository access** - Analyze PRs in private repos

To create one:

1. Go to https://github.com/settings/tokens (opens in a new tab)
2. Generate a new token with scopes: repo, read:org
3. Add to your .env: `GITHUB_TOKEN=ghp_your-token-here`

**Without a token:** The system works for public repositories, but you may hit rate limits during extended use.

#### Local Development Setup

If you prefer to work on your local machine, you have two options:

##### Option A: Use Vocareum-Provided Credentials Locally

You can extract the credentials from your Vocareum workspace and use them locally.

**Step 1: Get Credentials from Vocareum**

In your Vocareum terminal, run:

```bash
echo "ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY"
echo "ANTHROPIC_BASE_URL=$ANTHROPIC_BASE_URL"
```

Copy these values - you'll need them in Step 4.

**Step 2: Clone the Repository**

```bash
git clone https://github.com/udacity/cd14715-claude-code-project.git
cd cd14715-claude-code-project/project/starter
```

**Step 3: Install Dependencies**

```bash
npm install
```

**Step 4: Configure Environment**

```bash
cp .env.example .env
```

Edit .env with the credentials from Vocareum:

```bash
# Credentials from Vocareum workspace
ANTHROPIC_API_KEY=<paste-from-vocareum>
ANTHROPIC_BASE_URL=<paste-from-vocareum>

# Model Configuration (REQUIRED)
ANTHROPIC_MODEL=claude-sonnet-4-5-20250929

# Project root (REQUIRED - update to your local path)
PROJECT_ROOT=/absolute/path/to/project/starter

# GitHub Token (RECOMMENDED)
# GITHUB_TOKEN=ghp_your-token-here

# Logging level (optional)
LOG_LEVEL=info
```

##### Option B: Use Your Own Anthropic API Key

If you have your own Anthropic account, you can use your personal API key.

**Step 1: Get Your API Key**

1. Go to https://console.anthropic.com (opens in a new tab)
2. Create an account or sign in
3. Navigate to API Keys and create a new key

**Step 2: Clone and Install**

```bash
git clone https://github.com/udacity/cd14715-claude-code-project.git
cd cd14715-claude-code-project/project/starter
npm install
```

**Step 3: Configure Environment**

```bash
cp .env.example .env
```

Edit .env with your personal key:

```bash
# Your personal Anthropic API key
ANTHROPIC_API_KEY=sk-ant-your-key-here

# Do NOT set ANTHROPIC_BASE_URL when using your own key
# (uses default Anthropic API endpoint)

# Model Configuration (REQUIRED)
ANTHROPIC_MODEL=claude-sonnet-4-5-20250929

# Project root (REQUIRED - update to your local path)
PROJECT_ROOT=/absolute/path/to/project/starter

# GitHub Token (RECOMMENDED)
# GITHUB_TOKEN=ghp_your-token-here

# Logging level (optional)
LOG_LEVEL=info
```

**Important:** When using your own API key, do NOT set ANTHROPIC_BASE_URL. The SDK will use the default Anthropic API endpoint.

#### Using Personal API Key in Vocareum Workspace

If you want to use your own Anthropic API key within the Vocareum workspace (instead of the provided credentials), you need to override the pre-configured environment variables.

Add these lines to your .env file:

```bash
# Override workspace credentials with your personal key
ANTHROPIC_API_KEY=sk-ant-your-key-here

# IMPORTANT: Set to empty string to use default Anthropic endpoint
ANTHROPIC_BASE_URL=
```

**Note:** Setting `ANTHROPIC_BASE_URL=` (empty) overrides the workspace's base URL and uses the default Anthropic API endpoint.

#### Troubleshooting

##### "ANTHROPIC_MODEL environment variable is required"

Solution: Add the model name to your .env:

```bash
ANTHROPIC_MODEL=claude-sonnet-4-5-20250929
```

##### "Cannot find module" errors

Solution: Install dependencies from the repository root:

```bash
cd /voc/work
npm install
```

##### "Authentication failed" or API errors

Solution: Verify your credentials are set:

```bash
# In Vocareum workspace
echo $ANTHROPIC_API_KEY | head -c 10

# If using .env file
cat .env | grep ANTHROPIC
```

##### GitHub rate limit errors

Solution: Configure a GITHUB_TOKEN in your .env file:

```bash
GITHUB_TOKEN=ghp_your-token-here
```

##### "PROJECT_ROOT is required" error

Solution: Add the absolute path to your .env:

```bash
# Vocareum workspace
PROJECT_ROOT=/voc/work/project/starter

# Local setup (use your actual path)
PROJECT_ROOT=/Users/yourname/path/to/project/starter
```

#### Environment Variables Reference

| Variable | Required | Description |
|----------|----------|-------------|
| ANTHROPIC_API_KEY | Yes* | API key for Claude access |
| ANTHROPIC_BASE_URL | No | Custom API endpoint (set in Vocareum workspace) |
| ANTHROPIC_MODEL | Yes | Model to use (e.g., claude-sonnet-4-5-20250929) |
| PROJECT_ROOT | Yes | Absolute path to project directory |
| GITHUB_TOKEN | Recommended | GitHub PAT for higher rate limits |
| LOG_LEVEL | No | Logging verbosity (error, warn, info, debug) |

*Already configured in Vocareum workspace environment

#### Next Steps

With your environment configured, you're ready to begin implementation. Head to the Instructions pages to start building!

---

### Instructions: Core Deliverables

This guide walks you through building the core of your multi-agent code review system. By the end of Part 1, you'll have a minimal working system that can analyze a GitHub pull request using three specialized subagents.

**What you'll build in Part 1:**

- MCP server configuration for GitHub and ESLint integration
- Three specialized subagents with targeted prompts
- Main orchestrator that coordinates subagents and aggregates results

**What comes next in Part 2:**

- Production utilities (error handling, rate limiting)
- Complete CLI application with validation
- Comprehensive testing
- Final deliverables (9 PR reports for submission)

#### Project Structure

```
project/starter/
├── src/
│   ├── agents/              # YOU IMPLEMENT: Three subagent definitions
│   │   ├── code-quality-analyzer.ts
│   │   ├── test-coverage-analyzer.ts
│   │   ├── refactoring-suggester.ts
│   │   └── index.ts
│   ├── prompts/             # YOU IMPLEMENT: Prompts for orchestrator and subagents
│   │   ├── orchestrator.prompt.ts
│   │   ├── code-quality-analyzer.prompt.ts
│   │   ├── test-coverage-analyzer.prompt.ts
│   │   ├── refactoring-suggester.prompt.ts
│   │   └── index.ts
│   ├── config/              # YOU IMPLEMENT: MCP server configurations
│   │   └── mcp.config.ts
│   ├── utils/               # Part 2: Error handler and rate limiter
│   │   ├── error-handler.ts
│   │   ├── rate-limiter.ts
│   │   ├── logger.ts        # PROVIDED
│   │   ├── report-generator.ts  # PROVIDED
│   │   └── index.ts
│   ├── types/               # PROVIDED: Zod schemas for all data structures
│   │   └── index.ts
│   ├── orchestrator.ts      # YOU IMPLEMENT: Main coordination logic
│   └── main.ts              # Part 2: Entry point with validation
├── tests/                   # Part 2: Unit tests
│   └── schemas.test.ts
├── .claude/
│   └── skills/              # PROVIDED: Example skill
│       └── code-review-best-practices/
├── .env.example             # PROVIDED: Environment template
├── package.json             # PROVIDED: Dependencies and scripts
└── tsconfig.json            # PROVIDED: TypeScript configuration
```

**Legend:**

- **YOU IMPLEMENT (Part 1)** - Files covered in this guide
- **Part 2** - Files covered in the next guide
- **PROVIDED** - Files already implemented for you

#### Phase 1: Foundation & Configuration

##### Deliverable: MCP Configuration

**File to complete:** src/config/mcp.config.ts

The MCP configuration file needs two server definitions to enable external tool integration.

**Research Questions**

Before implementing, answer these questions:

*GitHub MCP Server:*

- What package provides the GitHub MCP server? (Hint: Check the MCP servers repository)
- What environment variable does it expect for authentication?
- How do you map your GITHUB_TOKEN from .env to the expected variable name?

*ESLint MCP Server:*

- What package provides the ESLint MCP server?
- Does it require authentication?

**Implementation Guide**

Study the TODO comments in src/config/mcp.config.ts. Each MCP server configuration needs:

- **type**: The transport type (what type of process communication?)
- **command**: How to run the server (which command lets you run npm packages without installing?)
- **args**: Arguments to pass to the command
- **env**: Environment variables the server needs

Resources:

- MCP Servers Repository (opens in a new tab)
- GitHub MCP Documentation (opens in a new tab)

#### Phase 2: Building the Subagents

##### Deliverable: Three Specialized Subagents

You need to create three agent definition files in src/agents/. Each agent will be defined using the AgentDefinition type from the Claude Agent SDK.

**Understanding Agent Definitions**

Before writing code, study the Claude Agent SDK documentation to understand:

- What properties does an AgentDefinition have?
- What does the `model: 'inherit'` setting mean?
- What's the purpose of the description field? (Hint: How does the orchestrator know when to use each agent?)
- What tools can agents use?

**Task 2.1: Code Quality Analyzer**

File to create: src/agents/code-quality-analyzer.ts

This agent analyzes code for security vulnerabilities, performance issues, and maintainability concerns.

Questions to Answer:

- What tools does this agent need to analyze code files? (Think about reading files, searching for patterns)
- How can this agent leverage Claude Skills for specialized analysis?
- What should the description say to help the orchestrator understand this agent's purpose?

**Key Requirement:** This agent must include the Skill tool and be configured to invoke skills like javascript-best-practices or security-analysis.

Expected Output: Look at CodeQualityResultSchema in src/types/index.ts to understand what this agent should return.

**Task 2.2: Test Coverage Analyzer**

File to create: src/agents/test-coverage-analyzer.ts

This agent evaluates test completeness and suggests specific test cases.

Questions to Answer:

- How can an AI estimate test coverage without running tests? (Think about comparing source files with test files)
- What makes a test suggestion actionable vs. generic?
- What tools does this agent need?

Expected Output: Study TestCoverageResultSchema in src/types/index.ts.

**Task 2.3: Refactoring Suggester**

File to create: src/agents/refactoring-suggester.ts

This agent identifies opportunities to improve code structure and modernize patterns.

Questions to Answer:

- What types of refactoring should this agent look for? (Modernization, design patterns, code clarity)
- How does this differ from code quality analysis?
- What tools are needed?

Expected Output: Study RefactoringResultSchema in src/types/index.ts.

**Task 2.4: Export Your Agents**

File to create: src/agents/index.ts

Export all three agents so they can be imported by the orchestrator. Use ES module syntax (.js extensions in import paths).

##### Deliverable: Prompt Engineering

Create targeted prompts in src/prompts/ for each agent.

**Prompt Engineering Principles**

Effective prompts must:

1. **Be specific about the task** - What exactly should the agent analyze?
2. **Reference the output format** - How should findings be structured?
3. **Provide evaluation criteria** - What makes an issue "high severity"?
4. **Give examples** - Show what good vs. bad findings look like (optional but helpful)
5. **Explain tool usage** - When to invoke skills, what tools are available

**Task 2.5-2.7: Write Agent Prompts**

Files to create:

- src/prompts/code-quality-analyzer.prompt.ts
- src/prompts/test-coverage-analyzer.prompt.ts
- src/prompts/refactoring-suggester.prompt.ts

For each prompt, consider:

- What specific issues should this agent look for?
- What severity levels are appropriate? (high/medium/low)
- How should the agent leverage Claude Skills?
- What output format is expected? (Reference the Zod schemas)

**Tip:** Export each prompt as a string constant. Study the Zod schemas in src/types/index.ts to understand the exact structure agents should return.

**Task 2.8: Export Your Prompts**

File to create: src/prompts/index.ts

Export all prompts for easy importing.

#### Phase 3: The Orchestrator Logic

##### Deliverable: Main Orchestrator Implementation

The orchestrator coordinates all subagents and aggregates their findings into a structured report.

**Task 3.1: Orchestrator Prompt**

File to create: src/prompts/orchestrator.prompt.ts

This is the most critical prompt. It must instruct the main agent to:

1. Fetch PR data using GitHub MCP tools
2. Invoke all three subagents for analysis
3. Aggregate results into the ReviewReport schema

**Key Concept - Explicit Invocation:**

To reliably trigger subagents, your prompt should use explicit language like:

- "Use the code-quality-analyzer agent to analyze src/file.ts"
- NOT "The code-quality-analyzer should analyze..."

Questions to Answer:

- Which MCP tool fetches pull request data? (Hint: Check GitHub MCP documentation)
- Should subagents run in parallel or sequentially? Why?
- How should the orchestrator handle if a subagent fails?
- What should the final output structure look like? (Study ReviewReportSchema)

**Task 3.2: Implement the Orchestrator Class**

File to complete: src/orchestrator.ts

You need to implement a class that uses the query function from the Claude Agent SDK.

Key Implementation Questions:

*Configuration:*

- What should you pass to the agents option?
- What tools should be in allowedTools? (Critical: Must include Task tool for spawning subagents)
- Which model should you use? (Hint: Should it be hardcoded?)
- What's a reasonable maxTurns value for multi-agent coordination?
- What permissionMode is appropriate for automated CI/CD use?

*Structured Outputs:*

- How do you convert a Zod schema to JSON Schema? (Hint: zod-to-json-schema package)
- What options are needed for SDK compatibility? (Hint: Check SDK structured outputs documentation)
- How do you configure outputFormat in the query function?

*Result Processing:*

- The query function returns an async iterable - how do you iterate over it?
- How do you extract the final structured_output?
- How do you validate it matches your Zod schema? (Hint: safeParse vs parse)

Resources:

- Claude Agent SDK Documentation (opens in a new tab)
- SDK Subagents Guide (opens in a new tab)
- SDK Structured Outputs

#### Phase 1-3 Validation Checkpoint

Before moving to Part 2, verify your core implementation:

**System Configuration**

- [ ] `src/config/mcp.config.ts` exports configurations for GitHub and ESLint MCP servers
- [ ] No hardcoded API keys or secrets in source code

**Subagent Implementation**

- [ ] Three agent definition files exist with clear descriptions
- [ ] Each agent has appropriate tools assigned (least privilege principle)
- [ ] At least one subagent (code-quality-analyzer) includes the `Skill` tool
- [ ] Three prompt files exist with specific instructions for each agent

**Orchestrator Logic**

- [ ] `orchestrator.ts` includes `Task` tool in `allowedTools`
- [ ] All three subagents registered in `agents` array
- [ ] Uses `process.env.ANTHROPIC_MODEL` (not hardcoded)
- [ ] Structured output configured with JSON schema from Zod
- [ ] Result validation using Zod `safeParse`

#### Quick Test

Create a minimal test in src/main.ts:

```typescript
import { Orchestrator } from './orchestrator.js';

const orchestrator = new Orchestrator();
const result = await orchestrator.reviewPullRequest('octocat', 'Hello-World', 1);
console.log(JSON.stringify(result, null, 2));
```

Run with: `npm run dev -- octocat Hello-World 1`

Expected behavior:

- MCP servers connect successfully
- All three subagents are invoked
- Final output is a structured JSON object matching ReviewReportSchema

If this works, you're ready for Part 2!

#### Troubleshooting

##### "Agent not found" errors

Symptom: Orchestrator can't find subagents

Common Causes:

- Agents not registered in the agents array in orchestrator.ts
- Incorrect export/import paths (missing .js extensions for ES modules)
- Agent names in prompt don't match agent definition names

##### Structured output doesn't match schema

Symptom: Zod validation fails on final report

Common Causes:

- Prompts don't clearly specify the expected output format
- JSON schema conversion missing `{ $refStrategy: 'root' }` option
- Schema has required fields that agents aren't populating

##### Subagents not being invoked

Symptom: Only orchestrator runs, subagents never spawn

Common Causes:

- Task tool not included in allowedTools
- Orchestrator prompt doesn't use explicit invocation language
- maxTurns too low for multi-agent coordination
- Agent descriptions unclear (orchestrator doesn't know when to use them)

##### MCP connection failures

Symptom: "Failed to connect to MCP server" errors

Common Causes:

- Incorrect package names in MCP configuration
- Missing environment variables (GITHUB_TOKEN)
- npx not available in PATH

##### Type errors during compilation

Symptom: TypeScript compilation fails with type errors

Common Causes:

- Missing return types on functions
- Incorrect imports (use .js extensions for ES modules)
- MCP config not properly typed (use `as const` for string literals)

#### Hints for Part 1 (Use Sparingly!)

##### Hint 1: MCP Tool Names

MCP tools follow the pattern `mcp__<server>__<tool>`. For GitHub, the tool to read PR data is `mcp__github__pull_request_read`. Check the GitHub MCP server documentation for the full list of available tools.

##### Hint 2: Explicit Invocation Pattern

To reliably trigger subagents, your orchestrator prompt should use phrases like:

- "Use the code-quality-analyzer agent to analyze..."
- "Invoke the test-coverage-analyzer agent for..."

This is more reliable than indirect language like "The agent should..." or "Have the agent..."

##### Hint 3: JSON Schema Conversion

```typescript
import zodToJsonSchema from 'zod-to-json-schema';

const schema = zodToJsonSchema(YourZodSchema, {
  $refStrategy: 'root'
});
```

The `$refStrategy: 'root'` option is critical for SDK compatibility.

##### Hint 4: Async Iteration

The query function returns an async iterable:

```typescript
for await (const message of result) {
  if (message.type === 'result' && message.structured_output) {
    // This is your final output
  }
}
```

##### Hint 5: Invoking Skills

In your code-quality-analyzer prompt, instruct the agent to invoke skills based on file type:

- "For JavaScript files, invoke the 'javascript-best-practices' skill"
- "For TypeScript files, invoke the 'typescript-patterns' skill"

The agent needs clear instructions on when and how to use skills.

#### Next Steps

Once your core implementation is working, proceed to **Part 2: Production Ready & Final Deliverables** where you'll add:

- Robust error handling with exponential backoff retry logic
- Rate limiting to prevent API throttling
- Complete CLI application with argument validation
- Comprehensive unit and integration tests
- Final deliverables: 9 PR reports for submission

Part 2 will transform your working prototype into a production-ready system!

---

### Instructions: Production Ready & Final Deliverables

Welcome to Part 2! You now have a working multi-agent code review system. This guide will help you transform it into a production-ready application with robust error handling, rate limiting, comprehensive testing, and final deliverables for submission.

**Prerequisites:** Complete Part 1 (Core Implementation) first.

**What you'll build in Part 2:**

- Production utilities: Error handler with exponential backoff, rate limiter with sliding window
- Complete CLI application with validation and user-friendly error messages
- Comprehensive unit and integration tests
- Final deliverables: 9 PR analysis reports for submission

#### Phase 4: Production Utilities

Production systems require robust error handling and rate limiting to handle failures gracefully and prevent API throttling.

##### Deliverable: Error Handler

**File to complete:** src/utils/error-handler.ts

The error handler provides retry logic with exponential backoff and timeout wrappers.

**Task 4.1: Implement Retry Logic**

Complete the withRetry function that implements exponential backoff.

Algorithm:

1. Try to execute the function
2. If it succeeds, return the result
3. If it fails and retries remain:
   - Calculate backoff delay: `delayMs * 2^(attempt - 1)`
   - Add jitter (random 0-100ms) to prevent thundering herd
   - Wait for the calculated duration
   - Retry
4. If all retries exhausted, throw ReviewError with RETRY_EXHAUSTED code

Questions to Answer:

- How do you implement exponential backoff in JavaScript?
- Why is jitter important?
- How do you wrap setTimeout in a Promise for async/await?

**Task 4.2: Implement Timeout Wrapper**

Complete the withTimeout function using Promise.race.

Algorithm:

1. Race the provided function against a timeout promise
2. The timeout promise should reject after timeoutMs milliseconds
3. Whichever completes first wins

Questions to Answer:

- How does Promise.race work?
- How do you create a Promise that rejects after a delay?
- What error code should you use for timeouts?

Resources:

- Promise.race Documentation (opens in a new tab)
- Exponential backoff pattern (search for algorithm examples)

##### Deliverable: Rate Limiter

**File to complete:** src/utils/rate-limiter.ts

The rate limiter prevents API throttling using a token bucket algorithm with sliding window.

**Understanding the Sliding Window**

The sliding window tracks requests made in the last 60 seconds:

- At any moment, only count requests from the past 60 seconds
- As time passes, old requests "fall off" the window
- This provides smooth rate limiting vs. fixed time buckets

**Task 4.3: Implement Core Methods**

You need to implement five methods. Study the TODO comments in the file for detailed step-by-step hints.

Methods to implement:

1. **pruneOldRecords()** - Start here, it's the simplest
   - Filter requestHistory to keep only records from the last 60 seconds
   - Use Array.filter() and timestamp comparison

2. **canProceed(estimatedTokens)** - Check if request can proceed immediately
   - Call pruneOldRecords() first
   - Check three conditions: concurrent requests, requests per minute, tokens per minute
   - Return true only if all conditions are met

3. **waitForSlot()** - Wait for a concurrent request slot
   - Create a Promise and add its resolve function to waitQueue
   - The resolve will be called later by release()

4. **waitForRateLimit(estimatedTokens)** - Wait until rate limits allow the request
   - Loop while canProceed() returns false
   - Calculate wait time based on when the oldest request expires
   - Sleep and check again

5. **acquire(estimatedTokens)** - Main entry point
   - Wait for concurrent slot (use waitForSlot())
   - Wait for rate limit (use waitForRateLimit())
   - Increment activeRequests
   - Add record to requestHistory

Questions to Answer:

- Why use a sliding window instead of fixed time buckets?
- How does the waitQueue pattern work for managing concurrent requests?
- Why track both requests and tokens separately?

**Task 4.4: Integration**

Once complete, uncomment the exports in src/utils/index.ts.

Consider integrating the rate limiter with your orchestrator to prevent API throttling during testing.

#### Phase 5: Complete CLI Application

Transform your working prototype into a production-ready CLI tool.

##### Deliverable: CLI with Validation

**File to complete:** src/main.ts

The starter file has detailed TODO comments. Your implementation must:

**Validate Command-Line Arguments:**

- Are all three arguments (owner, repo, prNumber) provided?
- Is prNumber a valid positive integer?
- Exit with helpful error messages if validation fails

**Validate Authentication:**

- Is either ANTHROPIC_API_KEY OR AWS credentials (AWS_ACCESS_KEY_ID + AWS_SECRET_ACCESS_KEY) configured?
- If using AWS, is AWS_REGION set?
- Log which authentication method is being used
- Exit with clear instructions if neither method is configured

**Validate ANTHROPIC_MODEL:**

- Is the model environment variable set?
- Provide helpful error messages showing correct format for both Bedrock and Anthropic API

**Run the Review:**

- Create an Orchestrator instance
- Call reviewPullRequest(owner, repo, prNumber)
- Handle errors gracefully (don't just let stack traces print)

**Generate Reports:**

- Use ReportGenerator to create all three formats (Markdown, HTML, JSON)
- Save to reports/ directory with appropriate filenames
- Log success messages showing where reports were saved

##### Deliverable: Comprehensive Testing

Implement and pass all tests to validate your implementation.

**Task 5.1: Implement Unit Tests**

File to complete: tests/schemas.test.ts

The test file skeleton is provided. You need to implement tests that:

*Test Valid Data:*

- Create valid data objects that match each Zod schema
- Verify `schema.parse(validData)` doesn't throw

*Test Invalid Data:*

- Create invalid data (wrong types, missing fields, invalid enum values)
- Verify `schema.parse(invalidData)` throws ZodError

*Test Edge Cases:*

- Empty arrays
- Boundary values (score of 0, score of 100)
- Optional fields present vs. absent

*Test JSON Schema Export:*

- Verify zodToJsonSchema produces valid JSON schema
- Verify required properties are marked correctly

Run Tests:

```bash
npm test
```

All tests must pass for successful submission.

**Task 5.2: Integration Test**

Test your complete system with a real pull request:

```bash
npm run dev -- octocat Hello-World 1
```

What to Verify:

- [ ] MCP servers connect successfully (check logs)
- [ ] All three subagents are invoked (check logs for Task tool usage)
- [ ] Final report passes Zod validation
- [ ] Three report files are generated in `reports/` directory
- [ ] Reports contain populated data (not empty or undefined)
- [ ] No error messages or stack traces

#### Phase 6: Generate Final Deliverables

**REQUIRED FOR SUBMISSION:** You must generate analysis reports for three specific pull requests from the test repository and submit all 9 report files with your code.

##### Test Repository: airaamane/simple-todo-app

This repository contains three pull requests with realistic code changes that your system will analyze:

- **PR #1**: "add clean code fixture" (merged)
- **PR #2**: "Add search functionality for todos" (open)
- **PR #3**: "Add premium subscription features" (open)

**Task 6.1: Analyze All Three Pull Requests**

Run your system against each PR and verify the reports are comprehensive:

```bash
# PR #1: Clean code fixture
npm run dev -- airaamane simple-todo-app 1

# PR #2: Search functionality
npm run dev -- airaamane simple-todo-app 2

# PR #3: Premium subscription features
npm run dev -- airaamane simple-todo-app 3
```

**Task 6.2: Organize Report Files**

After running all three analyses, you should have 9 report files total (3 PRs × 3 formats each):

```
reports/
├── airaamane_simple-todo-app_1.json
├── airaamane_simple-todo-app_1.md
├── airaamane_simple-todo-app_1.html
├── airaamane_simple-todo-app_2.json
├── airaamane_simple-todo-app_2.md
├── airaamane_simple-todo-app_2.html
├── airaamane_simple-todo-app_3.json
├── airaamane_simple-todo-app_3.md
└── airaamane_simple-todo-app_3.html
```

**Task 6.3: Verify Report Quality**

For each set of reports, verify:

*Content Quality:*

- [ ] JSON report contains populated data (not `undefined` or empty placeholders)
- [ ] Code quality issues are identified with specific file paths and line numbers
- [ ] Test coverage analysis includes specific suggestions for missing tests
- [ ] Refactoring suggestions are actionable and include code examples
- [ ] Overall score is a number between 0-100
- [ ] Summary provides a coherent overview of the PR's quality

*Format Quality:*

- [ ] Markdown report is well-formatted and readable
- [ ] HTML report renders correctly in a browser
- [ ] JSON report is valid JSON (no syntax errors)

*Completeness:*

- [ ] All three report formats exist for each PR
- [ ] All 9 files are present in the `reports/` directory

**Task 6.4: Include Reports in Submission**

**CRITICAL:** When submitting your project, include the entire reports/ directory with all 9 report files. Reviewers will check:

1. That all 9 required files are present
2. That reports contain meaningful analysis (not empty or undefined)
3. That your system successfully analyzed all three PRs

**Tip:** If your reports show significant variance from expected results, verify:

- You're using the correct model (check ANTHROPIC_MODEL in .env)
- Your prompts are providing clear instructions to subagents
- All three subagents are being invoked (check logs)
- The structured output matches the Zod schemas

#### Complete Validation Checklist

Before submitting, verify all deliverables across both Part 1 and Part 2:

**System Configuration**

- [ ] `src/config/mcp.config.ts` exports configurations for GitHub and ESLint MCP servers
- [ ] No hardcoded API keys or secrets in source code
- [ ] Environment validation in `main.ts` detects missing credentials and provides helpful messages

**Subagent Implementation**

- [ ] Three agent definition files exist with clear descriptions
- [ ] Each agent has appropriate tools assigned (least privilege principle)
- [ ] At least one subagent (code-quality-analyzer) includes the `Skill` tool
- [ ] Three prompt files exist with specific instructions for each agent

**Orchestrator Logic**

- [ ] `orchestrator.ts` includes `Task` tool in `allowedTools`
- [ ] All three subagents registered in `agents` array
- [ ] Uses `process.env.ANTHROPIC_MODEL` (not hardcoded)
- [ ] Structured output configured with JSON schema from Zod
- [ ] Result validation using Zod `safeParse`

**Production Utilities**

- [ ] Error handler implements `withRetry` with exponential backoff and jitter
- [ ] Error handler implements `withTimeout` with Promise.race
- [ ] Rate limiter implements all core methods (acquire, canProceed, pruneOldRecords, waitForSlot, waitForRateLimit)
- [ ] Rate limiter correctly tracks requests in a sliding 60-second window
- [ ] Utilities are exported in `src/utils/index.ts`

**CLI Application**

- [ ] `main.ts` validates command-line arguments (owner, repo, prNumber)
- [ ] `main.ts` validates PR number is a positive integer
- [ ] Environment validation checks for authentication (Anthropic API or AWS)
- [ ] Error handling provides helpful messages (not stack traces)
- [ ] Report generation creates all three formats (JSON, MD, HTML)

**Testing**

- [ ] TypeScript compiles: `npm run build`
- [ ] All unit tests pass: `npm test`
- [ ] Integration test succeeds with `octocat/Hello-World` PR #1
- [ ] Generated reports contain meaningful, populated data

**Final Deliverables (REQUIRED FOR SUBMISSION)**

- [ ] All 9 report files present in `reports/` directory
- [ ] Reports for PR #1 (airaamane/simple-todo-app) - 3 files
- [ ] Reports for PR #2 (airaamane/simple-todo-app) - 3 files
- [ ] Reports for PR #3 (airaamane/simple-todo-app) - 3 files
- [ ] All reports contain populated data (not empty or undefined)
- [ ] JSON files are valid JSON
- [ ] Markdown files are well-formatted
- [ ] HTML files render correctly in a browser

#### Troubleshooting

##### Rate limiter not preventing errors

Symptom: Still getting rate limit errors from API

Common Causes:

- Rate limiter not integrated with orchestrator
- acquire() not called before API requests
- release() not called after requests complete
- Limits set too high for your API tier

Solution: Integrate rate limiter by wrapping your orchestrator's query calls:

```typescript
await rateLimiter.acquire(estimatedTokens);
try {
  const result = await orchestrator.reviewPullRequest(...);
  return result;
} finally {
  rateLimiter.release();
}
```

##### Reports contain undefined values

Symptom: JSON reports show undefined or empty arrays for findings

Common Causes:

- Subagents not being invoked (Task tool missing from allowedTools)
- Prompts don't clearly specify output structure
- Structured output validation failing silently

Solution:

- Check logs to verify all three subagents are invoked
- Review prompts to ensure they reference the Zod schemas
- Add more specific examples in prompts

##### Unit tests failing

Symptom: npm test reports failures

Common Causes:

- Invalid test data doesn't match what Zod expects
- Async tests not using await properly
- Test file syntax errors

Solution: Run with verbose output: `npm test -- --reporter=verbose`

##### CLI validation rejecting valid input

Symptom: Valid arguments cause validation errors

Common Causes:

- Off-by-one errors in process.argv indexing (remember: argv[0] is node, argv[1] is script)
- Integer parsing issues (using Number() instead of parseInt())
- Environment variable checks using wrong logic (AND vs. OR)

Solution: Add debug logging to see what values are being checked

#### Hints for Part 2 (Use Sparingly!)

##### Hint 6: Exponential Backoff

```javascript
const backoff = delayMs * Math.pow(2, attempt - 1);
const jitter = Math.random() * 100;
await new Promise(resolve => setTimeout(resolve, backoff + jitter));
```

##### Hint 7: Sliding Window Pruning

```javascript
const oneMinuteAgo = Date.now() - 60000;
this.requestHistory = this.requestHistory.filter(r => r.timestamp > oneMinuteAgo);
```

##### Hint 8: Promise.race for Timeout

```javascript
return Promise.race([
  fn(),
  new Promise((_, reject) =>
    setTimeout(() => reject(new ReviewError('Timeout', ErrorCodes.AGENT_TIMEOUT)), timeoutMs)
  )
]);
```

##### Hint 9: Command-Line Argument Parsing

```javascript
// process.argv = ['node', 'main.js', 'owner', 'repo', '123']
const [owner, repo, prNumberStr] = process.argv.slice(2);
const prNumber = parseInt(prNumberStr, 10);

if (!owner || !repo || !prNumberStr) {
  console.error('Usage: npm run dev -- <owner> <repo> <pr-number>');
  process.exit(1);
}

if (isNaN(prNumber) || prNumber <= 0) {
  console.error('PR number must be a positive integer');
  process.exit(1);
}
```

##### Hint 10: Authentication Validation

```javascript
const hasAnthropicAPI = !!process.env.ANTHROPIC_API_KEY;
const hasAWSCredentials = !!(
  process.env.AWS_ACCESS_KEY_ID &&
  process.env.AWS_SECRET_ACCESS_KEY &&
  process.env.AWS_REGION
);

if (!hasAnthropicAPI && !hasAWSCredentials) {
  console.error('Authentication required. Set one of:');
  console.error('  - ANTHROPIC_API_KEY, or');
  console.error('  - AWS_ACCESS_KEY_ID + AWS_SECRET_ACCESS_KEY + AWS_REGION');
  process.exit(1);
}

console.log(`Using ${hasAnthropicAPI ? 'Anthropic API' : 'AWS Bedrock'} authentication`);
```

#### Success!

Once all validation checkpoints pass and you have all 9 report files, you've successfully built a production-ready multi-agent code review system!

Your implementation demonstrates:

- **Multi-agent orchestration** using Claude Agent SDK
- **External integrations** via Model Context Protocol
- **Structured outputs** with Zod validation
- **Production practices** like error handling, rate limiting, logging, and testing
- **Real-world AI engineering skills** applicable to industry

This is a portfolio-quality project showcasing your expertise in agentic AI systems.

---

### Project Rubric

Use this project rubric to understand and assess the project criteria.

#### System Configuration

| Criteria | Submission Requirements |
|----------|------------------------|
| Setup environment variables and manage authentication securely | The project reads sensitive credentials (API keys, GitHub tokens) from environment variables (process.env) and does not contain hardcoded secrets in the source code.<br><br>The application validates the presence of required environment variables (e.g., GITHUB_TOKEN, ANTHROPIC_API_KEY or AWS credentials) on startup in src/main.ts or src/config/env.ts. |
| Configure MCP servers to enable external tool integration | The src/config/mcp.config.ts file exports configurations for both the GitHub MCP server and ESLint MCP server.<br><br>Each configuration includes:<br>• The transport type (stdio)<br>• The correct command (npx)<br>• The appropriate arguments (e.g., -y, @modelcontextprotocol/server-github for GitHub)<br>• Required environment variables (e.g., GITHUB_PERSONAL_ACCESS_TOKEN mapped from GITHUB_TOKEN) |

#### Subagent Implementation

| Criteria | Submission Requirements |
|----------|------------------------|
| Define specialized subagents with distinct roles and responsibilities | Three distinct agent definitions exist in src/agents/: code-quality-analyzer.ts, test-coverage-analyzer.ts, and refactoring-suggester.ts.<br><br>Each agent is defined using the AgentDefinition type (or equivalent SDK structure) with a clear description field that helps the orchestrator understand when to use it.<br><br>The model property for subagents is set to 'inherit' (or a specific model is justified), and appropriate tools (e.g., file reading, web search) are assigned to the agents that require them.<br><br>The Tools property for the subagents includes Skill tool. This allows the subagents to read from Claude skills library. |
| Design specific prompts for each subagent to ensure structured analysis | Prompt templates are created in src/prompts/ for all three subagents.<br><br>The prompts explicitly instruct the agents on their specific focus areas (e.g., the Code Quality prompt mentions security/performance; Test Coverage mentions assertions/gaps).<br><br>The prompts reference the expected output structure or Zod schema requirements to ensure the orchestrator can parse the response. |
| Integrate Claude Skills for specialized code analysis | At least one subagent is configured to invoke Claude Skills from the .claude/skills/ directory.<br><br>The skills invoked are appropriate for the agent's analysis tasks (e.g., javascript-best-practices, typescript-patterns, python-code-review, or security-analysis for code quality analysis).<br><br>The agent's prompt or configuration includes instructions on when and how to leverage skills during analysis. |

#### Orchestrator Logic and Workflow

| Criteria | Submission Requirements |
|----------|------------------------|
| Implement the main orchestrator to coordinate multi-agent execution | The main orchestrator agent in src/orchestrator.ts implements a class or function that utilizes the Claude Agent SDK's query (or equivalent unstable V2 client) method.<br><br>The orchestrator is configured with the allowedTools derived from the connected MCP servers (GitHub/ESLint).<br><br>The orchestrator is configured with the Task tool, this is an out of the box tool that spawns subagents.<br><br>All three subagents are registered in the agents array of the query configuration.<br><br>The orchestrator prompt (src/prompts/orchestrator.prompt.ts) explicitly instructs the model to fetch PR data and then invoke the subagents. |
| Aggregate and validate agent results into a structured report | The orchestrator aggregates findings from the subagents into a single data structure that matches the ReviewReport Zod schema.<br><br>The orchestrator.ts logic uses the outputFormat option with zod-to-json-schema to enforce the final JSON output structure (accept alternative validation schemas, i.e. non-Zod).<br><br>The system handles potential failures gracefully (e.g., if one agent fails, the report is still generated, or a clear error is thrown). |

#### Production Deliverables

| Criteria | Submission Requirements |
|----------|------------------------|
| Generate comprehensive review reports in multiple formats | The src/main.ts file successfully invokes the ReportGenerator to create three distinct files in the reports/ directory: report.json, report.md, and report.html.<br><br>The generated reports contain data populated from the agents' analysis (e.g., lists of issues, test coverage, refactoring suggestions). |
| Verify system functionality through testing | Unit tests in tests/ are implemented and pass (npm test exits successfully).<br><br>The tests cover at least the Schema validation (ensuring the Zod schemas accept valid data) and basic utility functions.<br><br>The submission includes evidence (in code logic or comments) that the system handles the integration test case (fetching a real PR, e.g., octocat/Hello-World). |
| Implement error handling with retry logic and timeout wrappers | The src/utils/error-handler.ts file is complete with implementations of withRetry and withTimeout functions.<br><br>The retry function implements exponential backoff to handle transient failures.<br><br>The timeout function limits operation duration and prevents hanging requests.<br><br>Error handling utilities are integrated where appropriate (e.g., orchestrator, API calls). |
| Implement rate limiting to prevent API throttling | The src/utils/rate-limiter.ts file is complete with working rate limiter implementation.<br><br>The rate limiter tracks requests and tokens in a sliding time window.<br><br>Core methods (acquire, canProceed, pruneOldRecords) are implemented.<br><br>The system respects configured limits for requests per minute, tokens per minute, and concurrent requests. |
| Implement CLI entry point with argument validation and error handling | The src/main.ts file parses command-line arguments (owner, repo, PR number) from process.argv<br><br>The application validates that all three arguments are provided and exits with a usage message if any are missing<br><br>The application validates that the PR number is a valid positive integer<br><br>The main.ts instantiates the Orchestrator, calls reviewPullRequest(), and invokes ReportGenerator to save all three report formats<br><br>Error messages are user-friendly and actionable (not raw stack traces or error objects)", |

#### Code Quality and Best Practices

| Criteria | Submission Requirements |
|----------|------------------------|
| Write code that is readable, type-safe, and modular | The code uses TypeScript features correctly (interfaces, types) and avoids excessive use of any.<br><br>Variable and function names are descriptive and follow standard conventions (camelCase).<br><br>The project structure is organized, with clear separation between agents, config, prompts, and main logic. |

#### Suggestions to Make Your Project Stand Out

- **Automated PR Commenting:** Enhance the orchestrator to not just generate a local report, but actually post the summary as a comment on the GitHub Pull Request using the MCP GitHub tool.
- **Interactive CLI:** Improve the user experience in main.ts by adding a progress bar (e.g., using ora or cli-progress) that updates as each subagent completes its task, giving the user visibility into the "thinking" process.
- **Regression Testing Suite:** Implement a robust evaluation pipeline using a "golden dataset" of PR snapshots with known issues, asserting that your agents consistently detect specific bugs (like SQL injections) to prove reliability.
- **Agent Execution Traces:** Embed a generated Mermaid.js sequence diagram into the final report that maps out exactly which tools each agent triggered and in what order, offering transparency into the AI's decision-making flow.

---

## VIDEO TRANSCRIPTS — STATUS

Written course materials for **Lessons 1–6** are complete in this file, including all five project pages (Project Overview, Environment Setup, Instructions: Core Deliverables, Instructions: Production Ready & Final Deliverables, and Project Rubric).

The classroom renders several checklists as unchecked HTML checkboxes, which copy out of the page as empty text. Those five checklists were recovered from the live classroom and from screenshots, and are reproduced here as Markdown task lists: **Success Criteria** (Project Overview), **Phase 1-3 Validation Checkpoint** (Part 1), and **Task 5.2 What to Verify**, **Task 6.3 Verify Report Quality**, and **Complete Validation Checklist** (Part 2).

**9 video transcripts are inserted**, each under a `#### Video Transcript` heading at the exact point in the lesson where it belongs. They were reflowed from spoken text into readable paragraphs, with obvious speech-to-text garbles lightly corrected (for example "Cloud Agent STK" → "Claude Agent SDK", "written exceptions equals true" → "`return_exceptions=True`", "Async IO.gather" → "asyncio.gather", "shiny block between PIs three and four" → "shiny blob between pins 3 and 4", "the slider reflow nozzle" → "the solder reflow nozzle", "a test tool" → "a Task tool", "we haven't hit the gap" → "we haven't hit the cap", "production grate systems" → "production-grade systems", "look for box, security issues" → "look for bugs, security issues").

### ✅ Inserted (9)

| Lesson | Video |
|--------|-------|
| 2 | Multi-Agent Architecture |
| 2 | Advanced Orchestration Patterns |
| 3 | Demo: Coordinating Multiple Specialized Agents |
| 3 | Exercise Solution: Sales Opportunity Qualification |
| 4 | Project intro: Hub-and-Spoke / BrightCircuit |
| 4 | Solution: Define the Coordinator and Four Scoped Subagents |
| 4 | Solution: Spawn Subagents in Parallel with Scoped Context |
| 4 | Solution: Pass Structured Outputs Between Agents with Pydantic Handoff |
| 4 | Solution: Add a Bounded Iterative Refinement Loop |

This matches the subtitle archives exactly: `M02` holds 2 `.srt` files, `Orchestrate_Multi-Agent_Systems` holds 2, and `M04` holds 5. Nothing is missing.

### Pages with no transcript

These pages carry no video transcript in the course. Each introduces its demo in prose and then moves straight to the next section, so there is nothing to insert.

| Lesson | Page |
|--------|------|
| 4 | Hub-and-Spoke Multi-Agent Systems with Scoped Subagents |
| 4 | Spawning Subagents in Parallel with Scoped Context |
| 4 | Pydantic-Validated Handoffs Between Agents |
| 4 | Bounded Iterative Refinement Loops |
| 5 | Every page — the deterministic-hooks module has no subtitle archive at all |

### Source artifacts, reproduced as-is

- The Lesson 4 structured-handoff section is followed in the source by a bare breadcrumb line, *"Build a Hub-and-Spoke Multi-Agent System - Solution: Pass Structured Outputs Between Agents with Pydantic Handoff."* It is kept here in italics.
- The Lesson 3 demo transcript says both `createResearcherAgent` and `createResearchAgent` for the same factory function. Both are transcribed as spoken.

