# Harness Engineering with Claude and Claude Code - Complete Course Materials

---

## LESSON 1: Introduction to Harness Engineering with Claude and Claude Code

### Welcome to Harness Engineering with Claude and Claude Code

AI models are powerful on their own, but the systems that put them to work in production — the loops, the tools, the context strategies, the configuration — are what turn a model into a reliable product. We call that work harness engineering, and it's what this course is about.

In this course, you'll move from choosing the right Claude model for a job to standing up complete, tested systems. You'll write real code, run it against real test suites, and finish with a capstone where you operate and defend four working systems end to end.

### What You'll Build

A stop-reason-driven agentic loop — a claims-intake agent whose control flow is driven entirely by the model's stop_reason, with a disciplined tool kit and an anti-pattern audit.
A long-conversation context strategy — a retail support copilot that stays affordable by pruning tool output, pinning case facts, and compressing resolved segments under a coherent token budget.
A configured Claude Code harness — a multi-surface monorepo team setup with a layered CLAUDE.md hierarchy, path-scoped rules, a custom slash command, and a forked-context skill.
A multi-shift orchestration system — a Layer 3 quality-monitoring system that runs fresh each shift, keeps state tiny through tiered storage, recovers from crashes, and forks state for hypothesis exploration.

Along the way you'll select Claude models by weighing intelligence, speed, and cost; design agent architectures around the perceive–reason–act loop; build production agents with the Claude Agent SDK; and author reusable Claude Skills. The final project ties all four systems together.

### Two Languages, One Set of Skills

You write TypeScript in some lessons and Python in others. This is on purpose.

Harness engineering is about patterns, not syntax. A stop-reason loop, a tool schema, a context budget, or a configuration hierarchy are the same idea in any language. Claude's building blocks work the same way in both. The Claude API, the Claude Agent SDK, and Claude Code all ship in TypeScript and in Python. The method names barely change. Write the same loop in each language and the pattern stands out, because the syntax around it is all that moved.

Two languages also matches industry. AI teams rarely use one language.

- App and front-end tooling often uses TypeScript.
- Data, ML, and backend agent services often use Python.

If you only know one language, you can only work on half of the stack.

Here is the split across the course:

- **TypeScript**: the foundational lessons. You select models, build with the Claude Agent SDK, configure Claude Code, and author Claude Skills.
- **Python**: the project modules and the capstone. You build the agentic loop, the context strategy, the multi-surface configuration, and the orchestration system.

You do not need to be fluent in both. The prerequisites list the level assumed. When a language is unfamiliar, ask Claude Code in your workspace to explain it.

### Prerequisites

Before starting this course, you should be comfortable with the following. You don't need to be an expert in any of them — a working familiarity is enough.

#### Programming

- **Python.** You can read and write basic Python — functions, classes, modules, and virtual environments (venv, pip). Most of the hands-on modules and the capstone project are written in Python.
- **JavaScript or TypeScript.** You can read and write basic TypeScript, including async/await, modules, and typed function signatures. Several of the foundational lessons use TypeScript with the Claude Agent SDK.
- **Node.js and npm.** You can install dependencies, run scripts, and navigate a workspace-based repo.

#### Tooling

- **Command line.** You're comfortable running commands in a terminal (macOS, Linux, or WSL on Windows).
- **Git.** You can clone a repo, create branches, and commit changes.
- **A code editor** such as VS Code.

#### AI concepts

- **General experience using an LLM** (Claude, ChatGPT, or similar) as a user. You don't need prior experience building with LLMs — that's what this course teaches.
- **Basic understanding of APIs** (requests, responses, API keys)

### Course Workspaces, Resources, and Repositories

Two sets of resources are provided with this course:

- A Claude API Key with a budget.
- A Claude Code Workspace.

Instructions for accessing these resources are on the following pages.

Everything you need to complete this course runs in a browser-based Vocareum workspace and the Udacity workspaces.

#### Vocareum Workspace

A full VS Code environment with course code, exercises, and your Claude API key already loaded. You don't have to install anything to do the coursework. The next two pages walk you through opening the workspace and using the bundled Claude API key.

#### Udacity Workspaces

Full VS Code environments with course code and exercises. You can use the Claude API Key with the Udacity Workspaces. Instructions for accessing the Claude API key are on the following pages.

### Course Repositories

The course code is also published on GitHub, in case you'd like to browse it, run it locally, or refer back to it:

- **Agentic Engineering with Claude Code** (opens in a new tab) — the foundational lessons' warm-up, demo, exercise, and solution code (model selection, agentic architecture, the Claude Agent SDK, and Claude Skills).
- **Claude AI Engineer: Harness Engineering** (opens in a new tab) — the project and capstone code for the harness-engineering modules (the agentic loop, context strategy, Claude Code configuration, and orchestration systems).

If you do run anything locally, you'll need your own Claude API key, see the API key page that follows.

Claude Code is only running in the Vocareum Workspace. To work on the code in the Udacity workspaces with Claude Code, Git Clone the https://github.com/udacity/cd15315-Claude-AI-Engineer-Harness-Engineering (opens in a new tab) repository into the Vocareum workspace.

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

### Exercise: Getting Started with your Workspace

#### In this exercise, you will:

Familiarize yourself with the Vocareum workspace, the Claude Code CLI, and the Claude Agent SDK—the core tools you will use throughout this course. You will explore your development environment, interact with an AI assistant directly from your terminal, and run your first agentic script.

This hands-on activity will ensure you are comfortable navigating the tools required for upcoming lessons.

#### Access the workspace

From the Cloud Resources tab and navigate to the lesson-00-warm-up/exercise/starter folder to find your starter code. If you want to run the code locally, you can also find it on GitHub.

#### Exercise Goal

Your goal is to successfully navigate the workspace, verify your pre-configured environment, use the Claude Code CLI to interactively explore the repository, and execute a TypeScript program that utilizes the Claude Agent SDK to accomplish the exact same task programmatically.

#### Requirements

To complete this exercise, you will interact with the following pre-configured elements:

- Vocareum Workspace: The browser-based IDE where your course work happens.
- Terminal: Located at the bottom of your workspace, used for running commands.
- Environment Variables: Your ANTHROPIC_API_KEY and ANTHROPIC_BASE_URL are already set up for you. Some exercises also set an ANTHROPIC_MODEL to pick which model runs.

#### Setup and Authentication

Good news! In this learning environment, your setup and authentication are handled automatically. You do not need to configure any API keys or install core Node.js tools, so you can focus entirely on learning.

#### Instructions

Work through these four steps using the terminal and the file explorer in your workspace.

##### Step 1: Explore the Vocareum Workspace

Open the terminal at the bottom of your screen and verify your environment runtimes by running:

```bash
# Check Node.js and TypeScript runner versions  
node --version  
npx tsx --version

# Confirm the repo structure  
pwd  
ls
```

##### Step 2: Inspect Environment Variables

Confirm that your required API key and model configurations are injected into your environment:

```bash
printenv | grep -E "ANTHROPIC|CLAUDE"
```

You should see ANTHROPIC_API_KEY and ANTHROPIC_BASE_URL (and ANTHROPIC_MODEL if the current exercise sets one).

##### Step 3: Run Claude Code

Launch the interactive AI CLI to explore the repository directly from the terminal:

- Type `claude` in the terminal to start the session.
- Ask it a question: "Explain what this repository is about by reading the top-level package.json"
- Try a follow-up question: "List all the lesson topics in this repo"
- Type `/exit` or press Ctrl+C to leave the session.

##### Step 4: Run a Claude Agent SDK Script

Replicate the CLI's file-reading task programmatically.

- Open `lesson-00-warm-up/exercise/starter/src/hello-agent.ts` and notice how it imports query and gives Claude a file-reading tool.
- Install the specific dependencies for this warm-up:

```bash
npm install --workspace lesson-00-warm-up/exercise/starter
```

- Execute the code to see the SDK in action (see "Run Your Code" below).

#### Run Your Code

To run the Agent SDK script from Step 4, navigate to the correct directory and run the start command:

```bash
cd lesson-00-warm-up/exercise/starter  
npm start
```

Compare the output in your terminal to the answers you received from the Claude Code CLI in Step 3.

#### Success Criteria

You have successfully completed the exercise when:

- You have successfully executed basic navigation commands in the terminal (node --version, ls, etc.).
- You have verified the presence of your Claude API environment variables.
- You have launched the claude CLI, prompted it to read your files, and received a summary of the repository.
- The hello-agent.ts script runs without errors and outputs an AI-generated description of the repository using the Agent SDK.

#### Summary

This exercise introduced you to your core toolset. You learned how to navigate the Vocareum workspace and verified your pre-configured Environment variables. You experienced Claude Code, an interactive CLI that acts as a knowledgeable pair-programming partner. Finally, you ran your first script using the Claude Agent SDK, demonstrating how a few lines of TypeScript can give Claude the exact same file-reading tools and tasks that power the CLI under the hood. You're now ready to move on to the first lesson!

### What's Next

Your workspace is ready, your Claude API key is wired up, and you've run your first agent. Next, you'll start making real engineering decisions — beginning with the model itself.

In the next lesson, Introduction to Claude 4 Model Architecture, you'll meet the Claude 4.5 model family and learn to weigh the trade-offs between intelligence, speed, and cost so you can match the right model to each job. From there, the course builds toward designing agent architectures, building production agents with the Claude Agent SDK, and engineering the harnesses that hold them together.

See you in Lesson 2.

---

## LESSON 2: Introduction to Claude 4 Model Architecture

### Lesson 2a: Claude 4.5 Model Family

#### Video Transcript

You are building an AI app, and you open the Anthropic docs, and you see three choices: Haiku, Sonnet, or Opus, and they all say Claude 4.5. What is the real difference? You might even wonder if it matters which one you pick. Here's the thing. It matters a lot. Picking the wrong one could mean your app is too slow for your users, way too expensive to run, or just not smart enough to do the job you needed to do.

Think of the Claude 4.5 family as three specialized tiers of the same powerful architecture. Your job is to pick the right balance of intelligence, speed, and cost for what you're building. Each one is a tool for a different job.

First up is Haiku, the sprinter of the family. It's the fastest and most cost-effective model. You would use it for high-volume tasks where you need an answer, and you need it right now. Consider a chat application. You could use Haiku for quick and simple tasks like moderating comments or categorizing user questions in real time. It's built for speed and efficiency, giving your users instant feedback.

Next is Sonnet, your reliable workhorse. It offers a fantastic balance between intelligence and speed. For most applications you build, you'll find Sonnet is the best starting point — your go-to default. What does that look like? You'd use it for drafting professional emails, summarizing long documents, or handling your everyday coding tasks. It's the perfect all-rounder for your production workloads.

Finally, we have Opus, the strategist. This is the most powerful model, built for your most complex challenges. You trade some speed for maximum brain power, which is exactly what you need sometimes. You save Opus for the heavy lifting. Think about designing new software architecture, performing deep financial analysis, or helping you develop a long-term business strategy. It's for tasks needing deep multi-step reasoning.

Why do you need three models? Let's use a weather service app as an example. Some tasks your app handles are simple, like classifying a sunny day alert. That's straightforward. But other tasks are much harder. What about analyzing a hurricane's trajectory and its potential impact on a city? That requires a completely different level of analytical power and understanding.

You wouldn't use your most powerful and expensive tool for the simplest job. Haiku is perfect for processing millions of those simple sunny-day alerts. It's fast and cheap. But for complex severe-weather warnings, you need the analytical power of Opus. It can examine multiple data sources, understand historical trends, and provide a detailed forecast. Using Haiku here just wouldn't work.

#### Reference Material

#### The Claude 4.5 model family offers a spectrum of powerful AI models

Each tier is designed with a specific balance of intelligence, speed, and cost. Selecting the appropriate model is a critical decision that directly impacts an agent's performance, user experience, and operational cost when building with the Claude Agent SDK.

#### The three tiers of claude 4.5

The model family is structured into three tiers. Each shares the same underlying architecture but is optimized for different purposes.

##### Claude 4.5 Haiku: The sprinter

Haiku is the fastest and most cost-effective model in the Claude 4.5 family. Its design prioritizes speed and efficiency. This makes it suitable for applications that require near-instant responses or must handle a high volume of requests affordably.

Common applications for Haiku include:

- Real-time content moderation
- Quick customer service chat responses
- Categorizing user input or support tickets

##### Claude 4.5 Sonnet: The workhorse

Sonnet provides a strong balance between high intelligence and impressive speed. It is engineered to be a reliable and versatile model for a wide array of enterprise and production workloads. For many applications, Sonnet is the recommended starting point due to its balanced capabilities.

Common applications for Sonnet include:

- Summarizing long documents or articles
- Drafting professional communications like emails
- Assisting with everyday coding tasks

##### Claude 4.5 Opus: The strategist

Opus is the most intelligent and powerful model in the family. It is built to handle highly complex tasks that demand deep reasoning, analysis, and sophisticated problem-solving. While it is not as fast as Haiku or Sonnet, its advanced cognitive abilities make it the right choice for the most challenging problems.

Common applications for Opus include:

- Conducting in-depth financial analysis
- Developing complex business or marketing strategies
- Designing new software architectures

#### Matching the model to the task

The existence of three distinct models allows for efficient resource allocation. It is not practical or cost-effective to use the most powerful model for every simple task.

Consider an automated weather agent.

- For simple, high-volume tasks like classifying a "sunny day" weather alert, Haiku is the appropriate choice. It can process millions of these requests quickly and at a low cost.
- For a complex task like analyzing a hurricane's trajectory and its potential economic impact, the deep analytical power of Opus is required. It can synthesize data from multiple sources and perform the multi-step reasoning needed for an accurate forecast.

By matching a model's capabilities to a task's complexity, an agentic application can operate with maximum efficiency, performance, and cost-effectiveness.

#### Key terms

- **Claude 4.5 Haiku**: The fastest, most compact model for near-instant responsiveness.
- **Claude 4.5 Sonnet**: A balanced model offering a blend of intelligence and speed for most enterprise workloads.
- **Claude 4.5 Opus**: The most powerful model for tasks requiring a high degree of intelligence and complex reasoning.

#### Summary

The Claude 4.5 Family

The Claude 4.5 family consists of three distinct models built on the same architecture, each optimized for a different balance of intelligence, speed, and cost.

- Haiku is the fastest and most cost-effective model, designed for high-volume, real-time tasks.
- Sonnet is the balanced workhorse, offering a strong mix of intelligence and speed for most production workloads.
- Opus is the most powerful model, built for highly complex tasks that require deep, multi-step reasoning.

---

### Lesson 2b: Trade-offs in the Claude 4.5 Model Family

#### Video Transcript

We have been discussing the performance of models in the Claude 4.5 family among three different dimensions: price, speed, and intelligence. Let us now make this discussion concrete by talking about benchmarks and trade-offs.

The performance differences between different models aren't just a feeling — they are measurable. Coding tests like SWE-bench, which test real-world software problems, are a good proxy for the model's intelligence. You can see a clear ranking in capability between the models here. Opus 4.5 is the first model to break 80%, while Sonnet 4.5 was the best coding model at launch. Haiku 4.5 is smaller and hence cheaper, but still provides near-frontier performance.

But intelligence isn't the whole story — what about speed? For your users, latency is a huge deal. A slow, laggy response can ruin the experience in your application. You can feel this in your app's responsiveness. Haiku is incredibly fast, generating text almost instantly. Sonnet is quick, and Opus is more purposeful, taking its time to form a complete thought.

One measure of speed is the number of tokens a model can output per second. Here, we can see that Haiku's fast responses at approximately 150 tokens per second feel almost real-time. While Sonnet is slower than Haiku, it still feels snappy at approximately 63 tokens per second. Finally, Opus is the slowest of them all at 15–25 tokens per second.

Another factor that influences how fast a model feels is its latency — that is, the amount of time the model takes to produce its first output token. For this metric, a smaller value makes the model feel faster. Haiku provides near-instantaneous responses at less than 0.5 seconds. Sonnet has a quick start-up, but is still slower than Haiku at roughly 1.8 seconds. Whereas Opus thinks and on average takes 3–5 seconds to respond.

Finally, we look at cost. Pricing for these models is based on tokens. You'll see Opus can be five times more expensive than Sonnet, which itself is about three times more than Haiku. This brings you to the key trade-off you'll always be making: balancing intelligence against cost and speed. As you climb the ladder from Haiku to Opus for more power, you also increase the cost and response time.

A few cents might not sound like much, but what happens at scale? Consider processing one million support tickets a month. If you use the most expensive model for every ticket, your cost can balloon unexpectedly. Here's the amazing part: by intelligently routing simple tickets to Haiku, moderate ones to Sonnet, and only the toughest to Opus, you can get massive savings. This is called smart routing. For example, a simple password-reset ticket goes to Haiku. A request to summarize a customer's history goes to Sonnet. Only a complex bug report needs Opus. This approach can often cut your cost by 80% or more.

How do you decide? Think about it like hiring for a role. You wouldn't bring in a senior architect to change a light bulb, and you wouldn't ask an intern to design your system architecture. Match the talent to the task. When a new task comes in, assess what it actually requires. Simple classification — that's entry-level work, Haiku handles it. Detailed analysis with nuance — mid-level, Sonnet is your pick. Complex strategic reasoning across multiple domains — that's senior talent, bring in Opus.

Let's bust a common myth. You might think bigger is always better, but for simple tasks, Haiku is just as good and much faster. Using Opus for a simple classification is like using a sledgehammer to hang a picture. Another myth is that cost is the only difference. As you have seen, latency can completely change your user's experience. A fast, cheap answer from Haiku is often better than a slow, expensive one from Opus for many use cases.

Here's the key mental shift: stop thinking of model choice as just a setting. You should treat model selection as a basic part of your system's architecture. Different parts of your app can and should use different models. Ultimately, this all comes down to a classic principle — using the right tool for the job. You match the model's capability to the task's complexity. That is how you build applications that are intelligent, efficient, and scalable.

#### Reference Material

#### Understanding the trade-offs

Choosing a model from the Claude 4.5 family involves balancing three factors: intelligence, speed, and cost.

The Claude 4.5 model family offers a range of options, each with a different balance of performance characteristics. Choosing the right model for a specific task involves understanding and navigating the trade-offs between three core dimensions: intelligence, speed, and cost.

##### The three dimensions of model performance

Every model can be evaluated along three primary axes:

- **Intelligence**: This refers to the model's capability to perform complex reasoning, understand nuance, and handle difficult, multifaceted tasks. Performance on benchmarks like SWE-bench, which tests real-world coding problems, serves as a good proxy for a model's intelligence.
- **Speed**: This is measured by latency, which is the time it takes for the model to generate a response. Low latency is crucial for creating a responsive and positive user experience in real-time applications. High latency can make an application feel slow and unresponsive.
- **Cost**: The price of using a model is typically calculated based on the number of tokens (pieces of words) in the input and output. The cost per token can vary significantly between models.

##### The model hierarchy and its trade-offs

The Claude 4.5 family presents a clear hierarchy, allowing for a choice based on the specific needs of an application.

- **Claude 4.5 Haiku**: The fastest and most cost-effective model in the family. It is best suited for simple, high-volume tasks where near-instantaneous responses are critical.
- **Claude 4.5 Sonnet**: A balanced model that offers a strong mix of intelligence, speed, and cost. It is a capable choice for many enterprise workloads, such as data analysis and summarization.
- **Claude 4.5 Opus**: The most intelligent and powerful model. It excels at complex, open-ended tasks that require deep reasoning. This power comes at a higher cost and with greater latency compared to the other models.

The fundamental trade-off is clear: as a model's intelligence increases from Haiku to Opus, its cost and latency also tend to increase.

##### Strategic model selection with smart routing

Instead of choosing one model for all tasks, a more effective approach is to use a multi-model strategy. This involves dynamically choosing the best model for each individual task, a technique known as smart routing.

Think of it like hiring for different roles within a company. A simple, repetitive task does not require a senior expert, just as a complex strategic decision should not be left to an intern.

- Simple tasks like basic classification or answering frequently asked questions can be routed to Haiku.
- Moderately complex tasks such as summarizing a customer conversation can be handled by Sonnet.
- Highly complex tasks that demand deep analysis, like troubleshooting a multi-system bug report, should be sent to Opus.

By matching the model to the task's complexity, applications can operate efficiently. This approach can lead to significant cost savings—often 80% or more—while ensuring both high performance on complex tasks and rapid responses for simple ones.

##### Common misconceptions

Two common myths can lead to inefficient model usage:

- **"Bigger is always better."** For simple tasks, a less powerful model like Haiku is often just as effective as Opus but provides the answer much faster and at a lower cost. Using an overly powerful model for a simple job is inefficient.
- **"Cost is the only difference."** Latency has a direct impact on the user experience. For many interactive applications, a fast answer from a less-powerful model is far better than a slow answer from a more powerful one.

Ultimately, model selection should be treated as a core part of an application's architecture. By using the right tool for the job, it is possible to build applications that are intelligent, scalable, and cost-effective.

##### Key terms

- **Smart routing**: A technique where incoming tasks are automatically directed to the most appropriate AI model based on the task's complexity, optimizing for cost, speed, and performance.
- **Latency**: The delay between a user's request and the AI's response. Lower latency results in a faster, more responsive user experience.
- **Tokens**: The basic units of text that AI models process. Models are priced based on the number of tokens in the input (prompt) and the output (completion).

##### Summary

Choosing a model from the Claude 4.5 family involves balancing three factors: intelligence, speed, and cost. A model's speed is measured by its latency, or the time it takes to respond. The models exist on a spectrum:

- Haiku is the fastest and most affordable, suited for simple tasks.
- Sonnet offers a balance of all three dimensions for general-purpose use.
- Opus provides the highest intelligence for complex reasoning but at a greater cost and with higher latency.

As a model's intelligence increases, so do its cost and response time.

---

## LESSON 3: Select Claude 4 Models with Claude API

### Demo: Claude Model Selection

You are ready to move beyond one-size-fits-all AI and start building smarter, more efficient applications. In the real world, not all problems are created equal. Some require instant, simple answers, while others demand deep, careful thought. Using the most powerful AI model for every single task is not just inefficient—it can be expensive and slow.

This module introduces a more strategic approach. You will learn how to choose the right tool for the job.

### Why model selection matters

Imagine you are building an automated customer support system that needs to handle thousands of requests.

- A simple password reset request should be handled instantly and cheaply.
- A complex billing inquiry needs more careful analysis.
- A critical, system-wide outage report requires the most advanced reasoning to understand the impact and suggest a plan.

By intelligently matching the task's complexity to the right model, you can create a system that is fast, powerful, and cost-effective. This is the foundation for building professional-grade AI solutions that can operate at scale.

### What you will learn

In this module, you will be introduced to the Claude 3 model family. You will explore how each model—Haiku, Sonnet, and Opus—has unique strengths, much like a team of specialists. You will learn to identify the complexity of a task and select the model best suited for it.

### Demo: Claude Model Selection

In this demonstration, you will explore how to select the most appropriate Claude model for different tasks. Choosing the right model is a critical skill for balancing performance, speed, and cost in your applications.

You will work with a scenario involving a weather notification service that processes thousands of alerts daily. Some alerts are simple updates that require fast, inexpensive processing, while others are severe warnings that need more detailed analysis. This demo shows how to use the Claude 3 model family—Haiku, Sonnet, and Opus—to handle these different levels of complexity efficiently.

#### Key Terms

- **Haiku**: The fastest and most compact model, designed for near-instant responsiveness and simple tasks like classification or routing.
- **Sonnet**: A balanced model that offers a strong combination of performance and speed, suitable for the majority of enterprise workloads like data extraction and analysis.
- **Opus**: The most powerful model, designed for highly complex, multi-step reasoning and tasks requiring deep analysis and understanding.

#### Video Transcript

Welcome to the first demo of this course. In this demo, we will build a weather notification service that processes thousands of alerts daily and needs to classify them. Some are simple, some are more complex, some require reasoning, etc. We will use Claude to do that.

Now, before we begin, I want to talk to you about the different flavors of Claude that exist. There's Claude Haiku, there is Claude Sonnet, and there is Claude Opus. What do these mean? Claude Haiku is our cheapest and fastest model. The price for a million tokens is about $1. If you compare with Sonnet, that's $3, and then for Opus, that's $5 for a million tokens in input; and then for output, that's $5, $15, and $25, respectively. Haiku is fast and cheap. Sonnet is the most balanced, the one you would use day-to-day. Opus is the most capable, the one that has reasoning baked in, the one that accepts an effort parameter — could be low, medium, or high — depending on how much you want this model to work.

The second file I want to talk about is sample-alerts.ts. This is where I have some weather alerts. Some are simple, like the temperature, sunny skies, light breeze; a moderate alert, that's a severe thunderstorm, some more details in there. Then I have a complex alert, which is something like a multi-hazard weather advisory, complex weather system approaching, and things like that that we want to analyze. Now, for each of these, we will use a different model. We will use Haiku for the simple one, we will use Sonnet for the moderate one, and we'll use Opus for the more complex one, and we will see and compare how these models fit.

In my index.ts here, again, a weather service — the first thing I will do after importing dotenv config is initialize my Anthropic client. This is your entry point to Anthropic model APIs. The only thing you need to make this work is the Anthropic API key, which comes bundled in with your workspace, so you don't really need to do anything extra there.

The second thing I want to define is this function in line 28, which is callClaude. This is basically just a wrapper around what the API gives you. These lines here are what the API actually is. The raw response would be client.messages.create, and you'd pass in a model, you'd pass in the max tokens just to control the amount of tokens that the model uses, a system prompt, and the message history. So far, straightforward. What we do is we add a start and end timer just to time the response, how long it takes for each model, and we add a cost calculator with a helper function called calculateCost. It takes the input tokens and output tokens, and based on the price we saw earlier and the model, we estimate the cost of the operation. We return all of that.

Now, what I want to do is test the models by calling this function. The first test will be Haiku. The second test will be Sonnet, and the third test will be Opus. For Haiku, I have a very simple system prompt here in line 64. It's just classify whether it's low, medium, high, or critical. Then I'll call the callClaude function with Haiku as the model ID, the system prompt, which we just saw, and a simple alert. I'll log the result. I'll log the stats as well, using a helper function that I have in my helpers.ts. I'll do the same for Sonnet, and I'll do the same for Opus. For Sonnet, I have a slightly different system prompt here, and I have a slightly different system prompt for Opus as well. Then we will compare how each of these reasons about and analyzes our alerts.

Now let's run this. To run this, first navigate to your demo folder, lesson-01-model-selection into demo, and then npm run start.

Here a couple of things jump out straight away — that Haiku already finished. Haiku is extremely fast. It's perfect for simple tasks. Let me just scroll back to it. It took less than two seconds to analyze the simple warning, used about 140 tokens, and a fraction of a dollar here in cost.

Now, for Sonnet — Sonnet is also pretty straightforward. It's also fast in a way. Slower than Haiku, but fast in the grand scheme of things. Now, as you can see, there's more detail. There's more in-depth analysis going on here with Sonnet. It took about 5.7 seconds, used about 350 tokens. Again a fraction of a dollar, but considerably more than Haiku.

In Step 3, we call Opus for complex reasoning. As you can see here, the nature of the response or the level of detail and the level of depth in the response — the phase-by-phase timeline, the risk assessment, the recommendations — you see Opus is clearly the more capable model of the three. It's also significantly slower than the other two. It took about 20 seconds in my test here, about 1,000 tokens, again a fraction of a dollar, but significantly more than Haiku and Sonnet.

That is model selection in action. The idea is to match your task with the flavor of Claude that you want to use. If you want reasoning, you use Opus. For a day-to-day, more balanced model, you use Sonnet, and for a quick and easy solution to problems, you would use Haiku.

#### Access the workspace

Then access the workspace from the Cloud Resources tab and navigate to the lesson-01-model-selection/demo folder to find the demo code. If you want to run the code locally, you can also find it on GitHub here (opens in a new tab).

#### Setting up the Environment

Before running the code, you need to set up your environment.

##### Authentication

In the Vocareum lab environment, your API key and base URL are already configured as environment variables. No additional setup is required.

If you are running this demo on a local machine, you must configure your credentials:

Copy the example environment file:

```bash
cp .env.example .env
```

Open the newly created .env file and add your Anthropic API key.

##### Install dependencies

To install the necessary Node.js packages, run the following command from the root directory of the repo:

```bash
npm install
```

#### Understanding the Code

The demo is structured into several files. Let's review the purpose of each one.

##### Model definitions: models.ts

This file contains the configuration for each Claude model used in the demo. It defines the specific model ID, a display name, and the cost per 1,000 input and output tokens. This centralized setup makes it easy to manage and reference model details throughout the application.

##### Sample data: sample-alerts.ts

Here, you will find the sample weather alerts used as input for the models. The alerts are categorized by complexity to demonstrate the strengths of each model:

- simple: A basic weather update suitable for Haiku.
- moderate: A severe thunderstorm warning that requires more detailed analysis by Sonnet.
- complex: A multi-hazard advisory with historical context, designed for Opus's advanced reasoning capabilities.

##### Main script: index.ts

This is the primary file that runs the demonstration. It contains several functions that showcase how to select and use different models based on task complexity.

The script is divided into four main steps:

- **Step 1: Haiku for simple classification**: This step uses the Haiku model to perform a quick classification of a simple weather alert. The system prompt instructs the model to classify the severity as LOW, MEDIUM, HIGH, or CRITICAL. Notice how the task is straightforward and requires a concise answer.
- **Step 2: Sonnet for detailed analysis**: Here, the Sonnet model is used to analyze a moderate-severity alert. The system prompt asks for more structured information, including the severity level, hazards, key measurements, and recommended actions. This task requires a balance of understanding and speed.
- **Step 3: Opus for complex reasoning**: This step challenges the Opus model with a complex, multi-hazard alert. The system prompt positions the model as a senior meteorologist and asks for a detailed summary, timeline, risk assessment, and preparedness recommendations. This task requires deep, multi-step reasoning.
- **Step 4: Model comparison**: Finally, all three models are given the same moderately complex task. This allows you to directly compare their performance in terms of speed, cost, and output quality. The script prints a formatted table to make the comparison clear.

The callClaude helper function handles the interaction with the Anthropic API. It sends the request, measures the response time, calculates the token usage, and determines the cost of the API call.

#### Running the Demo

To execute the demo script, navigate to the demo directory and run the following command:

```bash
npm start
```

You will see the output for each of the four steps, including the model's response and statistics on its performance (time, token usage, and cost). The final step provides a side-by-side comparison, clearly illustrating the trade-offs between Haiku, Sonnet, and Opus for the same task.

#### Summary

This demonstration highlights the importance of strategic model selection. By matching the model's capabilities to the complexity of the task, you can build applications that are both powerful and cost-effective.

| Model  | Best For | Cost |
|--------|----------|------|
| Haiku  | Simple, fast tasks like classification and routing. | Lowest |
| Sonnet | Most general-purpose tasks requiring analysis and extraction. | Balanced |
| Opus   | Highly complex, multi-step reasoning and analysis. | Highest |

Using the right model for the job, such as routing simple queries to Haiku and complex ones to Opus, can significantly reduce operational costs while maintaining high performance.

---

### Exercise: Claude Model Selection

In this exercise, you will apply your knowledge of the Claude model family—Haiku, Sonnet, and Opus—to a practical scenario. You will build a support ticket classification system that intelligently routes requests to the appropriate model based on the complexity of the task.

This hands-on activity will help you understand the trade-offs between model performance, cost, and latency.

Access the workspace from the Cloud Resources tab and navigate to the lesson-01-model-selection/exercise/starter folder to find your starter code. If you want to run the code locally, you can also find it on GitHub.

#### Exercise Goal

Your goal is to complete a pre-built Node.js application that classifies support tickets. You will implement four functions, each designed to test a different model's capabilities for tasks of varying complexity. By the end, you will have a clear comparison of how Haiku, Sonnet, and Opus perform on the same task.

#### Requirements

To complete this exercise, you will need the following:

- Starter files: All necessary files are provided in the exercise/starter/ directory. The primary file you will edit is src/classifier.ts.
- Node.js environment: Ensure you have Node.js and npm installed.
- Anthropic API Key: Your ANTHROPIC_API_KEY must be configured. In some learning environments, this is pre-configured. For local development, you will need to set this in a .env file.

#### Setup and Authentication

Navigate to the root directory of the repository and install the necessary dependencies by running npm install. This command installs packages for all exercises in a shared node_modules folder.

For local development, create a .env file by copying the .env.example file. Add your ANTHROPIC_API_KEY to this file.

#### Instructions

Open the exercise/starter/src/classifier.ts file. Your task is to complete the TODO sections within the four test functions. The application logic, helper functions, and sample data are already provided for you.

##### Helper files

Familiarize yourself with these provided files:

- src/sample-tickets.ts: Contains sample support tickets labeled simple, moderate, and complex.
- src/models.ts: Defines the model IDs and pricing information for Haiku, Sonnet, and Opus.
- src/helpers.ts: Provides utility functions like calculateCost() and displayComparison() to help you analyze the results.

##### Step 1: implement the testHaiku() function

Use the Claude Haiku model for a simple classification task.

- Task: Write a system prompt that instructs the model to classify a support ticket's priority. The only valid outputs are "LOW", "MEDIUM", "HIGH", or "URGENT".
- Model: Use Haiku for its speed and low cost.
- Input: Use the simple ticket from sample-tickets.ts.
- Action: Complete the callClaude() function call and use logStats() to display the results.

##### Step 2: implement the testSonnet() function

Use the Claude Sonnet model for more detailed analysis.

- Task: Create a system prompt to analyze a ticket and extract four pieces of information: priority level, issue category, key details, and a recommended action.
- Model: Use Sonnet to balance performance and cost.
- Input: Use the moderate ticket.
- Action: Complete the callClaude() function call and display the structured output along with the performance stats.

##### Step 3: implement the testOpus() function

Use the Claude Opus model for a complex reasoning task.

- Task: Design a system prompt that asks the model to act as a senior support manager. The model should provide a comprehensive analysis including an issue summary, root cause hypothesis, impact assessment, and a prioritized action plan.
- Model: Use Opus for its advanced reasoning capabilities.
- Input: Use the complex ticket.
- Action: Complete the callClaude() function call to get a detailed response and log the results.

##### Step 4: implement the testCompare() function

Compare the performance of all three models on the same task.

- Task: Write a system prompt that asks for a simple analysis: priority, main issue, and one recommended action.
- Model: Call the API using Haiku, Sonnet, and Opus in succession.
- Input: Use the moderate ticket for all three calls.
- Action: Store the results from each call in an array. Use the displayComparison() helper function to see a side-by-side table of each model's time, token usage, and cost.

#### Run Your Code

To run the exercise, navigate to the exercise directory (lesson-01-model-selection/exercise/starter) in your terminal and run:

```bash
npm start
```

As you complete each step, uncomment the corresponding function call in the main() function within classifier.ts to see your output.

#### Success Criteria

You have successfully completed the exercise when your script runs without errors and:

- The testHaiku() function correctly outputs a single priority level.
- The testSonnet() function outputs a structured analysis of the moderate ticket.
- The testOpus() function provides a detailed, multi-part plan for the complex ticket.
- The testCompare() function displays a formatted table comparing the latency, token count, and cost for all three models.

#### Summary

This exercise demonstrates the importance of strategic model selection. By matching the model to the task's complexity, you can build applications that are both effective and cost-efficient. You saw how Haiku is excellent for fast, simple tasks, Opus is best for complex reasoning, and Sonnet offers a strong balance for a wide range of common business tasks. This approach, known as intelligent model routing, is a fundamental skill for developing powerful and scalable AI solutions.

---

### Exercise Solution: Claude Model Selection

This solution explains an exercise designed to show how to choose the right Claude model for different tasks. It shows how Haiku, Sonnet, and Opus are applied to customer support tickets of varying complexity, demonstrating the trade-offs between speed, cost, and reasoning ability.

#### Exercise scenario

Imagine building a system to help a support team manage thousands of tickets daily.

- Simple tickets, like password resets, need to be classified and routed quickly and cheaply.
- Moderately complex tickets, like billing issues, require some analysis to extract key details.
- Highly complex tickets, like enterprise-level outages, demand deep reasoning and a comprehensive action plan.

The goal is to use the best model for each job to maintain high quality while optimizing costs.

#### Video Transcript

In the exercise, you were tasked with creating a classifier.ts file for a support team that handles thousands of tickets daily. They wanted to use Claude to classify those tickets. But you don't want to just use Claude — you want to use the specific flavor of Claude for a specific task.

For that, you were given a sample tickets file. Those tickets included a simple one with just a subject, "How do I reset my password"; a moderate one with a billing issue that's slightly more complex; and then a really complex one, with multiple critical issues for an enterprise account, and here you have four issues that you needed to solve.

Now, back in the classifier.ts, you were given a skeleton of the callClaude function, which is really the entry point here. What you needed to create is line 35 to line 40. This is the actual Anthropic API client interface with client.messages.create. The create method takes an object with a model — that's the model ID, Sonnet, Haiku, Opus — max_tokens, a system prompt, and a message history. And based on that, it produces a response from Claude. We ensure that the parsed response is correct and valid JSON, and we time the response from start to finish. We also calculate the cost.

Now, for the exercise solution, I want to go through a different approach. I want to test the same prompt, the same ticket for all three models — for Haiku, Sonnet, and Opus — and let's see how they behave when processing the exact same system prompt and the exact same ticket input.

Let's run this. To run this, we simply need npm run start. That will take a few moments. And once it's done, it will show us the comparison for the same task, but in different models. We have Haiku, we have Sonnet, and we have Opus — the time each took, the tokens each used, and the cost of each.

For Haiku, it took roughly around 3.5 seconds, used about 350 tokens, and cost $0.001. For Sonnet, it took almost double that at 6.3 seconds, used fewer tokens at 277 tokens, and cost about double what Haiku cost. Now, for Opus, it only took 4.5 seconds, because the task is not that complex, and Opus is extremely capable, so it usually takes less time to compute a response for the same task. It used fewer tokens than both of these, but it cost double what Sonnet cost.

This is pretty important because Opus, while being super capable, also costs a lot more than Sonnet and Haiku. For this specific task, you could have used Haiku, and it would have taken a fraction of a dollar. You could have also used Sonnet for slightly more depth, slightly more detail in analysis, and it wouldn't have cost you as much as Opus. Using Opus for a simple task is generally not recommended. We pick the right model for the job.

#### Access the workspace

Access the workspace from the Cloud Resources tab and navigate to the lesson-01-model-selection/exercise/solution folder to find the solution code. If you want to run the code locally, you can also find it on GitHub.

#### Getting started

Before running the solution, the project environment must be set up.

##### Project setup

Navigate to the repository's root directory in a terminal.
Install the necessary Node.js dependencies by running the following command:

```bash
npm install
```

##### Authentication

This project requires an Anthropic API key to run.

- In the provided Vocareum lab environment, the ANTHROPIC_API_KEY is already configured.
- If running this on a local machine, create a .env file and add an API key.

#### Solution walk-through

The solution code is organized into four steps, each demonstrating a different aspect of model selection. The main logic is in the src/classifier.ts file. The code snippets use a helper function named callClaude which handles the API interaction, sending the prompt and ticket content to the specified Claude model.

##### Step 1: Using Haiku for simple classification

For simple requests, speed and low cost are the most important factors. The first ticket, TICKETS.simple from src/sample-tickets.ts, is a basic password reset request.

The task is to classify its priority. A simple system prompt instructs the model to return only a priority level.

```typescript
// From testHaiku()
const system = `Classify support ticket priority as: LOW, MEDIUM, HIGH, or URGENT. Respond with only the level.`;

const result = await callClaude("haiku", system, TICKETS.simple);
```

Haiku is the best choice here because it is the fastest and most cost-effective model. It can handle simple classification tasks like this easily, providing a quick response that can be used for automated routing to the correct support queue or a self-service option.

##### Step 2: Using Sonnet for detailed analysis

The second ticket, TICKETS.moderate, is a moderate billing issue. This requires more than just classification; it requires extracting specific information.

The system prompt asks the model to analyze the ticket and pull out key details and a recommended action.

```typescript
// From testSonnet()
const system = `Analyze the support ticket. Extract:
                  1. Priority level
                  2. Issue category
                  3. Key details
                  4. Recommended action

                  Be concise.`;

const result = await callClaude("sonnet", system, TICKETS.moderate);
```

Sonnet provides a great balance of performance and cost. It is more capable than Haiku and can handle structured data extraction and analysis, making it a reliable choice for the majority of production workloads.

##### Step 3: Using Opus for complex reasoning

The final ticket, TICKETS.complex, is a complex, multi-part problem from an enterprise customer. This ticket is high-stakes and requires sophisticated reasoning to understand interconnected issues and create an action plan.

The system prompt assigns the model the persona of a senior support manager and asks for a detailed breakdown, including a root cause hypothesis and impact assessment.

```typescript
// From testOpus()
const system = `You are a senior support manager. Provide:
                  1. Issue summary
                  2. Root cause hypothesis for each issue
                  3. Impact assessment (business, technical)
                  4. Prioritized action plan

                  Think through each element carefully.`;

const result = await callClaude("opus", system, TICKETS.complex);
```

Opus is the most powerful model and is best suited for this task. Its advanced reasoning capabilities allow it to handle complexity, understand nuance, and generate comprehensive, high-quality responses that are critical for resolving urgent, high-impact problems.

##### Step 4: Comparing all models side-by-side

To make the trade-offs clear, the final step runs all three models on the same moderate ticket. This direct comparison highlights the differences in speed, token usage, and cost for the exact same task. An output table clearly displays these differences.

This demonstrates that while Opus can handle a moderate task, using Sonnet or even Haiku is far more efficient.

#### Running the solution

To see the output for all four steps, run the start script from the exercise directory:

```bash
npm start
```

The output from each step will print to the console, including the model's response, processing time, token count, and calculated cost.

#### Summary

This exercise solution shows the importance of matching the model to the task. By creating a tiered approach—using Haiku for simple tasks, Sonnet for standard ones, and Opus for complex challenges—it is possible to build powerful and efficient applications. This strategy, often called model routing, significantly reduces operational costs and improves response times without sacrificing quality where it matters most.

#### Common mistakes to avoid

- **Using one model for all tasks**: Avoid defaulting to Opus for simple tasks like classification. This is unnecessarily expensive and slow.
- **Underestimating task complexity**: Do not use a less powerful model like Haiku for tasks requiring deep reasoning or analysis, as the output quality will likely be insufficient.
- **Ignoring system prompts**: A well-crafted system prompt is essential for guiding the model to produce the desired output format and quality, regardless of which model is chosen.

---

## LESSON 4: Introduction to Agentic System Design

### The Perception-Reasoning-Action Loop

Learn how to design AI that does not just answer questions, but actively accomplishes goals.

Imagine asking an AI to "plan a weekend trip to the mountains." Instead of just getting a list of links, it researches destinations, checks flight availability, finds hotel options that match a budget, and even looks up hiking trails—presenting a complete, actionable itinerary. This is the power of agentic AI.

This module introduces a major shift in how AI systems operate: from passive, single-turn responses to active, multi-step problem-solving. Explore systems that can perceive their environment, reason about what to do next, and take actions to move closer to an objective.

#### What You Will Learn

This module provides a high-level overview of the concepts behind agentic systems. You will explore:

- The fundamental cycle, known as the Perception-Reasoning-Action loop, that allows an AI to observe, think, and act.
- The essential building blocks required to construct an agent.
- Different patterns for structuring agents to handle simple or complex tasks.

By the end of this module, you will be able to explain the core principles of agentic AI and identify the components needed to design a system that can tackle complex, multi-step problems.

#### Key Terms

- Agentic AI
- Perception-Reasoning-Action loop
- Goal
- Tools
- Memory
- Reasoning engine
- Single-agent pattern
- Multi-agent pattern
- Hierarchical agent pattern

---

### The Perception-Reasoning-Action Loop

Standard generative AI models respond to a prompt in a single turn. For example, a user provides a prompt, and the model generates a response. This is a passive, one-step exchange.

Agentic AI represents a shift from this passive model to an active, multi-step process. An agentic AI is a system that can take actions and make decisions to achieve a goal. Instead of just answering a question, it can perform tasks like researching a topic across multiple sources and compiling a report.

At the core of an agentic system is a continuous cycle that allows it to observe a situation, decide what to do, act on that decision, and learn from the result. This fundamental pattern is known as the Perception-Reasoning-Action loop.

#### Video Transcript

You know Claude can answer simple questions. But what if you needed to research a company, check three websites, and compile a report all on its own? That's where things get interesting. This is the jump from generative AI to agentic AI. Generative AI can be used to answer your questions. Agentic AI takes action to achieve a goal you've given it.

Think about your usual chat with Claude. You give it a prompt, you get a response. That's a single-turn, passive exchange. Agentic AI is an active, multi-step process that makes decisions.

How does an agent think and do things? At its heart is a continuous cycle, like an engine. This loop lets the agent look at a situation, decide what to do, act, and learn from the result. This cycle is called the perception-reasoning-action loop. It's the core pattern for any agentic system you build.

Let's examine each step to see how your agent makes choices on its own. For example, your agent has to size up the task. Is it looking at a simple weather update or a severe storm warning? A basic support question or a complex system failure?

Next, your agent has to think. This is the reasoning step. It analyzes the information it perceived and makes a decision about what it should do next to move toward the goal. If the task is complex, it makes a plan and prioritizes the different actions it could take.

Once your agent has a plan, it's time for action. This is where it actually does something. It executes a tool that you have provided for it to use. An action could be calling an API to get information, querying a database for records, or running a piece of code. It's how your agent interacts with the world to make progress.

The loop is incomplete without feedback. After taking an action, your agent observes the outcome. Did the API call work? What data came back from the database query? This result is so important because it becomes the new perception for the next turn of the cycle. The agent learns from the feedback and uses it to decide its next move.

You have this powerful loop, but an agent is more than just a cycle. It's a complete system. Like any system you build, it has a core architecture — one we'll break down in detail next.

#### The Agentic Loop

The Perception-Reasoning-Action loop is the engine that drives an agent. It consists of three primary stages that repeat until the agent's goal is achieved.

##### Perception

Perception is the input phase. It is how the agent observes its environment and gathers data to understand its current state and context. The agent assesses the task it has been given and collects the initial information needed to get started.

For example, an agent might perceive a user's request and determine its complexity. Is it a simple request for a weather update, or is it a more complex task involving a severe system failure that requires multiple steps to diagnose?

##### Reasoning

Reasoning is the "thinking" phase of the loop. The agent analyzes the information gathered during perception and decides what to do next to move closer to its objective.

If a task is complex, the reasoning step involves creating a plan, breaking the problem down into smaller parts, and prioritizing potential actions. The agent evaluates its options and selects the most logical next step.

##### Action

Action is the execution phase. Based on the decision made during the reasoning step, the agent performs a task. This typically involves using a tool—a function or capability provided to the agent.

An action could be anything from calling an API to retrieve data, querying a database for specific records, or running a script to perform a calculation. This is how the agent interacts with its environment to make progress on its goal.

##### The Role of Feedback

The loop does not end after an action is taken. The outcome of that action provides feedback, which is essential for the agent's process. The agent observes the result of its action: Did the API call succeed? What information was returned from the database query?

This feedback becomes the new perception for the next cycle of the loop. The agent learns from the outcome and uses this new information to inform its next reasoning phase and subsequent action. This continuous cycle of perceiving, reasoning, acting, and observing feedback allows the agent to navigate complex tasks and adapt its approach as it works toward a solution.

#### Key Terms

- **Agentic AI**: A system that can autonomously take actions and make decisions in a multi-step process to achieve a specified goal.
- **Perception-Reasoning-Action loop**: The core, continuous cycle that allows an agent to observe its environment (perception), decide on a course of action (reasoning), and execute that action.
- **Perception**: The input stage where the agent gathers data and observes its environment to understand the current situation.
- **Reasoning**: The processing stage where the agent analyzes information, makes a plan, and decides which action to take next.
- **Action**: The execution stage where the agent uses a tool, such as calling an API or querying a database, to interact with its environment.

---

### Components of an Agentic System

Designing effective agentic systems requires an understanding of their core components. These parts work together to help an agent reason and act to achieve specific objectives.

#### Video Transcript

We've seen how agents operate through the perception-reasoning-action loop. Let's look at what makes up the system itself — the key components every agent needs.

Every agent you design needs a **goal** to know what success looks like. It needs **tools** to interact with the world. An agent could have access to tools that enable it to search, read, or write files, and even fetch search results from the web. It needs **memory** to remember what happened, and it needs a **reasoning engine**, which is the LLM that decides the next step.

But there's a fifth part that's the most important of all: you. Agents aren't meant to be autonomous black boxes. They are built for you to collaborate with. Your role is key to making them work well. You are the one who defines the goals, provides the tools, and ultimately supervises the entire process from start to finish.

A great way to think about this is the mentorship model. You are the senior expert and the agent is your brilliant but junior teammate. Your job is to delegate, supervise, and step in. Here is where transparent reasoning is so useful. In a field like fraud detection, a yes/no answer isn't enough. You need the thinking steps to trust and defend the agent's recommendation.

To design agentic systems, you can create different design patterns. There are three main patterns.

**Single-agent** is the simplest. One agent handles everything sequentially — perceive, reason, act, repeat. Great for straightforward tasks, but it becomes a bottleneck when work could happen in parallel.

**Multi-agent** is where specialized agents work simultaneously. Think of a research agent gathering data while a writing agent drafts content.

**Hierarchical** adds an orchestrator, a manager agent that delegates to sub-agents. The orchestrator breaks down complex goals, assigns tasks, and synthesizes results. This is how you tackle truly ambitious workflows.

The biggest mental shift for you as a developer is this: you move from programming a rigid workflow to defining a goal and providing tools. You tell the agent what to achieve, not how.

Agentic design isn't just about automation. It's about creating partners that can reason and act. When you build them with transparent reasoning, you create tools that earn your trust and boost your own intelligence.

---

## LESSON 5: Design Agent Architectures

Getting a single answer from a large language model is a common task. However, many business processes are much bigger than a single question.

Automating a complex business process, like researching a new sales lead or managing thousands of customer support tickets every day, requires more than a simple back-and-forth conversation. It requires a system that can think, plan, and act on its own.

This is where designing agent architectures comes in. An agent architecture is a blueprint for an intelligent system that can tackle multi-step problems autonomously. It is like moving from giving instructions to a single assistant to designing and managing an entire team of specialized experts.

### Why This Matters

Designing an agent architecture allows for the solution of real-world problems that are too complex for a single prompt.

- A sales research agent could browse a company's website, find key employees, and scan recent news—all at the same time—delivering a complete report in minutes instead of hours.
- An intelligent customer support system could instantly categorize incoming tickets, route them to the right department, and find solutions in a knowledge base, ensuring no customer has to wait long for help.

These systems do not just answer questions; they complete tasks and achieve goals.

### What You Will Learn

This module covers the architectural thinking behind intelligent systems. It explores how to decompose a complex problem and design a system of cooperating agents to solve it. The outcome is the ability to analyze a business challenge and outline a plan for an autonomous system to handle it, setting the foundation for building powerful, agent-driven applications.

### Key Terms

- Agent architecture
- Agentic system
- Agentic workflow

---

### Demo: Design Agentic Workflows

An agentic workflow solves complex problems autonomously. It contrasts with a traditional system by its ability to use tools, perform multiple steps, and iterate to find a solution. This design process can be used to automate tasks like company research for a sales team, turning a manual process that takes hours into an automated one that takes only minutes.

To understand agentic systems, it helps to compare them with the more common non-agentic approach.

#### Non-agentic approach

A non-agentic system follows a simple, linear path. You provide a prompt, and the model gives you a single answer based only on the information in that prompt.

```
User → Prompt → Model → Single Response
```

This approach is limited because the model cannot search for new information, verify facts, or perform multiple steps to get a better answer.

#### Agentic approach

An agentic system is more dynamic. It can use tools to gather new information, evaluate the results of each step, and continue working until it reaches a comprehensive solution.

```
User → Agent → Use a tool → Agent evaluates → Use another tool → Agent evaluates → Final Report
```

The key benefits of an agentic approach are autonomy, tool use, and iteration. The agent can work on its own, use external tools like a web search, and repeat steps until it has gathered enough information.

#### Video Transcript

So far, we've made some individual API calls. We pick the model, we wrote prompts, we got a response. That works for single tasks. In the real world, your applications aren't really single tasks. They're more of a workflow. In this lesson, we're not going to write any code. We're going to design architecture — because I think building the wrong architecture is far more expensive than writing the wrong code. You can fix a function in minutes. But you can't rebuild an architecture in a matter of weeks even.

In our scenario, we have a sales team that spends about two to three hours manually researching each prospect company. We want to automate that for them down to about five minutes using a comprehensive company research agent. Let's walk through the problem statement, some approaches — both agentic and non-agentic, single-agent versus multi-agent. How does this all fit together?

Let's start with the problem statement. The sales team needs to research potential customers before outreach. Currently, this is manual research, and I think this may resonate with many: search a company website, news, LinkedIn; find key decision makers; identify the company size, funding, and tech. It takes about two to three hours per company, and repeat for as many companies as you'd like. Our goal is to automate this process into about a five-minute agent-powered workflow.

Let's talk about two approaches. First, non-agentic, and then we'll talk about an agentic approach for this. Now, the traditional approach is that a user goes to Claude, "research Acme Corp," and they get a single response. That's done. The problem with this is that it can only use information in the prompt, no ability to search for additional data, cannot verify or cross-reference information unless you keep prompting the model, and then single-shot responses may miss important details. There's no comprehensive research being done, if you will.

Now, an agentic approach to this. An example would be a user goes, "Research Acme Corp." The agent runs web search in parallel with reading websites, searching LinkedIn, cross-referencing everything, and then generates a final report. Now, that's the same input. But the input to the model gives it a single response. The input to the agent actually spawned multiple processes in parallel, and then by the end of all of those, there is a cross-reference, and then we generate a final report.

There are various benefits to this approach, some of which: it autonomously gathers information — you don't have to keep prompting over and over. It iterates until it's comprehensive. It decides when to stop. It verifies the data across the sources, and then it follows interesting leads. Say we find someone very interesting on LinkedIn — it takes note of them, tells you to maybe email them or suggests that you email them, or the agent actually emails them, and things like that.

Now we have two options for building agentic architectures. The first is a single-agent architecture. Let's look at a diagram for this. If you have a single agent doing all the research, you would have to give it a web search tool, web fetch to fetch the websites, read to read files, analyze to analyze data, and a bunch of other tools like this. Its responsibilities will be searching for company information, reading, extracting data from websites, finding key people on LinkedIn, analyzing, compiling the report. There's a single agent doing all of this — searching the company name, reading the company website, then by the end of it compiling a comprehensive report for you.

That works for most cases. The pros are that this is very simple to implement. There's no coordination overhead. There's a single context window. The cons are that you can't really parallelize searches. A deep search can take many minutes or even up to an hour. One agent is doing everything, and then we have a very long sequence of workload that I just mentioned.

The second approach is a multi-agent workflow, which is recommended for most complex tasks. You may not need multi-agent for a simple task, but you probably do if your task is super complex. I have a diagram for this as well.

Now, here in a multi-agent architecture, we would have an orchestrator agent. Think of it like an orchestra — it conducts and coordinates research and compiles the report. It has access to other agents that do the actual web search, that do the people finding, that do the analyzing of the news. Each of these specialized agents has its own tools, and only the tools that they need. Instead of giving the search and the web fetch tool and the read tool to the orchestrator, it would then have a web researcher that only specializes in web search and finds company info, tech stack, and products. Then a people finder that only specializes in LinkedIn and specialized tools for LinkedIn, finds executives and titles. Then we have a news analyst agent that only specializes in funding, press, finances, acquisitions. All of these come together. They spin up in parallel, and then they come together with a combined report that the orchestrator then presents to the user.

There are several pros to this approach, if you have a complex enough task. It's parallelized, so it's much faster. Specialized agents mean better quality, because each agent is only concerned with its own task. You don't have a LinkedIn agent doing some financial search and things like that. You get better quality. Then you have a clear separation of concerns, and it's pretty easy to add new research areas — just spin up a new agent for those. The cons, as you might think: this is more complex. It adds coordination overhead. There are multiple API calls, and it needs the report to actually merge everything coherently and present it nicely to the user.

If you are using a multi-agent architecture using Claude, the orchestrator should almost always have a capable model like Sonnet. You probably don't want Haiku to do the orchestration, because the capabilities of Haiku are slightly limited compared to Sonnet and Opus. A web researcher — any agent that does gathering of data, research, finding people — you probably want to use Haiku for these. Then for anything that requires analysis, as you saw in the first lesson, you probably need to give it to Sonnet or Opus as well. Then each of these must have its own specialized tools, just so there's no mixing of concerns here.

I have a workflow diagram there to show you here. Now, let's say a user starts a research for Acme Corp. It goes to our orchestrator and then spins up three agents in parallel. Each agent is specialized in a single thing. Then they go back to the orchestrator by the time they finish all of their findings, then the orchestrator would compile a final report.

Now we have a sequence diagram just to further understand what we're talking about here. A user would want to research Acme Corp, then it goes through the orchestrator, which then spawns all of the three sub-agents. Then one would do research. One would find the leadership, the other one would analyze the news. Then they come back with the results, and the orchestrator merges the results and provides a comprehensive report to the user.

Think of it like the orchestrator is doing something like this — if you're familiar with JavaScript promises at all, the orchestrator is doing something like `Promise.all` under the seams. Then it compiles the report and presents it to the user.

This pattern is ideal when the subtasks are independent, which means each of them can be researched and acted on in parallel; speed matters; you want results fast by parallelizing things, and then they can be merged at the end.

When we talk about agentic systems, we mainly mean there's some autonomy, there are some tools involved, and iteration. Think of it like an LLM using tools in a loop. That's all an agent is. Agents can search, read, and iterate until satisfied, or until your requirements are satisfied — not just single-shot responses. It's not just prompting Claude or ChatGPT to give you a report and then come back.

Use a single agent for simple tasks; only use multi-agent when your tasks are complex enough. Because there's significant overhead that comes with multi-agent systems, they must be used wisely. The orchestrator, as we understand, is a central coordinator, spawns and manages the sub-agents and handles merging of results, and then provides a unified interface to the user. You only talk to the orchestrator; the orchestrator will take care of spawning sub-agents as needed.

#### Access the workspace

Access the workspace from the Cloud Resources tab and navigate to the lesson-03-agentic-architecture/demo folder to find the demo code. If you want to run the code locally, you can also find it on GitHub.

#### Architecture design options

When designing an agentic system, you have to decide on the best structure. Below are two common options for the company research problem.

##### Option A: Single agent

A single agent performs all the tasks in a sequence. It would search the company website, then search for people, then analyze the news, one after another.

- **Pros**: This design is simple to build and manage. It uses a single context window, so there is no need to coordinate between different agents.
- **Cons**: This approach is slow because tasks cannot run at the same time. A single agent is responsible for everything, which can make the workflow long and inefficient.

##### Option B: Multi-agent

A multi-agent system uses specialized agents that work in parallel. An orchestrator agent assigns tasks to each specialized agent, and they all run at the same time.

- **Pros**: This design is much faster because tasks are executed in parallel. Each agent is an expert at its specific job, which can lead to higher-quality results. It is also easier to add new research capabilities by simply adding a new agent.
- **Cons**: This system is more complex to build. It requires careful coordination between agents and a final step to merge their results into a single report.

For the company research task, the multi-agent architecture is the recommended approach because speed and specialized functions are important.

#### A closer look at the multi-agent architecture

The recommended design uses four distinct agents, each with a clear responsibility.

##### Agent definitions

| Agent | Responsibility | Tools Used |
|-------|----------------|------------|
| Orchestrator | Coordinates all other agents and compiles the final report. | Task Management |
| Web Researcher | Gathers information on the company's website, products, and technology. | WebSearch, WebFetch |
| People Finder | Finds key leadership and information about the organizational structure. | WebSearch, WebFetch |
| News Analyst | Looks for recent news, funding announcements, and press releases. | WebSearch, Read |

##### Orchestration pattern: Parallel with merge

This architecture uses an orchestration pattern called parallel with merge.

1. The Orchestrator agent receives the initial request from the user (e.g., "Research Acme Corp").
2. It then spawns the three specialized agents—Web Researcher, People Finder, and News Analyst—to run in parallel.
3. Each specialized agent completes its task and returns its findings.
4. Finally, the Orchestrator merges the results from all three agents into a single, comprehensive report for the user.

This pattern is effective when sub-tasks can be performed independently and you need to get the final result as quickly as possible.

#### Key terms

- **Agentic system**
- **Non-agentic system**: A system that provides a single response to a single prompt without the ability to use external tools or iterate.
- **Orchestrator**: A central agent in a multi-agent system that coordinates the work of other, more specialized agents.

#### Summary

- Agentic systems are defined by their ability to work autonomously, use tools, and iterate on tasks.
- For simple, linear tasks, a single-agent architecture is often sufficient.
- For complex tasks that require speed or specialized expertise, a multi-agent architecture is more effective.
- The orchestrator pattern is a common way to manage multi-agent systems, where a central agent coordinates specialized agents and compiles their results.

---

### Exercise: Design a Multi-agent Architecture for a Customer Support Ticket System

In this exercise, you will apply agentic design principles to solve a common business problem. You will design a multi-agent architecture for an intelligent customer support ticket system. This hands-on activity will challenge you to think about agent specialization, workflow orchestration, and system resilience.

#### Exercise Overview

The goal of this exercise is to design a robust multi-agent system that can automatically triage, route, and respond to a high volume of customer support tickets, improving efficiency and meeting strict service-level agreements (SLAs).

You will work with a starter file, ARCHITECTURE.md, to document your design. This includes creating several diagrams using the Mermaid syntax to visualize the system's structure and flow.

#### The Scenario

Your company is a Software as a Service (SaaS) provider that receives over 5,000 support tickets every day through various channels. The current manual process is slow, leading to an average response time of four hours and frequent violations of the one-hour SLA for enterprise customers. Your task is to design an automated, intelligent system to solve this problem.

#### Requirements for Completion

To complete this exercise, you will need to:

- Understand the functional and non-functional requirements outlined in ARCHITECTURE.md.
- Use a text editor to modify the markdown and Mermaid (.mmd) files.
- Use the Mermaid command-line tool (mmdc) to render your diagrams into SVG images. This tool is available in the provided workspace.

The primary files you will be working with are:

- **ARCHITECTURE.md**: The main design document where you will fill in your architectural decisions.
- **diagrams/multi-agent.mmd**: For your system architecture diagram.
- **diagrams/workflow.mmd**: For your ticket flow diagram.
- **diagrams/sequence.mmd**: For your interaction timeline diagram.
- **diagrams/sla-monitoring.mmd**: For your SLA monitoring agent design.

#### Instructions

Follow these steps to complete your design. The exercise encourages you to make your own design decisions rather than follow a strict recipe.

Access the workspace from the Cloud Resources tab and navigate to the lesson-03-agentic-architecture/exercise/starter folder to find your starter code. If you want to run the code locally, you can also find it on GitHub.

##### 1. Analyze the problem and existing approach

Begin by opening ARCHITECTURE.md. Carefully read the Problem Statement and the Requirements Analysis sections. Familiarize yourself with the business needs and constraints.

Next, review Option A: Single Agent Approach. This section is provided as a baseline to help you understand the limitations of a simpler architecture.

##### 2. Design the multi-agent architecture

Your main task is to design Option B: Multi-Agent Approach. This involves breaking down the complex problem into smaller, manageable tasks, each handled by a specialized agent.

- **Define your agents**: Design a set of 4-6 specialized agents. Consider agents for triage, technical analysis, billing inquiries, knowledge base searches, routing, and SLA monitoring.
- **Assign responsibilities**: For each agent, clearly define its single responsibility, the tools it needs (like access to a CRM or knowledge base), and an appropriate model choice (e.g., a faster model for simple classification vs. a more powerful model for complex analysis). Decide which agents can operate in parallel to improve speed.
- **Document your agents**: Fill in the Agent Definitions table in ARCHITECTURE.md with the details of your agent designs.

##### 3. Create system diagrams

Visual diagrams are crucial for communicating your architectural design. You will create four diagrams using Mermaid.

- **System architecture diagram**: Edit diagrams/multi-agent.mmd to show all your agents, their relationships, and the flow of information between them.
- **Workflow diagram**: Edit diagrams/workflow.mmd to create a flowchart that illustrates a ticket's complete journey through your system, from receipt to resolution. Include decision points and parallel processes.
- **Sequence diagram**: Edit diagrams/sequence.mmd to show the timeline of interactions between the customer, your system, and the various agents. Use par blocks to indicate parallel agent execution.
- **SLA monitoring diagram**: Edit diagrams/sla-monitoring.mmd to design how a background agent will monitor tickets and trigger escalations to prevent SLA breaches.

After editing each .mmd file, run the mmdc command to generate the corresponding SVG image, which will automatically appear in your ARCHITECTURE.md file.

##### 4. Analyze failure modes

A resilient system must be able to handle failures. In the Failure Mode Analysis section of ARCHITECTURE.md, identify potential failures for critical components of your system. For each potential failure, describe its impact and propose a mitigation strategy.

##### 5. Make a recommendation

Finally, complete the Recommendation section. Justify your choice of the multi-agent approach over the single-agent one. Base your reasoning on the system requirements, such as ticket volume, SLA speed, scalability, and specialization. Provide your performance estimates for key metrics like processing time, daily capacity, and SLA compliance.

#### Summary of Learnings

Completing this design exercise will give you practical experience in:

- Decomposing a complex problem into specialized tasks suitable for a multi-agent system.
- Visualizing and documenting a system architecture using standard diagramming tools.
- Analyzing the trade-offs between different architectural patterns, such as single-agent versus multi-agent systems.
- Thinking critically about system resilience, scalability, and performance.

---

### Exercise Solution: Design a Multi-agent Architecture for a Customer Support Ticket System

This solution details a multi-agent architecture that effectively addresses the challenges of high volume, speed requirements, and task complexity in a customer support ticket system.

#### Understanding the Problem

This solution addresses the customer support ticket system problem outlined in the exercise. The focus is on automating the triage, routing, and response process for over 5,000 daily tickets while meeting strict Service Level Agreements (SLAs), particularly the one-hour response time for high-priority enterprise customers.

#### Video Transcript

> *Note: the source `.srt` file for this video is named "Solution Extended Thinking For Fraud Detection" — that filename is a leftover from another course. The content below is the correct support-ticket architecture solution.*

In the exercise, you were asked to design a multi-agent architecture for an intelligent customer support ticket system that handles about 5,000 tickets per day, all within strict enterprise SLA requirements. Let's walk through the scenario, and then I'll walk you through the solution for the exercise.

Our source company receives about 5,000-plus support tickets daily across email, chat, web forms. The current process is that all the tickets go to L1 support, manual categorization and routing. Average response time is about four hours, so it's not super fast. The SLA we have is one hour, that we frequently miss. Now our goal is to design a system that automatically triages, routes, and resolves tickets.

Let's look at the solution for this problem. Here we're looking at our customer support ticket routing system. We have the problem statement. We start with some requirements analysis. We need to triage tickets by urgency and complexity. We need to route the technical issues to engineering, and so on and so forth. We also have our non-functional requirements. For example, Enterprise SLA is under one hour — that's the same one we missed all the time. The Standard SLA is under four hours. We need to handle about 5,000-plus, with routing accuracy and an audit trail for decisions.

We have a few approaches. Now, here in a single-agent approach, we have one support agent. We give it all the tools it needs, and this is the workflow for that agent. Let's walk through that. The first tool is a CRM — we need to look up customers. Then a knowledge base — we need to search solutions. A ticket system — we need to create, update, and route. And then email to send responses. One agent, multiple tools, and this is the workflow: we read the incoming ticket, look up the customer in CRM, determine the ticket type and urgency, and then you search the knowledge base for solutions, either auto-respond or route to the team, and update the ticket with context. One agent does all of these.

Let's look through the pros and cons of this approach. The pro is that this is very simple to implement. It's a single agent, a bunch of tools, and that's it. This is a single context, so it doesn't have to worry about scattered information. All the information is in one place. It's very easy to debug, because again, it's a single agent. The con for this is that this is a sequential processor, which is slow. It can't handle parallel tickets, so we have to wait for one ticket's processing to finish to get to the second one. Then we have one agent doing too many things — you see the CRM lookups, the email sending, all of these things. It's hard to specialize for different ticket types. Estimated performance: we're still going to process within about one minute per ticket. Daily capacity is about 2,500. If we queue it properly, SLA compliance will be okay.

The second approach is a multi-agent approach. Let's look at that. Here, let me open the image again. In our multi-agent approach, I want you to imagine an incoming ticket that hits a triage agent. What that triage agent does is it categorizes the urgency, type, and customer tier. Then it has a tool to look up the CRM, because that's all it cares about — it just needs to look up the customer tier from the CRM. It can internally, with its own reasoning, categorize the urgency and type. We use Haiku because it's fast, and we don't really need to reason a lot. The only thing we need to do is define the urgency and type, which Haiku can do really well. The output is something like this: the urgency, the type, the tier, and the routing suggestion. This is our triage.

Then we have our three agents here that the triage agent routes to. The first one is the technical agent — the tools: error logs, docs, GitHub, things like that. This one finds issues, handles the bugs, and integrations and API issues. The billing agent handles the billing API, the invoices, the refunds, and things like that. The knowledge base agent looks for information in our knowledge base — the past tickets, KB search, and things like that — handles common questions, how-tos, FAQs. These two are Haiku, and the technical agent is Sonnet because we expect some level of competency.

Then all of these go into our routing agent. The triage agent first handles which agent looks at the ticket; when the agent is decided, it goes to a routing agent. The routing agent determines what the final destination is based on all the analysis we have. It routes to either auto-response or a human team or escalation. It has a ticket system tool and an email tool because it needs to send emails. Auto-response is about 40%, then 55%, then we escalate 5% of the tickets.

As you can see, first call, though: we have a definition of what each agent does, and we have a workflow of how that works. We start. We have our triage agent — if technical, it goes here; if billing, goes here. Always search the knowledge base because we need information anyway. Then these three run in parallel. Then we run the technical analysis, the billing analysis, and the KB match results. Then we have a routing agent which decides based on the decision logic: if the confidence is 0.9 and type is not critical, then auto-response. You can define your own logic. If it's billing and it's a simple request, you can auto-process it — for example, a refund or an upgrade. The agent can do that. If the urgency is critical or tier is enterprise, you always route to senior support. Then you alert the team lead. Else, you route to the appropriate team with context. Here, auto-response: we just answer from the knowledge base and fix things. A human team: more technical expertise, more billing expertise, and some general queries. Escalation: if an SLA alert is in place, we escalate to the manager or the executive.

I have a sequence diagram that I prepared here. Again, this is just saying exactly the same thing we saw already. Customer submits the support ticket, and then we have the interactions among all of these agents that we have in place.

The escalation agent always runs in the background. This is a concept of background agents. Every five minutes, you'd query all the open tickets, check the time remaining against the SLA. If it's 20% of the time remaining and still unassigned, you alert somebody. If the SLA is breached, you escalate to the manager, log the compliance violation. It has a bunch of tools, and it's Haiku because it doesn't need to do any reasoning, but it does run in the background. That's why I'm calling it out separately.

Analyzing failure modes — then the recommendation, choosing Option B for this specific case for our support ticket system, because the volume is large. We need the SLA, which is pretty tight, and we have some specialization in place. We need to debug technical issues versus billing issues. They need different types of expertise. A single agent can still do this, but it won't be as performant or as fast, like we saw. It's very easy to add new agent types — let's say we want to handle a different type of support ticket, we can easily spin up another sub-agent for that. The performance will be extremely good in this case because we have specialization.

#### Access the workspace

Access the workspace from the Cloud Resources tab and navigate to the lesson-03-agentic-architecture/exercise/solution folder to find the solution code. If you want to run the code locally, you can also find it on GitHub.

#### Solution: A Multi-Agent Architecture

While a single agent could handle all tasks sequentially, it would quickly become a bottleneck and fail to meet the speed and volume requirements. A multi-agent architecture is the recommended approach because it allows for parallel processing and specialization.

##### Defining specialized agents

This architecture divides the problem into distinct tasks, with a specialized agent assigned to each one. This separation of concerns improves speed, accuracy, and scalability. The model for each agent is chosen based on the complexity of its task—Haiku for speed and cost-effectiveness on simpler tasks, and Sonnet for more complex analysis.

| Agent | Responsibility | Recommended Model |
|-------|----------------|-------------------|
| Triage | Performs initial analysis to categorize ticket type, urgency, and customer tier. Acts as the entry point. | Haiku |
| Technical | Analyzes technical issues by looking at logs, documentation, and code repositories. | Sonnet |
| Billing | Handles payment, subscription, and account-related inquiries using the billing API. | Haiku |
| Knowledge Base | Searches internal documentation for existing solutions to common problems. | Haiku |
| Routing | Gathers insights from the other agents to make a final decision on where to send the ticket. | Haiku |
| Escalation | Runs in the background to monitor ticket ages and ensure SLAs are not breached. | Haiku |

##### Mapping the ticket workflow

The workflow is designed for maximum efficiency. Instead of a slow, step-by-step process, this system uses parallel execution for the analysis phase.

1. A new ticket arrives and is picked up by the Triage Agent.
2. The Triage Agent performs a quick initial assessment.
3. Next, it triggers three agents to work in parallel:
   - The Technical Agent investigates for technical errors.
   - The Billing Agent checks for billing-related keywords.
   - The Knowledge Base Agent searches for a matching article.
4. Once the parallel analysis is complete, the Routing Agent collects the findings from all three agents.
5. The Routing Agent makes an informed decision to either auto-reply with a knowledge base article, route the ticket to the correct human team, or escalate it if necessary.

This parallel approach significantly reduces processing time from minutes to seconds, which is essential for meeting the strict one-hour enterprise SLA.

##### Planning for failure

A robust system must anticipate and handle potential failures. Instead of a complete system shutdown, the goal is graceful degradation, where the system continues to operate with reduced functionality.

Here are some potential failures and their mitigation strategies:

| Failure Scenario | Impact on the System | Mitigation Strategy |
|------------------|---------------------|---------------------|
| The Triage Agent is down. | New tickets cannot be processed. | Implement a fallback to a simple round-robin routing system that distributes tickets evenly to human agents. |
| The CRM is unavailable. | The system can't identify customer tiers. | To be safe, treat all tickets as high-priority enterprise tickets until the CRM is back online. |
| The Knowledge Base search fails. | No tickets can be auto-resolved. | Temporarily disable auto-responses and route all tickets directly to human agents. |
| The Escalation Agent crashes. | SLAs might be breached without alerts. | Use a "dead-man's switch" monitoring system that sends an alert if the Escalation Agent stops checking in. |

##### Summary

This multi-agent solution directly meets the project's requirements by leveraging specialization and parallelism. It can process over 50,000 tickets daily with an estimated processing time of 5-10 seconds per ticket. This design is expected to achieve over 98% SLA compliance and automatically resolve around 40% of common issues.

By breaking down a complex problem into manageable parts, it is possible to build a system that is not only fast and accurate but also resilient and scalable for future growth.

---

### Module Summary

Designing a complete multi-agent architecture to solve a real-world business problem is a significant achievement. Moving from theory to a practical, documented design requires careful analysis and a solid grasp of agentic principles. The ability to translate complex requirements into a functional and resilient system has been demonstrated.

Now, a manual, time-consuming business process can be redesigned as an automated, intelligent workflow. By identifying opportunities for specialization and parallel processing, it is possible to build systems that are significantly faster and more scalable than simpler, single-agent approaches.

#### Apply your skills

To put this knowledge into practice, think about a repetitive, multi-step process in a work environment. This could be anything from compiling weekly reports to onboarding a new team member. Try sketching a multi-agent design for it.

- Who would the specialized agents be?
- What would each agent's single responsibility be?
- Where could tasks run in parallel to save time?

This exercise is a great way to strengthen new design skills and identify automation opportunities.

The ability to think in terms of specialized agents and orchestrated workflows is a foundational skill for building sophisticated AI solutions. A strong foundation has been built in this module. Continue to approach problems through this new lens to create powerful, autonomous systems.

#### Key Terms

- **Agent architecture**: The blueprint or design for an intelligent system that can solve multi-step problems on its own.
- **Agentic system**: A system that can work autonomously, use tools, and iterate through steps to solve a problem.
- **Agentic workflow**: The sequence of autonomous, tool-using, and iterative steps an agentic system follows to complete a complex task.

---

## LESSON 6: Introduction to Claude Agent SDK

It is time to move beyond simple question-and-answer interactions with large language models. This module is the starting point for building something more powerful: AI agents that can reason, plan, and act on their own to accomplish goals.

Imagine giving an AI a high-level task like, "Analyze our latest customer feedback logs, identify the top three most reported issues, and create a summary document." Instead of just getting a text response, an AI agent could actually execute the steps: read the log files, analyze the text, and write a new summary file, all within a safe and controlled environment. This is the power of agentic AI.

### What you will learn

In this module, discover how to use the Claude Agent SDK to build these autonomous assistants. Learn how to:

- Give an agent a clear goal using natural language.
- Equip an agent with a set of tools so it can interact with its environment, like reading files or searching the web.
- Set the rules for how autonomously an agent can operate, ensuring it always acts predictably and safely.

The focus is on transforming applications from passive tools into active partners. By the end of this module, it will be possible to build a first AI agent and integrate it into a workflow, automating complex tasks with a single, simple instruction.

### Key Terms

- Claude Agent SDK
- query() method
- Agentic loop
- Tools
- Permission modes

---

### Claude Agent SDK

The Claude Agent SDK is a library, available in TypeScript and Python, designed for building AI agents that can operate autonomously within applications. It can be used to integrate agentic capabilities into automated workflows, such as CI/CD pipelines or background data processing jobs.

#### Video Transcript

Welcome. We're going to explore the architecture and core patterns of the Claude Agent SDK. You'll learn how to think about building your own programmatic AI agents.

You have probably used Claude Code interactively, typing prompts and watching it work. But what if you want to build your own application with that same agentic power baked right in? That's where you would use the Claude Agent SDK.

What is the SDK? It's a TypeScript and Python library for building these AI agents. It lets them run autonomously inside your applications. It's perfect for automated workflows, CI/CD pipelines, or background data processing jobs. The key mental model here is one engine, two interfaces. Both the CLI you have used and the SDK are powered by the same intelligent engine. You're just accessing it differently.

Your main entry point into this world is a single method: `query`. Think of this as the start button for any agentic task you want to perform. It's that central. A great way to think about query is like hiring a contractor. You give them a job description — your prompt — then you give them rules and equipment — your options.

Let's look at its anatomy. The prompt is your natural language instruction for the agent's goal. The options object is your configuration, telling it which model to use and, importantly, what tools are available.

Now, here's what's so different from a typical API. Query doesn't just return one final answer; it returns a query object that you can iterate over — a stream of messages that lets you observe the agent's thought process as it works, processing each step as it happens.

Here's a powerful detail. Sessions can maintain state across multiple queries when you configure them to do so. Your agent remembers its previous work. You can build multi-step workflows where each query picks up where the last one left off. This is what makes complex multi-turn interactions possible.

This stream is part of an agentic loop the SDK manages for you. You may already know about the perception-reasoning-action cycle in agentic systems. This is that cycle implemented for you by the SDK. The agent reasons about what to do, acts on that thought, and observes the result. Let's see this in action. Your goal is "Summarize api-guide.md". The agent reasons: to summarize, I must first read the file. It then acts by using the Read tool and observes the file's content as the result.

Those actions are performed by tools. Tools are the specific capabilities you give your agent. They come in distinct categories, each with a different level of impact. Let's walk through them.

First, the read-only tools: Read, Glob, and Grep. These are the safest — they only observe. Your agent can explore files and search through code without changing anything. Think of this as your agent's eyes.

Next, modification tools: Edit and Write. These let your agent change files. Now we're moving beyond observation into action. This is where you start thinking about permissions and guardrails.

Next, the web tools: WebSearch and WebFetch. These give your agent internet access to search for information and fetch content from URLs. They extend your agent's knowledge beyond local files.

Then there's the execution tool: Bash. This gives your agent access to run shell commands. It's the most powerful single tool because it can do almost anything on the system.

Then finally, we have specific tools that Claude uses to invoke skills and sub-agents. For sub-agents, Claude uses a special Task tool that comes built in. Similarly for skills, the Skill tool is used.

Here, you apply the principle of least privilege. You should only give an agent the tools it absolutely needs for a task. By setting allowed tools, you create a safe and predictable capability boundary for your agent.

But having tools is one thing; how the agent uses them is another. This is where permission management comes in. Claude has four layers of permissions: hooks, rules, modes, and finally a specialized callback. Here, we will focus on permission modes. Permission modes provide global control over how Claude uses tools. They answer: how much do you trust your agent to act on its own?

The `default` permission mode is the safest, like a red light. Your code has to explicitly approve every single action the agent wants to take, giving you full veto power.

Next is `acceptEdits`. Like a yellow light, it balances autonomy and safety. It automatically approves common file modifications, which are often low risk, but still asks your permission for more powerful actions like running shell commands.

Then `bypassPermissions` is the green light. This gives your agent full autonomy to use any allowed tool. It's ideal for trusted automated environments like a CI/CD pipeline.

Finally, we have `plan` mode, which prevents tool execution entirely. Claude can analyze code and create plans, but cannot make changes. Claude may use AskUserQuestion to clarify requirements before finalizing the plan.

Let's connect this to a practical example. Consider an agent that reads a document and produces a summary. Your goal is simple: take a file path and return structured data. Here is the real magic. Your code just gives the prompt and allows the Read tool. The agent itself infers that it needs to use that tool to achieve your goal. The SDK handles this entire reasoning process automatically.

Now, consider a more complex workflow, like standardizing contracts. Your agent might get documents in many formats, and its job is to make them consistent for your legal team. This demonstrates a full autonomous file-based workflow. The agent uses the Read tool to get its input and the Write tool to produce its output, completing a complex, multi-step task all on its own.

That single line of code — your query call — is the starting point. From that instruction, the Claude Agent SDK transforms it into a sophisticated autonomous workflow. It allows you to build systems that don't just process data, but reason and act to accomplish complex goals on your behalf.

#### The SDK and Claude Code CLI

The SDK and interactive tools like the Claude Code CLI are powered by the same underlying intelligent engine. The primary difference is the interface used to access that engine.

#### The query() method

The main entry point for initiating any task with the SDK is the query() method. This method serves as the starting point for any agentic workflow.

The process is analogous to assigning a task:

- A prompt is provided, which is a natural language instruction that describes the agent's goal.
- An options object is configured, which specifies parameters like the model to use and, most importantly, the tools available to the agent.

Unlike a traditional API call that returns a single, final response, the query() method returns a stream of messages. This allows for observation of the agent's thought process and actions as it works, step-by-step.

For more complex tasks, sessions can be configured to maintain state across multiple queries. This enables the agent to remember its previous work, allowing for multi-step workflows where each query builds upon the last.

#### The agentic loop

The SDK manages an agentic loop, a fundamental concept in agentic systems. This loop follows a cycle of perception, reasoning, and action.

- **Perception**: The agent observes its environment and the current state.
- **Reasoning**: The agent thinks about what to do next to achieve its goal.
- **Action**: The agent acts on its thought by using an available tool.

For example, if the goal is to "Summarize api-guide.md", the agent first reasons that it must read the file to summarize it. It then takes the action of using a Read tool and perceives the file's content as the result of that action. This entire cycle is handled automatically by the SDK.

#### Tools: An agent's capabilities

Tools are the specific capabilities or actions given to an agent to accomplish its goals. They are categorized based on their function and potential impact.

- **Read-only tools**: These tools, like Read, Glob, and Grep, allow the agent to observe the file system without making any changes. They act as the agent's "eyes."
- **Modification tools**: Edit and Write give the agent the ability to change or create files, moving from observation to action.
- **Execution tools**: The Bash tool allows the agent to run shell commands, providing it with powerful system-level access.
- **Web tools**: WebSearch and WebFetch grant the agent access to the internet to find information and retrieve content from URLs.
- **Specialized tools**: The Task and Skill tools are used by Claude to invoke subagents and specific skills.

When an agent is configured, it is best practice to apply the principle of least privilege. This means only providing the agent with the tools it absolutely needs for a given task, which creates a safe and predictable operational boundary.

#### Permission management

Permission modes provide global control over how an agent uses its tools, determining its level of autonomy.

- **default**: This is the most restrictive mode. Every action the agent attempts must be explicitly approved by the code, providing complete veto power.
- **acceptEdits**: This mode offers a balance between safety and autonomy. It automatically approves common, low-risk file modifications but still requires permission for more powerful actions like executing shell commands.
- **bypassPermissions**: This mode grants the agent full autonomy to use any of its allowed tools without seeking permission. It is suitable for trusted, automated environments.
- **plan**: This mode prevents the agent from executing any tools. The agent can analyze a problem and create a step-by-step plan, but it cannot make any changes. It may use the AskUserQuestion tool to clarify requirements.

#### Building workflows with the SDK

A simple workflow, like reading a document to produce a summary, showcases the agent's reasoning. The code provides a prompt and allows the Read tool. The agent infers that it must use that tool to achieve the goal.

A more complex workflow, such as standardizing legal contracts from various formats, demonstrates a fully autonomous process. The agent uses the Read tool to ingest the documents and the Write tool to save the standardized output, completing a multi-step task with a single query() call. This single instruction is transformed by the SDK into a sophisticated, autonomous workflow where the agent reasons and acts to accomplish complex goals.

---

### Module Summary

Congratulations on completing this module! You now have the foundational knowledge to build autonomous AI agents using the Claude Agent SDK. You have learned how to give an agent a goal, provide it with the right tools, and manage its level of autonomy.

#### Building autonomous workflows

With these skills, you are ready to design and implement sophisticated, automated workflows. You can now build an agent that reads through a folder of reports, extracts specific data, and writes a consolidated summary—all from a single, natural language instruction. This capability moves you beyond simple API calls into creating intelligent, self-directed applications.

To put your new knowledge into practice, try building a simple agent for a personal task, such as organizing your downloaded files. This is a great way to experiment with file system tools in a controlled environment. Keep experimenting with different prompts and tool combinations to discover what is possible with agentic AI.

#### Key Terms

- **Claude Agent SDK**: A library designed for building AI agents that can operate autonomously within your applications.
- **query() method**: The main entry point for initiating a task with the SDK, which takes a prompt and configuration options.
- **Agentic loop**: The cycle of perception, reasoning, and action that an agent follows to achieve a goal.
- **Tools**: The specific capabilities or actions you give an agent to accomplish its goals, such as reading files or searching the web.
- **Permission modes**: Global settings that control an agent's level of autonomy and how it uses its tools.

---

## LESSON 7: Building Production Agents with Claude Agent SDK

Building applications that go beyond conversation requires creating intelligent agents that do not just talk about tasks, but actually complete them. This module is the starting point for building sophisticated, tool-using agents with the Claude Agent SDK.

### Why Build Agents?

An agent is an assistant that can do more than just answer questions; it can perform actions. For example, an agent could read a dense, 50-page technical document and instantly produce a summary with the most critical information, saving hours of reading. Another agent could process a vendor contract, extract key terms like dates and payment details, and flag potential risks for legal review, all automatically.

This is the power of agentic AI. Applications can be created that interact with files, connect to APIs, and execute multi-step workflows to solve real business problems. Instead of just providing information, they become active participants in getting work done.

### What You Will Learn

This module covers how to grant Claude the ability to use tools. Tools are defined capabilities, such as reading a file from a computer or writing a new one.

The Claude Agent SDK simplifies this entire process, managing the complex interactions behind the scenes. The focus is on defining the task for the agent and providing the right tools for the job.

By the end of this module, functional agents that can process documents and generate structured, useful outputs will be built. This provides the foundational skills to start creating intelligent applications that can reason, plan, and act.

### Key Terms

- Agent
- Claude Agent SDK
- Tools

---

### Demo: Claude Agent SDK - Document Summarizer

The document summarizer demo constructs a practical tool using the Claude Agent SDK that can read a file, analyze its content, and produce a structured summary with key points. This process demonstrates how the SDK simplifies building applications that use tools.

The scenario involves creating an automated summarizer for a documentation team. The project has a simple structure:

- **src/document-summarizer.ts**: This file contains the core logic. The summarizeDocument function, which is the main deliverable, is implemented here.
- **src/sample-api-guide.md**: This is a sample markdown document used to test the summarizer.
- **src/index.ts**: This file contains a simple script to run and test the summarizeDocument function.

#### Video Transcript

> *Note: the video attached at this point in the course covers Claude Code skills, sub-agents, and plan mode rather than the Document Summarizer demo described on this page. The source `.srt` is named "Demo Configuring Claude Code For Multi-Agent Systems". Reproduced here as-is.*

Now let's talk about skills. Think of skills like a knowledge base for Claude. Now, here, inside my same `.claude` folder, I have a folder called skills, and this is where all of my skills go. For now I have a single skill called company-analysis.

Let's read that skill file. Now, here, we have YAML frontmatter. This is very important, because this is the only thing that loads into the context of Claude initially. Only these tokens that you see here is what gets loaded for Claude. All of the rest is only loaded as needed. When Claude determines that it needs company-analysis as part of the task, then it would load the rest of the skill. This is pretty powerful for context preservation.

There is a command I want to show you: `/context`. This is how you see how much context you've used up so far and how much you have left, so that you can take the appropriate action. Here you have your context usage at the top. Your system prompt is taking 10,000 tokens roughly, your system tools, your MCP tools, custom agents, memory, skills. As you can see, my single skill is using about 39 tokens. That's negligible in comparison to what the rest of these things are using. This is another reason why skills are pretty powerful.

Now to create a skill or to list the skills that you have, you just do `/skills`. Slash skills shows you what skills you have currently in the project. This is my company-analysis skill. Let me go back, and now let's create a new skill. To create a new skill, all you have to do is ask Claude: create a new skill about how to check the weather. Then it would go through a process of reading any skills you have here just to get the structure right. Here, as you can see, looking at the existing skill structure to follow the same pattern, and then it would create a new weather-checking skill. Here it is making a directory inside the skills folder, which will start showing up shortly. Here, it's asking me if I want to approve this. I will. Then as you can see, inside the skills folder, I have a new weather-checking skill. It's just another Markdown file in here. Again, your name, description, and allowed tools, and the rest of this only loads as needed.

You can clear the context by doing `/clear`. This frees up the context of Claude for new tasks. I'll do that now.

Now let's actually test our system. If you look at our agents, I have a people-finder, a weather-checker, and a web-researcher. Now, the people-finder agent is a specialist for finding company leadership, executives, organizational structure — when the user asks about the company's team, founders, and executives. Let me do: tell me about the founders of Meta.

Now, here, it's going to load CLAUDE.md. That's the first thing always, because that's where the instructions live. Now you can see, "I'll research Meta's founders for you using the people-finder agent." We didn't have to explicitly tell Claude to use the people-finder agent; it just realized from the intent that it could actually use the people-finder agent, and also from the description of that agent that's been loaded into Claude's memory.

Now, here, I'm going to approve all of these, just to speed things up. As you can see, it loaded a bunch of web searches. Did one search, then more web search. We can do Control-O to expand everything that Claude is doing. Now, this is what it's actually doing according to its instructions: it should use the company-analysis skill for structured methodology, then delegate to sub-agents as appropriate. It's using both the skill and the two agents we have here. It came up with a comprehensive report about Meta.

To quit Claude Code, you do `/quit`. Then let me clear this out. I hope that makes sense. We explored sub-agents, skills, memory files, how to create and edit all of these for both your project and your user directory. That's a pretty powerful way to use Claude Code in your day to day.

The last thing I want to mention is plan mode. Let me go inside Claude again. To enter plan mode, you hit Shift+Tab. As you can see here, if you hit Shift+Tab, now it's "accept edits" on, and then plan mode is on. We can just keep hitting Shift+Tab to cycle between these.

Now, to plan things, you can do: let's add tests to this project. Now we'll enter a special mode called plan mode. It won't write any code just yet, but it will plan what it's going to do, show you the plan, and then if you approve its plan, then and only then it proceeds. It will do some exploration of the project, and then it will come up with a plan. I'm not really interested in the task itself. I just want to show you how plan mode works.

Now here it finished its exploration of our code base, and as you can see, this is the plan. It asks you a few questions. It's clarifying the kind of testing you'd like — full project setup, basic test examples only, which is what I'm going to choose here. Then the framework — it asks you a couple of options here. Now I'll do Node's built-in test runner. Again, I'm not interested in the task. I just want to show you how this works. I'll submit my answers, and hopefully Claude will come back with a plan.

Now, it's called the plan tool, and it will design a plan for me. It's checking the version of Node used, checking some patterns. Again, I'm going to accept all of this because I just want to show you the outcome. That is done planning. Hopefully, it will present the plan to me now. I had to pick a slightly sophisticated task so that the planning makes sense. Plan mode takes significantly longer, but once you have a plan, it makes it super easy to break that plan down into tasks that you can let your Claude Code agents work on, either individually, in parallel, or in sequence.

It's created a plan. This is the plan that Claude came up with. I'll scroll all the way to the top to see where the plan begins. Here is Claude's plan: implementation plan to add basic test examples. It gives you an overview, some context, and implementation steps. First step, it will create a test file. Second step, it will create documentation, and then optionally it'll create a tsconfig. As you can see, it gives information about what the plan is; you can edit it, you can accept the edits automatically, or you can manually approve edits, or you can tell Claude what to change here. And that's plan mode.

#### Access the workspace

Access the workspace from the Cloud Resources tab and navigate to the lesson-05-agent-sdk/demo folder to find the demo code. If you want to run the code locally, you can also find it on GitHub.

#### Setup and Configuration

Before running the demonstration, the project environment needs to be set up.

##### Step-by-step setup

Install dependencies: From the root directory of the repository, run the following command to install the necessary packages.

```bash
npm install
```

Configure environment variables: The application requires an environment file to specify the model to use. Copy the example file to create the configuration.

```bash
cp .env.example .env
```

In the provided workspace, the `ANTHROPIC_API_KEY` is already configured. The `.env` file only needs to contain the `ANTHROPIC_MODEL`.

##### Troubleshooting setup

If errors are encountered during setup, check the following:

- **Error: ANTHROPIC_MODEL is not set**: This means the .env file is missing or was not created correctly. Ensure .env.example has been copied to .env.
- **Error: API key not found**: This should not happen in the provided workspace. When running this project locally, ensure the ANTHROPIC_API_KEY is set in the .env file.

#### Running the Demo

To execute the document summarizer, run the start script from the demo directory.

```bash
npm start
```

The script calls the summarizer function, which processes the sample document and prints the structured output to the console.

#### Code Walkthrough

This section examines the key parts of the code to understand how the agent works.

##### The summarizer function: document-summarizer.ts

This file contains the core logic for the agent.

- **Prompt design**: The documentSummarizerPrompt function creates a detailed prompt for Claude. It defines the agent's persona, a document summarization expert, provides a numbered list of instructions, and specifies the exact output format using markdown headings. This structured approach helps ensure a reliable and parseable response.
- **Agent SDK pattern**: The summarizeDocument function uses the query() function from the Agent SDK. This is the central piece of the agent's operation.
  - The prompt is passed to the query() function.
  - An options object with allowedTools: ["Read"] is also passed. This tells the agent that it has access to a tool named Read.
  - The code then iterates through the messages from the agent. When a successful result is received, it breaks the loop and proceeds.
- **Parsing the output**: After the agent returns its raw text response, the code uses regular expressions to parse the "Key Points" and "Summary" sections. This converts the unstructured text into the structured DocumentSummary object, which is easier to use in an application.

##### The test script: index.ts

This script demonstrates how to use the summarizeDocument function. It calls the function with the path to the sample API guide and then prints the extracted key points and summary to the console.

#### How the Agent Uses Tools Automatically

The most significant aspect of this demo is how the Claude Agent SDK handles tool execution automatically. There is no need to write any code to manage the tool-use loop. The process works as follows:

1. The agent receives the prompt, which asks it to read and summarize the document at a given file path.
2. The agent recognizes that to fulfill the request, it needs to read the contents of the file.
3. It sees that the Read tool is available because it was specified in the allowedTools option.
4. The Agent SDK automatically invokes the Read tool with the file path.
5. The agent receives the file's content from the tool.
6. It then proceeds to analyze the content and generate the key points and summary as requested in the prompt.
7. Finally, it returns the complete, formatted response.

This automation abstracts away the complexity of the ReAct (Reason and Act) loop, making it possible to focus on defining the agent's task and handling the final result.

---

### Exercise: Claude Skills - Contract Standardizer

In this exercise, you will build an agent that standardizes vendor contracts for legal review. You will use the Claude Agent SDK to create an agent that can read contract files, extract key terms, and write them into a standardized format.

Access the workspace from the Cloud Resources tab and navigate to the lesson-05-agent-sdk/exercise/starter folder to find your starter code. If you want to run the code locally, you can also find it on GitHub.

#### Exercise Goal

The goal is to implement the standardizeContract() function in the src/contract-standardizer.ts file. Your implementation will use the query() function from the Claude Agent SDK to instruct an agent to perform file reading and writing operations.

Upon completion, your agent will be able to process various contract formats and produce consistent, structured summaries.

#### Exercise Setup

Before you begin, make sure your environment is set up correctly.

##### Code structure

The exercise has the following structure. You will only need to modify src/contract-standardizer.ts.

- **src/contracts/**: Contains the input contract files for the agent to read.
- **src/standardized/**: The output directory where the agent will write the standardized contracts.
- **src/contract-standardizer.ts**: The file where you will write your implementation. It contains TODO comments to guide you.
- **src/index.ts**: The test runner that executes your standardizeContract() function. Do not modify this file.

##### Installation

To install the necessary dependencies, run the following command from the exercise's starter directory:

```bash
npm install
```

##### Authentication

The application requires your Anthropic API credentials to be configured.

Copy the example environment file:

```bash
cp .env.example .env
```

The .env file must provide ANTHROPIC_MODEL. The starter code is configured to use the model set in this file.

If you encounter an Error: ANTHROPIC_MODEL is not set, ensure you have created the .env file.

#### Your Tasks

Your objective is to complete the standardizeContract function located in src/contract-standardizer.ts. Follow the TODO comments in the file to complete the implementation.

##### 1. Call the agent with query()

First, use the query() function to invoke the agent. You must pass a configuration that includes the prompt and the tools the agent is allowed to use. For this task, the agent needs to read and write files.

- Pass the prompt created by the contractStandardizerPrompt() helper function.
- In the options object, specify the model and set allowedTools to an array containing "Read" and "Write".

```typescript
for await (const message of query({
    prompt: contractStandardizerPrompt(inputPath, outputPath),
    options: {
    model,
    allowedTools: ["Read", "Write"],
    },
})) {
    // ... handle messages
}
```

##### 2. Capture the raw result

The query() function returns an asynchronous stream of messages. You need to iterate over this stream to find the final result.

Inside the loop, check for a message where the type is "result" and the subtype is "success". When you find this message, capture its result property. This contains the raw output from the agent after it has completed its tasks.

##### 3. Implement error handling

Wrap your implementation in a try...catch block to handle any potential errors during the agent's execution. If an error is caught, you should re-throw it with a more descriptive message: "Failed to standardize contract: {original message}".

#### Running Your Solution

Once you have completed the TODOs in src/contract-standardizer.ts, you can test your implementation by running the test script from the exercise's starter directory.

```bash
npm start
```

The script will execute your function, and you should see output in the console as it processes the contracts.

#### Success Criteria

Your solution is successful if it meets the following criteria:

- The script runs and processes all contracts without any errors.
- New standardized contract files appear in the src/standardized/ directory.
- Each output file follows the standardized format defined in the prompt.
- The raw field in the object returned by standardizeContract() is correctly populated with the agent's final output.

---

### Exercise Solution: Claude Skills - Contract Standardizer

This solution demonstrates how to implement the standardizeContract function using the Claude Agent SDK to automate vendor contract standardization. It focuses on using a detailed prompt and file system tools to extract key information and generate consistently formatted output.

#### Video Transcript

In the exercise, you were tasked with building a contract standardization agent using the Claude Agent SDK. Let's walk through the solution step by step.

As you know, in the contracts folder, we have four types of contracts: consulting, email, SaaS, and vendor. Each of these is very different in the way it's written, and we don't want that. We want to standardize them for legal reasons or enterprise reasons. We want to standardize these contracts to follow a predefined format.

Now, I have a standardized folder here, where I will put my standardized output — or where Claude will write my standardized format. Right now, it's empty. Then the sample-contracts file is basically a code representation of those files. I have an ID, a file name, a path for each, and a description — now all of those four, just to make it easy for me to loop over them.

Then I have my contract-standardizer, which is the main agent that will do the work. Let's walk through the code for this one. Now, in line 9, we import `query`, which is again the main TypeScript function that lets us interact with the Claude Agent SDK. We define our standardized folder, and then we define our prompt.

The prompt is slightly more thorough than what you saw before: "You are a contract standardization expert. You have to read the contract at the input path, extract the key elements, and then write the standardized output to the output path." It will read from this folder, extract the key elements, and it will write to this folder. Let me collapse this.

Now here, we see a read, transform, and write pattern, which is very frequent in agentic scenarios. We want to read some file, perform some logic based on LLM reasoning, and then write the output. Now, the standardized format — we define it within the prompt, but you can have it outside: the contract summary, the parties, the term, financial terms, legal terms, and IP and data. Then if we see any red flags or missing terms, we flag them here.

We have some instructions for our agent. Again: use the Read tool, extract all business-critical terms, flag any missing or unclear terms, and then use the Write tool to save the standardized output.

Here in line 84, I have my main function, which is standardizeContract. It takes an input path and an output file name. The output path is the standardized folder plus the output file name. Then we run the main Claude SDK logic. Here, the query function takes a prompt, which is the prompt that we just defined, and options — in this case, it's model, and allow Read and Write, because we want the agent to read from the input folder and write the standardized contract to the output folder. We return the result, and then we look for a message type of "result" and a subtype of "success", which indicates that the agent has finished and there's a successful response. We map that result into rawResult, and we return that.

Then we have a file that we use to test, which is the index. In my index file, I have a test SaaS contract, which just finds the SaaS contract from the contracts that I have in the input folder, defines the output file name, which we provide to the prompt later, and then we standardize the contract — calling standardizeContract with the path (AKA the path of the input contract) and the output file name, which we will use to write the file to the standardized folder. We'll run the same logic for testing the email, and then we await both.

Let's run this and see what happens. To run this, you need npm run start. First, we will look at the SaaS agreement. If I expand this, I should see that my standardized folder now has a standardized SaaS agreement, which follows the same format that we told the agent to follow. Then we wait for the email proposal to be standardized as well. As you can see it already showed up here — the standardized email now follows the format that we told our agent to follow.

As you can see, to recap: we took messy contracts that are written in different styles from the input folder, we ran some logic with Claude, we asked it to standardize those contracts and write them into the standardized folder. This shows a powerful pattern, which is read, transform, and then write using the Claude Agent SDK.

#### Access the workspace

Access the workspace from the Cloud Resources tab and navigate to the lesson-05-agent-sdk/exercise/solution folder to find the solution code. If you want to run the code locally, you can also find it on GitHub.

#### Solution walkthrough

The main logic resides in src/contract-standardizer.ts. The core of this file is the standardizeContract function, which orchestrates the agent's work. The agent will read a file, extract important terms, and write a new, standardized markdown file.

##### The standardizeContract function

```typescript
export async function standardizeContract(
  inputPath: string,
  outputFilename: string
): Promise<StandardizedContract> {
  const outputPath = path.join(STANDARDIZED_FOLDER, outputFilename);

  try {
    const result = query({
      prompt: contractStandardizerPrompt(inputPath, outputPath),
      options: { model, allowedTools: ["Read", "Write"] },
    });

    let rawResult = "";

    // ... loop to process agent response ...

    return {
      inputPath,
      outputPath,
      raw: rawResult,
    };
  } catch (error) {
    // ... error handling ...
  }
}
```

This function performs a few actions:

- It constructs the full output path for the new file.
- It calls the query function from the Agent SDK, which initiates the agent's execution. It passes a detailed prompt and specifies that the agent is allowed to use the Read and Write tools.
- It processes the asynchronous response from the agent to capture the final result.

##### Prompt engineering

The effectiveness of this agent comes from a carefully constructed prompt. The contractStandardizerPrompt function creates a prompt that gives the agent clear instructions.

```typescript
const contractStandardizerPrompt = (inputPath: string, outputPath: string) => `
              You are a contract standardization expert.

              TASK:
              1. Read the contract file at: ${inputPath}
              2. Extract key contract elements and format into standardized template
              3. Write the standardized output to: ${outputPath}

              STANDARDIZED FORMAT:

              ## Contract Summary
              // ... markdown template ...

              INSTRUCTIONS:
              1. Use the Read tool to read the contract file
              2. Extract all business-critical terms
              3. Flag any missing or unclear terms in Risk Assessment
              4. Use the Write tool to save the standardized output
              5. Confirm the file was written successfully`;
```

This prompt is successful because it includes:

- A persona: "You are a contract standardization expert."
- A clear, high-level task list.
- A detailed template for the output format.
- Specific instructions on which tools to use and what kind of analysis to perform, like flagging missing terms.

##### Running the tests

The src/index.ts file is set up to test the agent with two different contracts from the src/contracts/ directory:

- **saas.txt**: A well-structured, formal agreement.
- **email.txt**: A very brief, informal email proposal.

Running npm start executes these tests, calling standardizeContract for each file and printing the input and output paths to the console.

##### Reviewing the output

After running the solution, two new files are created in the src/standardized/ folder. These files demonstrate the agent's capabilities.

**Well-structured contract output**

For the saas.txt file, the agent produces a detailed and accurate summary in standardized-saas.md.

- **Extraction**: It correctly pulls out names, dates, and financial figures and places them in the correct sections of the template.
- **Analysis**: The Risk Assessment section is particularly valuable. The agent goes beyond simple extraction and uses its expertise to identify what is missing from the contract, such as an auto-renewal clause, an SLA, and data breach notification requirements.

**Poorly-structured contract output**

The email.txt file is sparse and informal. The agent's output in standardized-email.md shows its ability to handle poor-quality input.

- **Identifies missing information**: The agent correctly fills the template with [NOT SPECIFIED] for the many missing terms.
- **Provides a critical assessment**: The Risk Assessment section is a strong warning. The agent correctly identifies that the email lacks essential legal elements and recommends drafting a formal agreement before proceeding.

##### Summary

This solution effectively builds an agent capable of a complex document processing task. The agent successfully uses file system tools to read source documents and write standardized outputs. By providing a detailed prompt with a clear persona, task, and output format, the agent can be guided to not only extract data but also perform valuable analysis, such as identifying risks and missing information in legal documents. This approach is highly effective for automating workflows involving varied and unstructured text.

---

### Module Summary

This module focused on building a functional agent capable of reading, analyzing, and writing files. The concepts were applied to create a document summarizer agent that performs real-world tasks, providing foundational skills in agent development.

Crafting clear instructions and providing an agent with the right tools allows it to perform its job automatically. This ability to give an agent access to tools is fundamental to building sophisticated applications.

These skills can be used to automate complex document workflows. For example, an agent can be created to read through multiple reports to pull out key data points, process customer feedback emails and categorize them by topic, or convert unstructured notes into a formatted summary.

#### Key Terms

- **Agent**: An AI system designed to perform actions and complete tasks by using a set of defined capabilities, known as tools.
- **Claude Agent SDK**: A software development kit that simplifies building applications that use tools by handling the tool-use loop automatically.
- **Tools**: Specific functions or capabilities, like reading a file or accessing an API, that are provided to an agent so it can interact with its environment and complete tasks.

---

## LESSON 8: Building a Claims Intake Agent with a stop_reason-Driven Loop

#### Video Transcript

Hi, and welcome to the first project of the course. A property insurance carrier takes hundreds of first-touch claims a day, and every one needs the same fast decision: what kind of claim is this, how serious is it, and who should handle it? Get it wrong and an adjuster finds out hours later. In this project, we build the agent that makes that first call, and the thing driving it is a single loop.

We have a finished agent running against eight real claim fixtures. Watch the terminal. Each claim comes in as a plain statement from a policyholder. The agent works it. It looks up the policy, gathers the facts, decides the claim type and severity, and then either routes it to the right adjuster queue or escalates it to a human. Eight claims, each one finishing on its own. No fixed script telling it the order.

Now that it is done, we get a summary. Seven of the eight claims were routed across four queues, and one was escalated because the agent wasn't confident enough to route it safely. Notice it knew the difference. It didn't force a guess on the hard one. It handed that one to a person with a structured summary.

Now, the moment I want you to see. This is a trace for a water damage claim, one turn per line. Water damage is ambiguous — it could be property damage, or it could be liability. Follow the turns: it looks up the policy, records the facts, and then right here, it asks the claimant a question. What was the source of the water? Nothing in the code asked it to do that. Here we have the model asking what was the cause of the flooding. No branch, no rule. It looked at the facts, saw the ambiguity, and decided a question was the right next step. Only after the reply — a burst supply line under the claimant's own sink — does it commit to property damage with high confidence and route it.

This is the whole idea of this course in one moment. The agent's plan came from the model, not from us.

You'll build this in three steps. First, the loop that drives every turn. Then the tool kit that gives the agent its actions, with a static audit that keeps the decision-making in the model and out of your code. Finally, the clarification and escalation that produced the moment you just saw. By the end, this whole thing is yours. Let's start with the loop.

### Welcome to the Project

In this project, you'll build the harness pattern that almost every production agent on the Claude API uses. Think of the role you're stepping into: the AI engineer whose job is to "build an agent that calls tools, decides what to do next, and knows when to stop." That work shows up on platform and applied-AI teams everywhere there's a high-volume, first-touch workflow — an insurance carrier triaging inbound claims, an IT help desk routing tickets, a support team handling refunds, a healthcare desk pulling history.

The business outcome you're building toward is first-touch triage: the step that decides whether a case goes to the matching specialist, gets a follow-up question, or escalates to a human reviewer with full context. Get that step wrong and an adjuster discovers the mismatch hours later. Get it right and your team takes back the minutes per case that the whole volume runs on.

Heads up — this is a hands-on, code-first project, a step up from the concept lessons and quizzes. You'll read and write real Python and drive a stop_reason loop against a pytest suite. Each step ships a starter/ with TODO blocks and a solution/ to check against, and the tests run offline with a scripted client — no API calls, no cost. If a term is new, that's expected: go a step at a time and lean on the comments in the starter files.

### See the Finished Project in Action

Before you build anything, take a look at where you're headed. The preview video shows the finished project running end-to-end against 8 realistic claim fixtures. You'll see the claims pile up in the terminal, each one terminating cleanly with either a route to one of four adjuster queues or an escalation to a human reviewer. The video closes on the trace file for one ambiguous water-damage claim, where the model emits a clarifying question to the claimant on its own before committing to a classification. That moment — the model choosing its own next step — is dynamic decomposition, and by the end of this lesson you'll have built it.

### In This Lesson You Will Learn How To

- Implement an agentic loop whose control flow is driven by response.stop_reason — terminating on end_turn, continuing on tool_use, and raising on any other value.
- Build a model-driven tool kit that exposes the agent's choices through tool schemas and Graceful Tool Failure, then verify with a static AST audit that decision logic doesn't leak into Python branches.
- Use clarification and escalation tools to make the agent's decomposition dynamic, so the next action emerges from what the agent just learned instead of from a pre-planned pipeline.

By the end of this lesson, you'll have a working claims intake agent for a property insurance carrier. The agent takes a claimant's opening statement and a policy id, gathers facts through a focused tool kit, classifies the claim into one of four types (property_damage, theft, liability, or auto), assesses severity, and chooses one of two terminal actions. It routes the claim to the matching adjuster queue when its classification is confident enough, and it escalates to a human reviewer when it isn't — with a structured handoff payload that names the candidate types and what would resolve the uncertainty.

You are not writing a fixed pipeline. The agent decides at every turn what to do next, based on what it has just learned. That distinction is the spine of the lesson.

### How the Project Unfolds

The project assembles in three cumulative exercises. Each one picks up where the previous one left off, so by the end of Exercise 3 you hold the full working project.

| # | Exercise | What you add |
|---|----------|--------------|
| 1 | Build the agentic loop | loop.py: the `while True:` body that triages on response.stop_reason. |
| 2 | Define the tool kit and add the anti-pattern audit | tools.py: four fact-gathering and classification tools, the Graceful Tool Failure structure, and four AST tests that audit loop.py against the named Module 1 anti-patterns. |
| 3 | Wire up clarification and escalation, run the fixtures end-to-end | tools.py extended with the three remaining tools (clarification plus two terminal tools), the system prompt, and the runner wiring. The agent now processes all 8 fixtures end-to-end. |

Each exercise leaves the project in a runnable state. Exercise 1 makes the unit tests for the loop pass. Exercise 2 brings the tool-dispatcher tests and the anti-pattern audit online. Exercise 3 makes `python -m claims_intake.run --all` work end-to-end against the live API.

### What You'll Have at the End

- A Python package, claims_intake, runnable as `python -m claims_intake.run --all`, that processes 8 fixture claims end-to-end and writes per-claim trace files, routing records, and escalation records.
- A unit test suite covering the loop, the tool kit, the fixture set, and four named anti-patterns. All 29 tests green.
- A reference implementation of stop_reason-driven loop control that you can lift into any later harness you build.

### Resources

- Starter code for Exercise 1: the exercises/01-loop/starter/ directory in the project workspace.
- Claude Messages API docs for tool use.
- A Claude API key with about $1 of credit (the full project, including iteration, comes in well under $10 on Haiku 4.5).

---

### The Agentic Loop Lifecycle

Before you build the claims intake loop, let's walk through the lifecycle on a toy example. A two-tool weather agent will do nicely. The point of this demo is to see the four moments of every agentic turn in isolation: send, inspect stop_reason, execute tools, thread results back.

#### The Four Moments of Every Turn

Every iteration of the loop does the same four things, in this order:

1. **Send.** You call client.messages.create(...) with the running message history, the tool schemas, and the system prompt. This is the only point where the loop talks to the model.
2. **Inspect stop_reason.** The response carries a stop_reason field, and that field is the signal that crosses the boundary between the model and your harness. It says what the model wants the harness to do next: keep going (tool_use), return (end_turn), or stop because something unplanned happened (max_tokens, pause_turn, refusal, stop_sequence).
3. **Execute tools.** If stop_reason == "tool_use", the response also contains one or more tool_use blocks. Each one names a tool and gives its arguments. You execute every one and collect the results.
4. **Thread results back.** You append the model's assistant turn to the message history, then append one user turn whose content is a list of tool_result blocks, each matched to its tool_use_id. Then you loop. The next iteration sends the extended history and the model picks the next move.

When stop_reason == "end_turn", you skip steps 3 and 4 and return. The model is done.

#### What "The Model Controls the Loop" Actually Means

Here's the part worth slowing down on. The loop you're about to write is mechanical. The same three or four lines triage stop_reason no matter what the agent is doing. What varies — what tool to call, when to call it, when to stop — lives inside the model. The harness's whole job is to give the model a faithful channel for that decision.

That sounds abstract, so here's a concrete version. Suppose the agent is gathering weather data. On turn 1 the model decides to call lookup_forecast("New York"). On turn 2 it sees a low chance of rain and decides to call lookup_forecast("Boston") because the user asked about both cities. On turn 3 it has enough information and produces a text answer with stop_reason == "end_turn". The harness has no idea which cities are involved, no idea how many turns the agent will take, no idea what order the forecasts will arrive in. And it doesn't need to know. It runs the same `while True:` body each turn.

#### Key Steps to Take Away

- The signal that drives control flow is response.stop_reason. Nothing else. Not the message text. Not a turn counter. Not the presence of a magic string.
- A tool_use response can contain multiple tool_use blocks in one assistant turn. You execute all of them and return all of their tool_result blocks in one following user turn.
- Anything other than tool_use or end_turn is an unplanned state. Raise an exception that names the offending value, instead of guessing.
- The trace is the lifecycle artifact. One JSON object per turn, with stop_reason and the tool_use blocks called, is enough to reconstruct any conversation after the fact.

#### A Small Worked Example

Here's the structure of the loop body in pseudocode. You'll write the real version in the next exercise.

```python
while True:
    response = client.messages.create(...)        # Send

    # Inspect
    if response.stop_reason == "end_turn":
        return FinalState(...)

    if response.stop_reason == "tool_use":
        # Execute tools
        tool_results = [
            {"type": "tool_result",
             "tool_use_id": block.id,
             "content": run_tool(block.name, block.input)}
            for block in response.content
            if block.type == "tool_use"
        ]
        # Thread results back: one assistant turn + one user turn with ALL results
        messages.append({"role": "assistant", "content": response.content})
        messages.append({"role": "user", "content": tool_results})
        continue

    raise UnexpectedStopReason(response.stop_reason)
```

Read that twice. The next exercise asks you to write a version of it on a real harness, with a real trace, against a real test suite.

---

### Exercise: Build the Agentic Loop

Picking up from the demo: you've seen the four moments of every agentic turn (send, inspect stop_reason, execute tools, thread results back). Now you'll implement those four moments in a real harness, against a real test suite, on top of the project's bootstrap scaffold.

#### What You're Learning Here

An agent harness is a loop the model controls. On each iteration the harness does one thing: send the messages to the model. Then it reads response.stop_reason to decide what to do next. The mental model to hold onto is separation of concerns — the harness owns the loop, the model owns the decision, and the signal that crosses the boundary is stop_reason.

Here's the contract in three lines:

- When stop_reason == "end_turn", the model is done. Return.
- When stop_reason == "tool_use", the model wants to use one or more tools. Execute every one, package the results into a single user turn of tool_result blocks, and ask the model again.
- Anything else is unplanned. Raise an exception that names the value.

The non-obvious bit — the one that bites almost every first agentic loop — is the multi-tool turn. A single assistant response can carry several tool_use blocks at once, and the matching protocol requires them all to come back in one following user turn, with the tool_use_ids lined up. Returning them as several user turns is the most common message-format error you'll hit, and the Claude API rejects it.

(See the preceding demo for a worked weather-agent example of the four moments in isolation.)

#### Now Apply It to the Claims Intake Loop

The good news: the starter package claims_intake is already wired together. The client factory, the Budget class, the Tracer, the ClaimSession dataclass, the FinalState dataclass, the UnexpectedStopReason exception, and the loop's signature are all in place. The `while True:` header, budget.check(), client.messages.create(...), and the per-turn token bookkeeping are provided. Your job is the body of the iteration: build the trace record, write it, and triage response.stop_reason.

#### What You'll Build

The function body of claims_intake.loop.run(...) between the API call and the implicit end of the `while True:` block.

#### Requirements

- The loop terminates only when response.stop_reason == "end_turn". It returns a FinalState carrying the messages, token totals, turn count, and the final assistant content.
- The loop continues only when response.stop_reason == "tool_use". It executes every tool_use block via tool_executor(block.name, dict(block.input)) and appends a single user turn whose content is the list of matching tool_result blocks.
- Any other stop_reason raises UnexpectedStopReason naming the turn and the offending value. No silent retry.
- Each iteration writes one JSON object to the tracer with these keys: turn, stop_reason, tool_calls, latency_ms, input_tokens, output_tokens. tool_calls is a list of {id, name, input} dicts, one per tool_use block in the response.

#### How This Exercises stop_reason-Driven Control Flow

Writing the triage body forces the loop to terminate on end_turn, continue on tool_use, and raise on anything else — which is the structural form of "the model controls the loop."

#### Resources

- Starter code: the exercises/01-loop/starter/ directory in the project workspace.
- Provided scaffolding to lean on: claims_intake/budget.py, claims_intake/tracer.py, tests/fakes.py.
- Claude Messages API tool-use format reference.

#### Verify

From inside starter/:

```bash
pip install -e ".[dev]"
pytest tests/test_loop.py -v
```

All 5 tests in test_loop.py should pass. They use a scripted FakeMessages client, so this runs offline and costs nothing.

The 5 tests, by name, cover every branch of the lifecycle:

- test_loop_terminates_on_end_turn
- test_loop_continues_on_tool_use
- test_loop_handles_multiple_tool_use_blocks_in_one_turn
- test_loop_raises_on_unexpected_stop_reason
- test_budget_raises_when_token_cap_exceeded

#### Troubleshooting

- **API message-format error on a multi-tool turn.** You probably returned the tool_result blocks in an assistant turn instead of a user turn. The matching protocol is assistant turn (with tool_use blocks) → user turn (with tool_result blocks). Check the role field on the message you appended.
- **test_loop_handles_multiple_tool_use_blocks_in_one_turn fails.** The test asserts that all tool_result blocks land in ONE user turn. If you appended one user turn per tool, you'll have one extra message in the history.
- **test_loop_raises_on_unexpected_stop_reason fails.** Your fallback path is silently continuing on max_tokens instead of raising. The whole point of the test is to lock in that the loop does not guess.

#### Stretch Challenges (Optional)

- Add a structured pause_turn handler that re-issues the request once before raising. Useful for long-running tool calls in later modules.
- Extend the trace record with a model field and a hash of the system prompt so traces from different prompts can be compared.

---

### Solution: Build the Agentic Loop

#### Video Transcript

In this exercise, we build the single most important piece of the whole project: the agentic loop. It's the function that drives every turn the agent ever takes. Here's the idea. An agent harness is a loop the model controls. By the end of this video, you'll have a loop whose control flow is driven entirely by the model's stop_reason. It returns on end_turn, continues on tool_use, and refuses to guess on anything else.

Here is the loop.py file from the starter files. Most of the harness is already here: the function signature that's highlighted, the messages list, the turn counter, and inside the loop, we have the create call and the token bookkeeping. What's missing is the part that makes this an agent. Right now, the loop sends one request then hits this NotImplementedError. Our job is to replace it. There are two tasks here: build a trace record for the turn, and triage on the model's stop_reason.

Our first task is the trace record. Before the loop makes any decision, we write down what is happening on this turn. This trace is the agent's flight recorder — one JSON line per turn. Later, we can reconstruct exactly what the model did and what it cost without rerunning anything.

Let me replace this with the tool_calls list and the tracer write function. The response content here can contain a mix of blocks: text the model writes, and the tool_use blocks. We keep only the tool calls, so we filter on the block type. The `getattr` with a default is just defensiveness, so a surprise block can't crash the trace. Then we write the record: turn, the stop_reason, the tools called, latency, and the tokens.

Our second task is the triage. This is the heart of the whole module. The model has just told us its stop_reason, and that single field is what decides what we do next. Not the text it wrote, not a turn counter — just the stop_reason. Let's handle those cases now.

Here I'm going to replace all these comments with the first case, which is end_turn. This means the model has finished. It has nothing more to ask for. We append the model's final turn, so the caller can read the reply, and we return the FinalState. Notice what we are not doing: not checking whether the text looks finished, not stopping on a turn limit. The loop ends here, and only here. Only because the stop_reason is end_turn.

And let's look at case two: this is tool_use. The model wants to call one or more tools before it can continue. Here we append the assistant turn. Then we walk its blocks; for every tool_use block, we hand the name and input to the tool_executor, and we wrap whatever comes back as a tool_result, tagged with the same ID the model used, so it knows which answer goes with which request.

Here's the detail people get wrong. Watch this line. All the tool results go back in one user turn, as a list. Ask for three tools, and that's still one user message with three tool_result blocks. Send them separately and the API rejects the conversation. Then we continue, and the loop sends again with the results now in the history.

Finally, the case for everything else. Maybe the model stops because it hits max_tokens, maybe it refuses. These are the states we did not plan for. We raise, and we name the turn and the offending value. We do not retry, and we do not treat max_tokens as success. A surprise should show up loudly, not hide inside the loop.

Three branches: return, continue, or raise. The function is done.

Now that the loop is written, how do we know it's correct? This starter ships with a test suite for exactly this loop, in the tests directory in the test_loop.py file. We didn't write these — they come with the exercise. They use a scripted fake client, so they run offline and cost nothing. Let's run them. Here's the Python program I'm running, and I see that all five tests have passed.

Let's look at what these five tests are. Here we have the test directory and the test_loop file. The first one checks the loop terminates on end_turn. The second checks if the loop continues on tool_use. Here we have the third one — this is an important one: when the model asks for several tools in one turn, it checks their results go back correctly in a single user turn. We have the fourth, that checks that the loop raises on an unexpected stop_reason. And finally, the fifth, that checks if the budget stops a runaway — this is when the token cap is exceeded. That's every branch we wrote, confirmed in a single command.

Let's take a step back and read what we have built. Nowhere does this loop read the model's words. Nowhere does it count turns against a ceiling. The decision — to keep going, to call tools, or to stop — lives in the model and reaches us through one field: the stop_reason. That's what we mean when we say the model controls the loop. This shape — send, inspect, act — is the skeleton of every agent you build in this program.

Our loop works, but it has no tools yet. That's the next exercise.

#### Step-by-Step Solution

Let's walk through the loop body one branch at a time.

**Step 1. Build the trace record.** Before the triage, extract the tool_use blocks from response.content for the trace's tool_calls field, then call tracer.write(...) with a dict of turn, stop_reason, tool_calls, latency_ms, input_tokens, output_tokens. The trace is your lifecycle artifact: anyone reading it later sees one JSON object per turn with the signal that drove control flow at that turn.

```python
tool_calls = [
    {"id": b.id, "name": b.name, "input": b.input}
    for b in response.content
    if getattr(b, "type", None) == "tool_use"
]
tracer.write({
    "turn": turn,
    "stop_reason": response.stop_reason,
    "tool_calls": tool_calls,
    "latency_ms": round(latency_ms, 1),
    "input_tokens": input_tokens,
    "output_tokens": output_tokens,
})
```

**Step 2. The end_turn branch.** Append the assistant's content to working_messages and return a FinalState. The assistant's last turn belongs in the message history so the caller can read the final text reply. This is the terminate-iff half of the contract: the loop returns only on end_turn, never on something that merely looks like a finished response.

```python
if response.stop_reason == "end_turn":
    working_messages.append({"role": "assistant", "content": response.content})
    return FinalState(
        messages=working_messages,
        total_input_tokens=total_input,
        total_output_tokens=total_output,
        turn_count=turn,
        final_content=list(response.content),
    )
```

**Step 3. The tool_use branch.** Append the assistant's content, then iterate over response.content, skipping non-tool_use blocks, calling tool_executor on each, and collecting matching tool_result blocks. All of them get appended in one user turn whose content is the list of tool_result dicts. Then continue. This is the continue-iff half of the contract, plus the multi-tool protocol the API requires.

```python
if response.stop_reason == "tool_use":
    working_messages.append({"role": "assistant", "content": response.content})
    tool_results: list[dict[str, Any]] = []
    for block in response.content:
        if getattr(block, "type", None) != "tool_use":
            continue
        result_content = tool_executor(block.name, dict(block.input))
        tool_results.append({
            "type": "tool_result",
            "tool_use_id": block.id,
            "content": result_content,
        })
    working_messages.append({"role": "user", "content": tool_results})
    continue
```

**Step 4. The fallback.** Anything else raises. The exception message names the turn and the offending value, so a downstream operator reading a crash log can see exactly what happened. This is the raise-on-unexpected half of the lifecycle: the loop does not guess on max_tokens, stop_sequence, pause_turn, or refusal. It surfaces the unplanned state.

```python
raise UnexpectedStopReason(
    f"turn {turn}: unexpected stop_reason={response.stop_reason!r}"
)
```

#### Solution Code

Compare your work to the full solution in the exercises/01-loop/solution/claims_intake/loop.py file in the project workspace. The reference for the multi-tool turn protocol is the Claude Messages API tool-use docs.

#### How the Solution Demonstrates the Agentic Loop

You just wrote a loop where response.stop_reason is literally the value that decides what the harness does next. The if/if/raise you typed is the structural form of "the model controls the loop." Read your own code back: nowhere does it read the model's text output, and nowhere does it count turns against a hard-coded ceiling. The decision authority lives in the model and crosses the boundary through stop_reason. That's the pattern every later module in this course extends — when you build a multi-agent orchestrator down the road, the outer coordinator's loop has the same structure as the one you just wrote.

#### Common Mistakes to Avoid (Optional)

- **Reading the message text to decide whether to stop.** It's tempting to check whether the last text block contains the word "done" or "finished." This breaks the moment the model says "we're done here" but means it as conversational filler, not as a control signal. stop_reason is the signal. Trust it.
- **One user turn per tool on a multi-tool response.** This is the most common message-format error in first agentic loops. The API rejects it with a confusing error about message ordering. The fix is always: all the tool_result blocks go in one user turn, with matching tool_use_ids.
- **Silently continuing on max_tokens.** A loop that re-issues the request on max_tokens looks robust until you discover it has been silently truncating outputs for weeks. Raise instead. If you need higher max_tokens, raise it explicitly; the loop should not paper over it.
- **Capping iterations with `while turn_count < 10`.** A counter cap masks runaway loops instead of fixing them. The provided Budget object is the right safety mechanism: it caps on token spend and wall-clock, both sourced from configuration, and raises BudgetExceeded when hit. Exercise 2's AST audit will fail your project if the counter cap creeps back in.

---

### Tools Are the Agent's API

You have a loop. Now you need to teach it what to do. The model only has the actions you give it through tool schemas — nothing more. This demo shows what those schemas look like on the wire, why Graceful Tool Failure matters, and how a static AST audit catches decision logic that sneaks back into Python.

#### Tools as the Action Space

Think of every tool schema as one entry on a menu the model reads. The model picks an item by name and fills in its parameters. The harness executes the item and threads the result back. That's the whole interaction.

A minimal tool schema looks like this:

```python
{
    "name": "lookup_policy",
    "description": (
        "Look up a policyholder's coverage record. Use this early in the "
        "conversation to confirm the policy exists. Returns coverage, "
        "deductible, status, and policy_holder."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "policy_id": {"type": "string", "description": "Policy identifier, e.g. POL-1001"}
        },
        "required": ["policy_id"],
    },
}
```

Two parts of this schema do more work than they look like they do.

The **description** is the only thing the model reads at runtime that tells it when to call this tool. Treat it like documentation written for the model. "Returns coverage, deductible, status" tells the model what structure comes back; "Use this early in the conversation" tells the model when to call it. A schema without that framing is a tool the model misuses.

The **required** list is the contract. If the model omits a required field, the API rejects the call before your dispatcher ever sees it. If the model adds an extra field, your dispatcher should ignore it gracefully. Categorical fields (claim_type, severity, queue) belong in enum so the model cannot invent a value outside the allowed set.

#### Graceful Tool Failure

Here's a distinction worth holding onto. A dispatcher that raises a Python exception on bad input crashes the loop. A dispatcher that returns a JSON object with is_error: true lets the model read the error and adapt on the next turn.

The format this module uses is:

```json
{
  "is_error": true,
  "error_category": "permanent",
  "is_retryable": false,
  "message": "policy_id 'POL-MISSING' not found"
}
```

The model reads this on its next turn just like any other tool_result. If it sees is_retryable: true and a transient category, it can retry. If it sees permanent, it should change tack — usually by asking the claimant a clarifying question or escalating.

Why does this matter so much? Because an exception bubbles out of the dispatcher, through the executor, into the loop, and onto your traceback — and the model never sees what went wrong. With Graceful Tool Failure, the erro

> ⚠️ **Source truncated here.** The source text for this demo page cuts off mid-word at "the erro". The sentence most likely continues "…the error becomes part of the conversation," but the remainder of this demo page was not captured.

---

### Exercise: Define the Tool Kit and Add the Anti-Pattern Audit

Picking up from Exercise 1: your loop in claims_intake/loop.py drives a model that calls tools and returns when stop_reason == "end_turn". But the tool kit is empty — the model has nothing to call. This exercise gives the model its action space and locks in the audit that keeps decision logic out of Python.

#### What You're Learning Here

The tool schemas you write are the agent's API. The set of tools you expose is the set of actions the model can take. So when the model has to choose between "ask a clarifying question" and "commit to a classification," it is choosing between two tool schemas you registered.

That has a sharp consequence: decision logic does not belong in Python. The moment your harness reads the model's text and branches on it, you've moved the decision out of the model. That looks helpful, but it's the named anti-pattern Module 1 is built around. The four structures that put decision logic back into Python are:

1. **Natural-language termination.** Using "done" in text to decide whether to stop.
2. **Integer-literal iteration caps.** `for _ in range(10)` or `while turn < N` as the primary stop mechanism. A Budget sourced from configuration is the safety net; an inline integer cap is not.
3. **Text-content completion checks.** Exiting because the response looks finished, instead of because stop_reason == "end_turn".
4. **`if claim_type == "..."` branching.** Python deciding what to do based on what the model said.

A static AST audit is how you keep them out. The four tests parse loop.py (and the package) into an AST and walk the tree looking for the structures that represent these anti-patterns. They catch the offending code statically, even when no unit test exercises that code path.

The preceding demo walked through what tool schemas look like on the wire, why Graceful Tool Failure is part of the conversation rather than an exception to the loop, and one AST test end-to-end. You'll build on that here.

#### Now Apply It to the Claims Intake Tool Kit

The starter for this exercise is your finished Exercise 1 code plus three new sites of work: an empty TOOL_SCHEMAS list, stubbed _err and _ok helpers, stub bodies for the four fact-gathering and classification dispatchers, and an empty test_antipatterns.py with one TODO per audit.

#### What You'll Build

Four tool schemas the model will call to gather facts and commit to a classification:

| Tool | Purpose |
|------|---------|
| lookup_policy(policy_id) | Returns the policy record from data/policies.json. |
| record_claim_fact(field, value) | Appends a normalized fact (incident_date, location, ...) to the case file. |
| classify_claim(claim_type, confidence, rationale) | Commits the model to one of the four claim types with a confidence in [0, 1]. |
| assess_severity(severity, rationale) | Commits the model to low / medium / high. |

Plus the Graceful Tool Failure helpers _err and _ok, the matching four dispatcher functions, and four AST tests in tests/test_antipatterns.py.

Exercise 3 will add the remaining three tools (request_clarification, route_to_adjuster, escalate_to_human) and the system prompt that pulls them together.

#### Requirements

- All four schemas are registered in TOOL_SCHEMAS with name, description, and input_schema. input_schema.required lists every parameter the dispatcher reads.
- Categorical fields use enum: claim_type against CLAIM_TYPES, severity against SEVERITIES.
- Tool errors return a JSON string with the format {"is_error": true, "error_category": "permanent" | "transient", "is_retryable": bool, "message": "..."}. Errors are never raised as Python exceptions to the loop.
- Each dispatcher validates its inputs and returns _err(...) on bad input.
- The four AST tests pass against loop.py. Each test is named for the anti-pattern it audits.

#### How This Exercises Model-Driven Tool Kits and the Anti-Pattern Audit

The schemas you write here are exactly the model's action space (decision logic lives in choosing among them, not in branching on text), and the AST audit you write alongside them is what catches Python branching if it sneaks back in.

#### Resources

- Starter code: the exercises/02-tools-and-audit/starter/ directory in the project workspace.
- Tool dispatcher tests already in place: tests/test_tools.py.
- Provided data: data/policies.json.

#### Task List

Work through these tasks in order. Each one names the goal, not the keystrokes.

*(The source course page lists the individual tasks in an interactive checklist that did not carry over as text.)*

#### Verify

```bash
pytest tests/test_antipatterns.py -v
pytest tests/test_tools.py::test_lookup_policy_returns_record \
       tests/test_tools.py::test_lookup_policy_unknown_id_returns_graceful_error \
       tests/test_tools.py::test_unknown_tool_returns_graceful_error \
       tests/test_tools.py::test_handler_exception_is_caught_as_transient_error -v
```

The four AST tests should be green. The four dispatcher tests above should be green. The rest of tests/test_tools.py references request_clarification, route_to_adjuster, and escalate_to_human, which you'll wire up in Exercise 3; those tests will still fail until then.

#### Troubleshooting

- **test_seven_tools_registered_with_schemas fails.** That test counts 7 tools; after Exercise 2 you have 4 of them. Expected. It goes green at the end of Exercise 3.
- **test_no_string_membership_against_text_in_loop flags an audit-only string.** Your audit may have used a string literal in an `in` test inside the audit itself. The audit parses PKG / "loop.py", not its own source. Double-check the path you parse.
- **A dispatcher crashes the test rather than returning an error.** Your handler raised instead of returning _err(...). The make_executor wrapper does catch exceptions and convert them to transient errors, but your own handler should prefer to return a graceful error rather than rely on the wrapper.
- **enum rejects a valid value.** Check that you used the list CLAIM_TYPES (or SEVERITIES) directly, not a different copy.

#### Stretch Challenges (Optional)

- Add a fifth AST test that fails if loop.py imports anything from claims_intake.tools other than the function or class signatures. A loop that knows about specific tool names has been tempted into branching on them.
- Add a lint that asserts every tool's description is at least 80 characters and mentions when to call the tool. Tool descriptions are documentation for the model, and a thin description is a bug.

---

### Solution: Define the Tool Kit and Add the Anti-Pattern Audit

#### Video Transcript

We already have a working loop, but the agent can't do anything yet because it has no tools. In this video, we do two things. First, we define the agent's tool kit. Then we write a static audit that proves our decisions stay in the model and never leak into Python. The tools we define are the agent's whole action space — its API. Let's build it.

Our first task is to define the tool schemas. I'm in tools.py, and I'll replace this empty TOOL_SCHEMAS list with four tools all at once, since it's a single list.

Let's take a look into one of these tool schemas, classify_claim as an example. The description is the instructions that the model reads on every turn: what the tool does and when to call it. One of the inputs this tool needs is the claim_type. It is an enum, so the model can only pick one of the four valid types. Confidence is pinned 0 to 1, and only the fields that the dispatcher truly needs are marked as required. The other three tools follow the same shape.

Next, we have two small helpers for the tool results. I'm going to replace this with the actual code, and here the design choice matters. When a tool fails, we do not raise a Python exception, because the model never sees one. Instead, we return the error as JSON; the model reads it on its next turn and adapts. This is Graceful Tool Failure. And a success is just the payload as JSON.

Now let's take a look at the dispatchers. These are the functions that actually run each tool. Each one does the same three things: read the input, validate it, then return ok or a graceful error. It never raises. I'll add them one at a time.

First, lookup_policy. This checks the ID, looks up the policy, and returns a graceful error if it is missing. Next, we have record_claim_fact — same idea: it validates the inputs, stores the fact, and returns ok. Then we have classify_claim. This one classifies the claim. It checks the type, the confidence range, and the rationale. Each bad case returns an error the model can read and fix, never a crash. The last one is assess_severity. This validates the bucket and the rationale, records it, returns ok.

We have four tools, four dispatchers, and not one of them decides anything. The model does. That's everything in the tools file.

Let's now look into the part that makes this rigorous. I'm switching to the test_antipatterns.py file. We keep saying the model decides, not the Python. This audit enforces it by reading our loop's own source as a syntax tree and failing if a banned pattern shows up. There are four checks here.

First, the string membership check. This flags anything like the word "done" in the model's text. That would be reading the model's words to decide when to stop — the exact anti-pattern.

Second, we have the iteration cap check. Let me replace this. This flags a `for` over a `range` of a literal, or a `while` compared to a literal number. A config-sourced budget is fine, but a magic number is not.

The third and the fourth follow the same recipe. The third one is the positive check: this one asserts that stop_reason is what breaks the loop. And the fourth, the claim_type branch check. This fails if any file branches on claim_type, because that moves a slice of the decision back into Python. Four structural rules, and the decision stays in the model. That's everything in this file.

Let's verify this. I'm going to open the terminal and test the anti-patterns. We see that we have the four checks we wrote, and everything has passed. The loop has no string-membership control flow, no literal cap. It does break on stop_reason, and nothing branches on claim_type.

Then we have the dispatchers. This is already available with the starter code, and the command names the four we care about. You can notice here that a good lookup returns the record, and an unknown policy returns a graceful error. An unknown tool returns a graceful error. Finally, any exception inside the handler is caught as a transient error. All four green — the tool kit works and it fails gracefully.

To summarize: we defined four actions, and those four are the only things the agent can do, and we wrote an audit that holds the line. A new action lands as a new schema. Any attempt to sneak a decision into Python fails the audit before it merges. That is what makes an agent trustworthy.

In the next exercise, we will give the agent the last three tools — the ones that let it ask a question or finish — and we will watch it run end to end.

#### Step-by-Step Solution

Let's build the tool kit up one piece at a time.

**Step 1. Write _err and _ok to the Graceful Tool Failure format.** The dispatcher leans on these on every error path. They return JSON, not Python exceptions, because the model has to read them on the next turn.

```python
def _err(category: str, retryable: bool, message: str) -> str:
    return json.dumps({
        "is_error": True,
        "error_category": category,
        "is_retryable": retryable,
        "message": message,
    })

def _ok(payload: dict[str, Any]) -> str:
    return json.dumps(payload)
```

This is what makes errors part of the conversation rather than exceptions to the loop: the model reads this on its next turn and adapts.

**Step 2. The four tool schemas.** Each one is a dict with name, description, and input_schema. Treat the description as documentation the model reads at runtime — it's the only at-runtime cue for when to call the tool. Use enum on every categorical field.

```python
TOOL_SCHEMAS: list[dict[str, Any]] = [
    {
        "name": "lookup_policy",
        "description": (
            "Look up a policyholder's coverage record. Use this early in the "
            "conversation to confirm the policy exists, what is covered, and the "
            "deductible. Returns coverage, deductible, status, and policy_holder."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "policy_id": {"type": "string", "description": "Policy identifier, e.g. POL-1001"}
            },
            "required": ["policy_id"],
        },
    },
    # ... record_claim_fact, classify_claim, assess_severity follow the same structure.
]
```

Notice that the model's action space is TOOL_SCHEMAS. The list literally enumerates the choices the model has.

**Step 3. The dispatchers.** Each handler reads inp, validates each field, and either records state on the session and returns _ok(...), or returns _err(...) on bad input. The dispatchers never raise.

```python
def _t_classify_claim(session: ClaimSession, inp: dict[str, Any]) -> str:
    claim_type = inp.get("claim_type")
    confidence = inp.get("confidence")
    rationale = inp.get("rationale")
    if claim_type not in CLAIM_TYPES:
        return _err("permanent", False, f"claim_type must be one of {CLAIM_TYPES}")
    if not isinstance(confidence, (int, float)) or not 0.0 <= float(confidence) <= 1.0:
        return _err("permanent", False, "confidence must be a number in [0,1]")
    if not isinstance(rationale, str):
        return _err("permanent", False, "rationale must be a string")
    session.classification = {
        "claim_type": claim_type,
        "confidence": float(confidence),
        "rationale": rationale,
    }
    return _ok({"recorded": True, **session.classification})
```

Every error path is Graceful Tool Failure: bad input is something the model gets to read and respond to.

**Step 4. The four AST audits.** Each one parses the relevant file with ast, walks the tree, and looks for the AST structure that represents an anti-pattern. The structural fact each audit checks is named in the test itself.

```python
def test_no_string_membership_against_text_in_loop() -> None:
    tree = _parse(LOOP_PY)
    offenders: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Compare):
            for op in node.ops:
                if (isinstance(op, ast.In)
                    and isinstance(node.left, ast.Constant)
                    and isinstance(node.left.value, str)):
                    offenders.append(ast.unparse(node))
    assert offenders == [], (
        "loop.py contains string-membership tests that may be driving control flow:\n  "
        + "\n  ".join(offenders)
    )
```

The other three audits follow the same structure — parse, walk, look for the bad AST node, fail if found. test_no_integer_literal_iteration_cap_in_loop flags `for _ in range(<int>)` and `while <var> < <int>`. test_stop_reason_is_loop_control flips the polarity and asserts that stop_reason is referenced and that a while loop exits via return/raise inside its body. test_no_claim_type_equality_branching_in_package walks every .py file in the package (skipping tools.py and pricing.py) and flags `claim_type == "..."` comparisons.

The payoff: anti-patterns get caught by structural rules rather than by case-by-case review.

#### Solution Code

Compare your work to the full solution in exercises/02-tools-and-audit/solution/. The interesting files are claims_intake/tools.py and tests/test_antipatterns.py.

#### How the Solution Demonstrates Model-Driven Tool Kits and the Anti-Pattern Audit

You just defined four actions and wrote four audits. The actions are dicts in TOOL_SCHEMAS — the only things the model can do. The audits look at the AST of loop.py and reject any structure where decision logic crosses from the model into Python. Together, these two artifacts hold the line that defines Module 1: the model decides, the harness executes. If a future change adds a fifth action, it lands as a new schema entry and a new dispatcher. If a future change adds a shortcut that branches on the model's text, it fails the audit before it merges.

#### Common Mistakes to Avoid (Optional)

- **Marking every field as required so the model can't omit anything.** It feels safe, but it forces the model to invent values when the case file doesn't actually carry them. Mark only the parameters your dispatcher truly needs. Optional fields are how the model says "I don't have this yet."
- **A thin tool description.** "Looks up policies." is not a description. The model reads this on every turn and uses it to decide whether to call the tool. A useful description names what the tool does, what it returns, and when to call it. Treat tool descriptions like the most-read code comment you'll ever write — because they are.
- **Raising in a dispatcher instead of returning _err(...).** Even though make_executor wraps handlers in try/except so a raised exception becomes a transient _err, that fallback should not be your design. The try/except exists for unexpected failures. Anticipated failures (bad input, missing record) should be Graceful Tool Failure by intent.
- **Using `claim_type == "..."` inside claims_intake/ outside the schema definition.** Even one branch on claim_type equality moves a slice of the decision back into Python. The AST audit test_no_claim_type_equality_branching_in_package will catch it. If you find yourself wanting to branch, ask whether the model could have decided this instead.

---

### Dynamic Decomposition vs. Prompt Chaining

Here's a contrast that comes up everywhere in agent design. Prompt chaining is a fixed pipeline. Dynamic decomposition is when the agent decides the next step based on what the previous step learned. This demo shows what each one looks like on the same ambiguous case, so you can read a trace and tell which structure produced it.

#### The Fixed Pipeline Shape

A prompt chain for claims intake looks tidy:

```
extract_facts(transcript) → classify(facts) → assess_severity(facts, type) → route(queue)
```

Each step is a single prompt call. Each step's output is the next step's input. The four steps are known up front, and the code that drives the pipeline is straight-line: call step one, call step two, call step three, call step four. For four of the eight fixture claims in this project — the unambiguous ones — this pipeline runs cleanly.

The other four expose why it fails.

Take claim_03_water_damage. The opening statement is: "my basement is flooded… hardwood buckled… drywall soaked." That sentence doesn't say whether the water came from the policyholder's own plumbing (property_damage) or from a neighbor's negligence (liability). A fixed classify(facts) step has to commit from the surface facts alone. It either guesses, and is wrong half the time, or it shells out to an extra "ask a clarifying question" step that wasn't in the original plan. And that "wasn't in the original plan" part is the whole problem. The pipeline cannot grow a new step from inspection of its own partial state.

#### The Dynamic Decomposition Shape

Now watch the same case go through the agentic loop. The model is given the same opening statement, the same tool kit, and the same system prompt. On turn 1 it calls lookup_policy. On turn 2 it calls record_claim_fact for two facts. On turn 3 it calls request_clarification("What was the source of the water in your basement?", ambiguity_between=["property_damage", "liability"]). The harness returns the scripted reply: "burst supply line under my own bathroom sink." On turn 4 the model calls classify_claim(claim_type="property_damage", confidence=0.95, ...). On turn 5 it calls assess_severity. On turn 6 it calls route_to_adjuster. On turn 7 stop_reason == "end_turn" and the harness returns.

That clarification on turn 3 was not in any plan. The model emitted it because it had inspected the facts in flight and noticed the ambiguity. The agent's decomposition into a clarification-then-classification chain emerged from looking at the partial state. Same loop, same tool kit, different observed behavior than on the unambiguous fixtures.

The other end of the spectrum is claim_06_low_confidence_escalation. Storm damage. The claimant cannot tell whether what hit their car was a tree limb or debris from a neighbor's shed; emergency services are blocking access. After one clarification the source is still unknown. A fixed pipeline has no graceful exit — it would commit to some classification with low confidence and route the claim to the wrong queue. The agentic loop's terminal-choice step lets the model pick escalate_to_human(reason="unresolved_ambiguity", structured_summary={...}) with confidence=0.45. The case lands in front of a human reviewer with the full context.

#### When Prompt Chaining Is the Right Shape

Prompt chaining is not the villain here. It's correct, and often better, for workflows where the steps are known in advance. A code-review system that splits "lint each file" + "type-check the integration" into a fixed parallel chain is fine. A document-classification pipeline that runs extract → classify → tag over a stream of structured documents is fine. The rule of thumb: when the right next action does not depend on what the previous step learned, fix the chain. When it does, dynamic decomposition is the only correct structure.

#### Key Steps to Take Away

- Prompt chaining commits to the step sequence up front. Dynamic decomposition lets the next action emerge from inspecting the partial state.
- The single observable difference is whether a step appears in the trace that was not in any pre-specified plan. If yes, that's dynamic decomposition. The clarification turn in claim_03_water_damage.jsonl is the canonical example.
- You don't need a new harness to get dynamic decomposition. The agentic loop from Exercise 1 produces it for free, once the tool kit includes request_clarification and the system prompt tells the model when to ask.
- Knowing which structure applies to your workflow is the engineering decision that comes first. Pick wrong and the symptom is "the model keeps doing one extra thing nobody coded" (you wanted a chain) or "the model commits wrong on half the cases" (you wanted dynamic decomposition).

---

### Exercise: Wire Up Clarification and Escalation, Run the Fixtures End-to-End

Picking up from Exercise 2: your tool kit lets the model look up policies, record facts, classify claims, and assess severity. But the loop has no way to terminate (no terminal tools) and no way to ask the claimant a follow-up (no request_clarification). This is the exercise that turns the agent on for real.

#### What You're Learning Here

The contrast from the demo is the mental model to hold onto. Dynamic decomposition is when the right next action depends on what the agent just learned. A prompt chain commits to its plan up front; the agentic loop lets the plan emerge from inspection of partial state.

For the claims intake project, this gets concrete. A claim that opens with "my basement is flooded" doesn't say whether the water came from the policyholder's plumbing or from a neighbor. The model can't tell from the surface facts. The right next action is request_clarification("What was the source of the water?"). The agent decides on that step after gathering the initial facts and noticing that two claim types are plausible. The harness doesn't script it — the system prompt names the condition under which the model should ask, then steps out of the way.

The same mechanism handles the other end: when even one clarification cannot produce a confident classification, the model picks escalate_to_human instead of route_to_adjuster. The terminal-choice step is itself a decomposition decision. It lives in the model, not in a Python branch on confidence < 0.6.

(Same loop you wrote in Exercise 1. Same _err / _ok format from Exercise 2. The new pieces here are the three remaining tools, the system prompt, and the fixture wiring.)

#### Now Apply It to the Claims Intake Project

The starter for this exercise is your finished Exercise 2 code plus four new sites of work: three tool schemas missing from TOOL_SCHEMAS, three stub dispatchers in tools.py, an empty SYSTEM_PROMPT in system_prompt.py, and a stubbed clarification_responses= line in run.py's _run_one.

#### What You'll Build

The full agent. After this exercise, running

```bash
python -m claims_intake.run --all
```

processes 8 fixture claims end-to-end. Six route cleanly to one of the four adjuster queues. One escalates to a human reviewer (claim_06_low_confidence_escalation, where the claimant cannot tell whether the storm damage came from a tree or from the neighbor's shed). One more (claim_03_water_damage) is ambiguous-but-resolvable and routes after the model asks a clarifying question.

#### Requirements

- request_clarification, route_to_adjuster, and escalate_to_human are registered in TOOL_SCHEMAS with valid input schemas. claim_type-bearing fields use enum.
- The matching dispatchers (_t_request_clarification, _t_route_to_adjuster, _t_escalate_to_human) are implemented per the contract in tools.py. Errors go through _err(...). Both terminal tools guard against double-terminal by checking session.terminal_called first.
- The system prompt covers: the four claim types with examples that distinguish edge cases, the three severity buckets with dollar-amount and injury cues, the step-by-step process the model should follow (look up the policy → record facts → clarify on ambiguity → classify → assess severity → terminal choice), and the rule that a NO_RESPONSE reply means commit or escalate, not re-ask.
- The fixture runner passes fixture["clarification_responses"] into the session so _t_request_clarification can return scripted replies.
- All 8 fixtures terminate cleanly with exactly one terminal record. claim_03 routes after at least one request_clarification turn. claim_06 escalates. claim_05 (unambiguous) routes without clarification.

#### How This Exercises Dynamic Decomposition

The agent's plan (clarify-then-route on claim_03, escalate on claim_06, no clarification on claim_05) emerges from the model inspecting its own partial state rather than from any harness-side branch you wrote.

#### Resources

- Starter code: the exercises/03-dynamic-decomposition/starter/ directory in the project workspace.
- The full 8 fixtures live under fixtures/claims/.
- Claude Messages API tool-use docs.
- An ANTHROPIC_API_KEY; a full --all run on Haiku 4.5 costs about $0.05.

#### Task List

Work through these tasks in order. Each one names the goal, not the keystrokes.

*(The source course page lists the individual tasks in an interactive checklist that did not carry over as text.)*

#### Verify

```bash
export ANTHROPIC_API_KEY=sk-ant-...
# On the Udacity (Vocareum) key? Use your voc- key above and also export:
export ANTHROPIC_BASE_URL="https://claude.vocareum.com"
python -m claims_intake.run --all
pytest tests/ -v
```

The code reads ANTHROPIC_BASE_URL automatically — no edits needed. Skip it with a voc- key and the run 401s. See Lesson 1 → "Accessing and Using the Claude API Vocareum Key."

runs/<ts>/summary.md should show all 8 claims terminating cleanly, each routed or escalated — the exact split depends on the model (the reference run produced 7 routed, 1 escalated; smaller models may leave some claims short of a terminal decision). The full pytest suite (29 tests across test_loop, test_tools, test_fixtures, test_antipatterns) should be green.

#### Troubleshooting

- **All claims terminate in escalate_to_human.** The system prompt's terminal-choice clause is probably backwards or missing. Re-read step 6 of the process you wrote: route when confidence is at least 0.6 and severity is set.
- **claim_03 routes without any request_clarification.** Either the prompt doesn't name the "ask one focused question when the claim type is ambiguous" rule, or ambiguity_between is missing from the schema (the model uses that hint to decide whether to clarify).
- **request_clarification always returns NO_RESPONSE.** Your substring matcher is comparing the question to the keys without lower-casing both sides. The keys in fixture["clarification_responses"] are short keywords like "source", "locked", "police". Match case-insensitively.
- **The model calls both route_to_adjuster and escalate_to_human.** Your dispatcher guard on session.terminal_called is missing or in the wrong place. The check must be the first thing the dispatcher does, before any input validation.
- **BudgetExceeded on long claims.** The default token cap is 500k input per claim. If a claim is hitting it, the model is probably looping on clarifications. Check that your NO_RESPONSE handling tells the model not to re-ask the same question.

#### Stretch Challenges (Optional)

- Add a --interactive mode to run.py that takes claimant input from stdin instead of fixtures, so the agent can be used live.
- Cap request_clarification at 3 per claim via a session-level counter so the model cannot loop on clarifications. This is not an anti-pattern, because it's a session-state guard, not a control-flow signal. The loop still exits on stop_reason; the cap just makes one extra tool return an error if exceeded.
- Add a Sonnet-4.6 baseline to compare against the default Haiku 4.5. The cost difference is roughly 6x; the routing-accuracy difference is what you're after.

---

### Solution: Wire Up Clarification and Escalation, Run the Fixtures End-to-End

#### Video Transcript

This is the one that brings the whole project to life. Our agent can already look up a policy, record facts, classify, and assess severity, but it can't handle uncertainty yet, and it can't finish. Here's the objective, and it has a name: dynamic decomposition. We give the agent tools to ask a question and to finish, and then we watch its plan emerge from the facts, not from our code. Three new tools to do it: one to ask the claimant a clarifying question, and two terminal tools to route the claim or escalate it. This is where the agent stops being a pipeline and starts making its own plan.

First, let's add the three new schemas. I'm in tools.py, adding the tool schemas to the end of where we had left off. Let's take a look at request_clarification. Its ambiguity_between field is an enum of claim types with a minimum of two. The model can't ask a weak question — it has to name the candidate types it's trying to tell apart, and that makes the question sharper.

Then we have the two terminal tools, which are about how the agent finishes. And notice escalate_to_human needs a full structured summary — six named fields, because a human reviewer reads exactly those, not the chat.

Let's now move on to the dispatchers for these three tools. Still in tools.py, I'll add them one after the other. First, request_clarification. This is the clever one. It records the question, then matches it against the fixture's scripted replies. A match returns the claimant's answer; otherwise, NO_RESPONSE. That's how we simulate a claimant in a test.

Next, we have route_to_adjuster. This guards against a second terminal call, and it refuses to run until classification and severity both exist. Finally, we have escalate_to_human — same guard, plus it requires all six summary fields before it will escalate. Every failure here is a graceful error the model can read, never a crash.

Now the policy. I'm switching to system_prompt.py. Here's the important part: none of the insurance knowledge lives in our Python. The harness is generic; all of the domain — the claim types, the severity buckets, the process — lives in this system prompt.

A couple of things to point out as it goes in. This line is what makes the magic moment possible: water from the policyholder's own plumbing is property damage; water from a neighbor's negligence is liability. That's exactly the distinction the agent will need to ask about. And read step 6: if confidence is at least 0.6, route; otherwise escalate. That threshold lives in the prompt, not in Python, which is exactly why the audit from the last exercise passes. The constraints below do the real work: on NO_RESPONSE, don't re-ask — commit or escalate — and never call both terminal tools.

Finally, the last piece in run.py. This is just one line. Each fixture carries a few scripted replies, and now the clarification tool can find them.

The project is now complete. Let's verify this by switching to the terminal, and here I'm going to call the water damage claim. You can notice here that the claim comes back routed after one clarification.

Now, here's the full batch I captured earlier. This has all eight claims. Seven have been routed across the four queues, and one has been escalated — the one the agent isn't confident enough to route. Same loop for every one of them.

And the full suite: let's check this against all the test cases that we have. You can notice all 29 tests have passed — the loop, the tools, the audit, and the fixtures all hold together.

Let's take a look at the trace. I'm switching back to the trace for the recently executed run. You can notice here how the run starts with looking up the policy. It requests clarification, records the claim fact, assesses severity, and routes to the adjuster. Here, the model inspected the facts, noticed the ambiguity, and chose to ask. That is dynamic decomposition. That's what separates a real agentic loop from a prompt chain in a costume.

This loop — the one you started the module with — is the foundation for everything you will build next.

#### Step-by-Step Solution

Let's wire up the three remaining tools, the prompt, and the runner.

**Step 1. The request_clarification schema and dispatcher.** The schema's ambiguity_between parameter is the model's signal of why it's asking. The dispatcher matches the question against the fixture's scripted replies case-insensitively, and returns the matching reply or "NO_RESPONSE".

```python
{
    "name": "request_clarification",
    "description": (
        "Ask the claimant ONE clarifying question to disambiguate the claim "
        "type or fill a critical missing fact. Use only when the claim type "
        "is genuinely ambiguous between two or more types. Returns the "
        "claimant's reply, or NO_RESPONSE if the claimant cannot answer."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "question": {"type": "string"},
            "ambiguity_between": {
                "type": "array",
                "items": {"type": "string", "enum": CLAIM_TYPES},
                "minItems": 2,
            },
        },
        "required": ["question", "ambiguity_between"],
    },
},
```

```python
def _t_request_clarification(session, inp):
    question = inp.get("question")
    candidates = inp.get("ambiguity_between")
    if not isinstance(question, str):
        return _err("permanent", False, "question must be a string")
    if not isinstance(candidates, list) or len(candidates) < 2:
        return _err("permanent", False, "ambiguity_between must list at least two candidate types")
    session.clarifications_asked.append({"question": question, "candidates": list(candidates)})
    qlow = question.lower()
    for pattern, reply in session.clarification_responses.items():
        if pattern.lower() in qlow:
            return _ok({"claimant_reply": reply})
    return _ok({"claimant_reply": "NO_RESPONSE"})
```

This is the clarification half of dynamic decomposition: a tool whose call the model decides to emit based on what it learned from earlier tool results.

**Step 2. The two terminal tools.** Each starts with the double-terminal guard. route_to_adjuster requires both session.classification and session.severity to be set; escalate_to_human requires structured_summary to carry all six required fields. Both append the record to a JSONL file in the run directory.

```python
def _t_route_to_adjuster(session, inp):
    if session.terminal_called:
        return _err("permanent", False, "terminal tool already called this claim")
    # validation, build record, _append_jsonl, set session.routing, return _ok(...)

def _t_escalate_to_human(session, inp):
    if session.terminal_called:
        return _err("permanent", False, "terminal tool already called this claim")
    # validation, missing-field check, build record, _append_jsonl, set session.escalation
```

This is the terminal-choice half of dynamic decomposition: the model picks between routing and escalation based on its own confidence, not a Python branch on confidence < 0.6.

**Step 3. The system prompt.** This is the only place the domain of insurance claims handling appears in prose. The harness is generic; the prompt teaches the model the four claim types, the three severity buckets, the step-by-step process, and the constraints (one clarification per missing piece, NO_RESPONSE means commit-or-escalate, never both terminal tools).

The first four claim-type definitions matter most. Without distinguishing "water from your own plumbing is property_damage; water from the neighbor's negligence is liability," the model has no way to know what to ask the claimant about. The system prompt does that work.

This is where the model's decision authority is named. The tool schemas are the action space; the prompt is the policy.

**Step 4. The fixture wiring.** One line in run.py's _run_one:

```python
session = ClaimSession(
    claim_id=fixture["claim_id"],
    policy_id=fixture["policy_id"],
    run_dir=run_dir,
    policies=policies,
    clarification_responses=fixture.get("clarification_responses", {}),
)
```

This is what makes "dynamic decomposition" observable: the fixture's scripted replies are exactly the conditional next steps the model chooses to take only when it asks.

#### Solution Code

Compare your work to the full solution in exercises/03-dynamic-decomposition/solution/. Run it end-to-end with `python -m claims_intake.run --all`. The interesting trace to read is runs/<ts>/traces/claim_03_water_damage.jsonl (one will be generated when you run the project).

#### How the Solution Demonstrates Dynamic Decomposition

You just built an agent whose plan is not in the harness. The harness runs the same `while True:` body whether the claim is unambiguous (no clarification turn), ambiguous (one clarification turn), or unresolvable (one clarification turn followed by escalation instead of routing). The variation across those three observed structures lives entirely in the model. Read three traces side by side (claim_01, claim_03, claim_06) and you can see dynamic decomposition for what it is: the same code producing different per-case plans because the model inspects state at each step. That ability is what separates a real agentic loop from a prompt chain dressed up to look like one.

#### Common Mistakes to Avoid (Optional)

- **Forcing escalation in Python on confidence < 0.6.** It's tempting to add a wrapper that checks the model's confidence and forces escalate_to_human. That moves the terminal decision from the model into Python and trips the AST audit from Exercise 2. The threshold belongs in the system prompt, where the model reads it and applies it.
- **Letting the model retry on NO_RESPONSE.** Without a prompt rule that says "NO_RESPONSE means commit or escalate, do not re-ask," the model will sometimes loop on the same clarification and burn through the budget. The system prompt does the work; the harness doesn't need a counter.
- **A vague ambiguity_between schema.** If the model can pass anything in ambiguity_between, it has no incentive to think before asking. The enum: CLAIM_TYPES + minItems: 2 constraint forces the model to name the candidates it's trying to distinguish. That alone improves the quality of the clarifying questions the model emits.
- **A structured_summary schema that is loose.** Listing all six required fields in escalate_to_human's structured_summary.required means the model cannot escalate without naming the root cause, the candidates, the case facts, the recommended action, and the confidence. The downstream human reviewer reads exactly those fields. A loose schema means the escalation arrives empty.

---

### The Agentic Loop Review

#### You Just Built the Agentic Loop Pattern from End to End

Nice work. Across three exercises, you learned how to:

- **Implement an agentic loop driven by response.stop_reason.** Your loop.run(...) returns on end_turn, continues on tool_use, threads multi-tool blocks back in a single user turn, and raises on anything else. That contract is the spine of every later harness this course builds.
- **Implement a model-driven tool kit, and verify it with a static AST audit.** Your tool schemas in tools.py are the agent's action space; your dispatchers return Graceful Tool Failure JSON rather than raising exceptions; the four AST tests in test_antipatterns.py make sure decision logic stays in the model, not in Python branches.
- **Make decomposition dynamic with clarification and escalation.** Your request_clarification tool plus your terminal-choice tools (route_to_adjuster, escalate_to_human) let the agent inspect its own partial state and choose what to do next: clarify, route, or escalate. The trace for claim_03_water_damage shows the model emitting a clarification on its own, without any Python branch telling it to.

The three pieces hold together: the loop drives execution, the tool kit is the action space, and the system prompt is the policy.

---

## LESSON 9: Engineering a Long-Conversation Context Strategy for a Retail Support Copilot

#### Video Transcript

Hi. This is our second project: context engineering. Picture a retail support copilot, where the same customer keeps coming back against one account. A refund yesterday, a cancellation this morning, a card update right now — all of it to remember. Replaying the whole transcript every turn grows the bill forever, and the model starts dropping facts. Instead, we engineer the context. We decide what survives, what gets compressed, and where each piece sits.

Let me run the finished harness. It's working on a 48-turn transcript — one customer, three issues. It pulls the 12 case facts, summarizes the two resolved threads under a token cap, and keeps the active issue, the card update, byte-for-byte exact. Then it assembles one context file and an auditable budget. Now it is running six questions against the compressed context. Then it runs the case-facts-stripped variant against two questions, Q1 and Q6.

Now that the run has completed, let's open the assembled context. This layout is the whole point: case facts at the top, resolved summaries in the compressible middle, and the active issue verbatim at the bottom — right where the next turn lands. Nothing important is buried where the model loses it.

Now let's look at the budget. The raw transcript was about 38,000 tokens, and the assembled context is around 16,000 tokens. That's a reduction of nearly 57%, with a methodology line a reviewer can audit. Same memory, flat cost.

Now let's look at the payoff. I'm going to open the two eval files side by side. On the left, we have eval.jsonl, where six diagnostic questions are asked against the full context that we just built — and all six pass here. On the right, we have eval_control.jsonl, the control: the same context with the case facts stripped out. It re-asks only the two questions whose answers should depend on that block. And you can notice that question six has failed, because it does not have the case facts.

In this project, you'll build this across four exercises: trim a verbose tool response, extract the case facts, build the counter and compressor, then assemble it all with the budget. And by the end, this harness is yours. Let's start with the pruner.

### In this lesson, you'll learn how to:

- Trim a verbose tool response down to exactly the fields the immediate decision needs, and explain why each kept field earns its place
- Pull the important case facts out of a long transcript into a small, structured block that survives compression, with a strict schema that fails loudly rather than guessing
- Count tokens honestly and use that count to compress the already-resolved parts of a conversation, while keeping the live part word for word
- Assemble the final context with the most important facts at the top and bottom edges, where the model pays the most attention

By the end, you'll be able to keep a long-running support conversation coherent without paying the full cost of replaying every prior turn.

Heads up — this is a hands-on, code-first project, a step up from the concept lessons and quizzes. You'll read and write real Python across four steps (prune → case facts → compress → assemble), each verified by a pytest suite. Every step ships a starter/ with TODO blocks and a solution/ to check against. Most tests run offline; a few call the token-counting endpoint with your bundled key. If a term is new, that's expected: go a step at a time and lean on the comments in the starter files.

### What You'll Build

You'll build a working context-engineering harness for a retail customer-support copilot. It loads a 48-turn transcript that covers three issues for the same Pantry Plus account: a refund that's resolved, a subscription cancellation that's resolved, and a payment-method update that's still active.

The harness pulls the important case facts into a persistent block, summarizes the two resolved threads under a tight token cap, keeps the active thread exactly as written, and assembles all of it into one context.md with the case facts up top, the summaries in the middle, and the live conversation at the bottom. It also writes a budget.json that shows the before-and-after token math so anyone can audit it.

Then we prove it works. The harness runs six diagnostic questions against the assembled context and against a control version that has the case-facts block stripped out. With the block in place, the answers hold up. With it removed, one of them fails. That failure is the visible proof that the case-facts block is doing real work.

### How the Project Unfolds

The project comes together in four exercises. Each one builds on the last, and by the end of Exercise 4 you'll have the whole thing running end to end.

| # | Exercise | What you add |
|---|----------|--------------|
| 1 | Trim the verbose lookup_order response | pruner.py: pick just 5 fields out of 57, with a short justification for each. An automated check confirms the pruner never calls the model. |
| 2 | Pull case facts into a persistent block | case_facts.py: extract 12 fields in one Claude call, with a strict schema that raises an error on missing data instead of quietly filling in blanks. |
| 3 | Build the token counter and the compressor | tokens.py counts tokens one consistent way; compressor.py summarizes the resolved threads and keeps the active one exact; run.py writes the budget. |
| 4 | Assemble and explain the layout | assemble.py places the facts at the top, summaries in the middle, and the live thread at the bottom. Then `python -m retail_context.run --all` runs the whole pipeline, and the eval plus control proves the case-facts block does real work. |

Each exercise leaves the project runnable with its tests passing, so you're never far from something that works.

### What You'll Have at the End

- A Python package, retail_context, that runs with a single command and produces a full set of auditable files: context.md, budget.json, case_facts_call.json, eval.jsonl, and eval_control.jsonl.
- A budget.json you could hand to a design review: per-section token counts that add up to the total, a reduction percentage against the baseline, and a plain note on how the numbers were measured.
- A context.md a reviewer can actually read: case facts at the top, resolved summaries in the middle, the active issue verbatim at the bottom, each section clearly labeled.
- A test suite covering every piece, all green.
- A reference pattern you can lift into any future project once the conversation gets too long to just send the whole history every time.

### Resources

- Starter code for Exercise 1 lives in 01-prune-tool-output/starter/ in the project workspace.
- The Claude token-counting endpoint reference (https://docs.anthropic.com/en/api/messages-count-tokens).
- A Claude API key with about a dollar of credit. The full project, with a few iterations, comes in well under ten dollars on Haiku 4.5.

---

### Tool Context Pruning vs. LLM-Driven Filtering

#### Key takeaways

- A verbose tool response is the raw thing the backend knows. The agent's decision is narrow. For a return or refund, only five fields matter: order_id, order_date, order_total_usd, fulfillment_status, and return_eligible_until.
- Decide which fields to keep in code, not by asking the model at runtime. It's free, instant, and identical every run, where the model approach costs an extra call, adds latency, and varies.
- Give each kept field one sentence of why. That sentence shows you understood the decision. It's the part that really gets graded, not the list itself.
- If a field you expect is missing, fail loudly. A silent fallback lets the agent cite a value the model invented from an incomplete record.

#### A small worked example

Here's the structure of the pruner. You'll write the real version against the full fifty-seven-field fixture in the next exercise. Notice how small it is: a fixed list of the fields we keep, a check that raises if any are missing, and a return that pulls exactly those fields in order.

```python
KEPT_FIELDS: tuple[str, ...] = (
    "order_id",
    "order_date",
    "order_total_usd",
    "fulfillment_status",
    "return_eligible_until",
)


def prune_lookup_order(raw: dict) -> dict:
    missing = [f for f in KEPT_FIELDS if f not in raw]
    if missing:
        raise PrunerMissingFieldError(f"missing required kept fields: {missing}")
    return {field: raw[field] for field in KEPT_FIELDS}
```

---

### Exercise: Trim the Verbose lookup_order Response

Picking up from the demo: you saw the 57-field raw response, the slim 5-field version we actually want, and why doing the trimming in code beats asking the model to do it. Now it is your turn to build that trimmer against the real data.

Here is the idea in one breath. A tool hands back everything the backend knows about an order. But for return and refund reasoning, only five fields actually matter. So we decide which five to keep in plain Python code, not by asking the model. Keeping it in code makes it fast, free, and predictable every time.

The part that trips people up is the missing-field case. It is tempting to quietly use raw.get(field) and return a partial result when a field is absent. That feels safe until you notice the agent has been refunding orders against a None total for a week. So we do the opposite: if a required field is missing, we raise loudly.

#### What you'll build

The full retail_context/pruner.py module: KEPT_FIELDS, PrunerMissingFieldError, prune_lookup_order, and a short "why we keep this field" note for each of the five fields.

#### Requirements

- KEPT_FIELDS is a tuple (not a list) of exactly 5 field names, in this output order: order_id, order_date, order_total_usd, fulfillment_status, return_eligible_until.
- prune_lookup_order(raw) returns a dict with exactly those 5 fields, in that order. No extra keys, no reordering.
- If raw is missing any required field, prune_lookup_order raises PrunerMissingFieldError and the message names the missing fields.
- The module docstring carries one short "why" line per kept field, naming the return/refund decision it supports. Be specific (return_eligible_until is the deadline the agent compares against today's date), not generic.
- The pruner has no anthropic import. An automated check confirms the code never calls the model — an LLM-driven version fails that check even if the kept fields are correct.

#### Where things live

- Starter code: 01-prune-tool-output/starter/
- The 57-field fixture: data/lookup_order_response.json
- The test file you are verifying against: tests/test_pruner.py

#### Verify

From inside starter/:

```bash
pip install -e .
pytest tests/test_pruner.py tests/test_antipatterns.py::test_pruner_has_no_anthropic_import -v
```

All 5 tests should pass, and none need an API key — the pruner is plain code. The tests confirm the fixture really is verbose, the kept set is exactly the 5 named fields in order, the trimmed output is small, missing fields fail loudly, and the module never imports anthropic.

#### Troubleshooting

- **The "exact kept set" test fails on dict order.** Build the output in KEPT_FIELDS order, not in raw's order: {f: raw[f] for f in KEPT_FIELDS}. Python dicts keep insertion order, and the test checks it.
- **The "missing field" test fails because you returned a partial dict.** You used raw.get(field). Switch to the explicit guard: collect the missing names, raise if the list is non-empty, then build the result.
- **The no-import check fails after a refactor.** Something added an import anthropic for an unrelated helper. Keep all model calls out of this module.

#### Going further (optional)

Write a second pruner for a different tool (say lookup_customer, which returns ~30 fields where only 3 matter for triage). The pattern carries over; the kept set and reasons do not.

---

### Solution: Trim the Verbose lookup_order Response

#### Video Transcript

In this video, we'll take one big tool response and trim it down to the few fields the agent really needs. When our support agent looks up an order, the lookup_order tool returns 57 fields. To decide a return or a refund, it only needs five of them. We'll build a small pruner that keeps those five and drops the rest. No model call, no guessing.

Let's open one of the real responses given in the starter code. This is what the tool hands back: 57 fields for one order. It has the loyalty points, device fingerprint, warehouse pick lane, and so on. Every field is a token the model has to read and a chance to get distracted. Most of these don't help in deciding a refund.

Let's switch back to pruner.py. Here we have three tasks. Let's take them one at a time.

The first one is the justification, which we have to fill in here. This is the part graded by a reviewer. You submit the project, a reviewer reads your justification and checks one thing: does each field map to a return or a refund decision? A vague line like "important for orders" would not pass. For each field, we write one short sentence naming the decision it supports.

Let's drop these sentences in now. Each of these fields answers a different question. Who placed the order? When was it placed? How much did it cost? Where is the order now? Let's look at the last one. This is the deadline the agent checks against today's date to decide if the customer can still return. Of all 57 fields, this is the one the decision leans on the most.

Let's look at the second task now. This is the list of fields we want to keep. We need to replace this empty tuple with the five field names that we mentioned above. This has to be in the order we want them out. A couple of quick things: this is a tuple, not a list. The order is locked, and a later change can't quietly reshuffle it. And it's decided once, when the file loads. It's these fields every single time.

Finally, we have the function itself. Here we replace this TODO task with this piece of code. Here we are checking for the missing fields. If any of the five aren't in the response, we raise an error that names exactly which ones are gone. There are no quiet defaults, no blanks filled in. A broken tool response is a real problem, and the agent should notice it loudly. Notice there's no model call anywhere in this file. We never ask the model what to keep — a test checks that next.

Now that the file is complete, let's check if it is correct. I'm going to open the terminal and run these tests. The starter code has these tests for the pruner, and it also has the audit. They run offline and they cost nothing. Let me run them. You can see all five tests have passed.

Let's open the test file and see what they check. Here you can notice that the first check confirms if the response is genuinely big — which means, does it have at least 40 fields? We are pruning something real. Here's the second one: this will check if the output is exactly our five fields in order, so there's nothing more and nothing less. Here's the third check, which checks the pruned output stays under 200 tokens. This is our real savings. Finally, here's our fourth test, which removes a required field and confirms we raise the error instead of returning a half-empty record.

Let's now open the anti-patterns test. You can notice here, we have this test, and this one reads our file and fails if it finds a model import anywhere. "No model call" isn't just a promise — it is enforced here.

One thing that you can try on your own is to remove one of those five named fields and call the pruner. You'll get that error instead of a silent gap.

Let's take a step back and look at what we did. What matters lives in the code: five fields, decided once, explained in the docstring, and guarded by a test. There's no model call, no guessing, and the same result every single time. That's the pattern to reach for first.

In the next one, we go from pruning one response to compressing a whole growing transcript, where the same idea meets a token budget.

#### Key Takeaways

- The decision about which fields matter lives entirely in code, decided once at module load, not re-figured out by the model on every call.
- A short, specific "why" line for each kept field shows you understand how it feeds the decision. The field name alone would not show that.
- An incomplete response fails with a named exception, so a hole in the data never slips through as a partial dict the agent mishandles.
- No model call, no anthropic import. The same five fields come back in the same order every time.

#### Step-by-Step Solution

**Step 1. The justification docstring.** One short "why" line per kept field, each naming the return or refund decision that field supports. A generic line like "important for orders" technically names a field you kept, but it doesn't show you understand why it matters. Be specific.

```python
"""Deterministic tool-output pruning for the verbose `lookup_order` response.

Why each kept field is the only one that matters for return/refund reasoning:
  - `order_id`              — identity. Without it the agent cannot tie the
                              order back to the customer or the CRM.
  - `order_date`            — anchors the return-window math (most policies are
                              "N days from order date" or "N days from delivery").
  - `order_total_usd`       — caps the refund; the agent cannot refund more than
                              the customer paid.
  - `fulfillment_status`    — decides refund vs cancel; "delivered" routes through
                              returns, "in_transit" through cancel.
  - `return_eligible_until` — the deadline the agent compares against today's date
                              to decide eligibility. This is the field that does the
                              most real work in the whole 57-field response.

Implementation: plain field selection in code, no model call. There is no
`anthropic` import here, and an automated check confirms it.
"""
```

**Step 2. The contract constant.** A tuple, not a list. The five field names in the order we want them to appear in the output. Because it's a tuple defined at module load, the kept set is fixed in code, not re-derived on every call.

```python
KEPT_FIELDS: tuple[str, ...] = (
    "order_id",
    "order_date",
    "order_total_usd",
    "fulfillment_status",
    "return_eligible_until",
)
```

**Step 3. The loud failure mode.** A small custom exception so a missing field is catchable and easy to spot in logs. Subclassing KeyError keeps it friendly for code that already treats missing keys as a kind of failure.

```python
class PrunerMissingFieldError(KeyError):
    """Raised when the raw tool response is missing one of the required kept fields."""
```

**Step 4. The projection.** Two lines of real work: build the list of missing fields, raise if it isn't empty, then return only the kept fields in order. No .get(...), no defaults, no try/except around the lookup. We want an incomplete response to surface, not hide.

```python
def prune_lookup_order(raw: dict) -> dict:
    missing = [f for f in KEPT_FIELDS if f not in raw]
    if missing:
        raise PrunerMissingFieldError(
            f"lookup_order response is missing required kept fields: {missing}"
        )
    # Preserve KEPT_FIELDS order in the output dict.
    return {field: raw[field] for field in KEPT_FIELDS}
```

Compare your work to the full solution in 01-prune-tool-output/solution/retail_context/pruner.py in the project workspace. This kind of code-only pruning is a common first move: reach for it before considering anything model-driven.

#### Common Mistakes to Avoid (Optional)

- **Falling back to raw.get(field) "to be safe."** That quietly turns an incomplete response into a partial dict the agent will mishandle. The strict guard is the defense, and the test enforces it.
- **Letting the kept set grow to seven or eight fields "just in case."** Every extra field is a token cost paid on every call and one more thing for the model to latch onto by mistake. Keep exactly the five with a documented decision link; adding a sixth means documenting the decision it supports.
- **Reaching for an anthropic import to "let the model decide."** That's the anti-pattern the automated check catches. Here the pruning is deliberately code-only; letting the model pick fields is slower, costlier, and unpredictable.

---

### The Persistent Block Pattern

#### Key takeaways

- Compression throws away narrative. Anything you can't afford to lose needs to live in a structured block the compressor can't reach, placed above the part of the context that gets compressed.
- The case-facts block is structured: a fixed set of fields, a fixed order, clear section headers. The agent finds values by name instead of hunting through prose.
- Extraction is done by one model call, because the transcript is natural language and a regex would be brittle. Rendering is deterministic: the same facts always produce the same block.
- If a required field is missing, fail loudly and list what's missing. The silent alternative is the agent confidently reading back null or a fabricated value.

#### A small worked example

Here's what the rendered block looks like. You'll write the extractor and the renderer in the next exercise.

```markdown
# Case Facts

**Customer.**
- `customer_id`: CUST-88421

**Refund (resolved).**
- `refund_order_id`: ORD-77310
- `refund_amount_usd`: $22.14
- `refund_status`: processed

**Subscription (resolved).**
- `subscription_id`: SUB-22119
- `subscription_plan`: Pantry Plus Monthly
- `subscription_cancel_reason`: duplicate_charge
- `subscription_status`: cancelled_with_prorated_refund

**Payment update (active).**
- `active_payment_method_last4`: 4242
- `new_payment_method_last4`: 7782
- `payment_update_failure_code`: AVS_MISMATCH
- `payment_update_status`: in_progress
```

Read it twice and look at the status tokens: in_progress, AVS_MISMATCH, cancelled_with_prorated_refund. Those are exactly the values that survive in a structured block but get smoothed away in a narrative summary.

---

### Exercise: Extract Case Facts into a Persistent Block

Picking up from the last exercise: your pruner is in place. Now you build the persistent block — a small, structured set of facts that lives above the part of the context that gets compressed, so it survives every turn.

Here is why it matters. A compressor throws away narrative. If the agent needs a structured fact later — an order ID, a refund amount, a status token — and that fact only lived inside narrative that got summarized away, it is gone. So we pull those facts out before compression and put them in a fixed, named block the model can always re-read by field.

The part that trips people up is validation. It is tempting to build the CaseFacts straight from the model's JSON and trust the prompt to keep it honest. It will not — sometimes the model drops a field, returns null, or hands back an empty string. So we check every field is present and non-empty, and raise loudly if not. Silent gaps would mean the agent confidently cites a value the model made up.

#### What you'll build

The full retail_context/case_facts.py module: REQUIRED_FIELDS, the CaseFacts dataclass with its to_markdown() method, CaseFactExtractionError, _SYSTEM_PROMPT, and extract(transcript, *, model=None, log_path=None).

#### Requirements

- REQUIRED_FIELDS is a tuple of exactly the 12 names in the module-docstring TODO: customer_id; refund_order_id, refund_amount_usd, refund_status; subscription_id, subscription_plan, subscription_cancel_reason, subscription_status; active_payment_method_last4, new_payment_method_last4, payment_update_failure_code, payment_update_status.
- The CaseFacts dataclass holds those 12 fields with explicit types (str for IDs, status tokens, and last4 strings; float for refund_amount_usd).
- CaseFacts.to_markdown() opens with `# Case Facts` and groups the fields by issue (Customer / Refund (resolved) / Subscription (resolved) / Payment update (active)) as bold inline labels, in REQUIRED_FIELDS order.
- _SYSTEM_PROMPT asks for a strict result: every field required, null when truly missing (never invented), snake_case status tokens copied verbatim, refund_amount_usd numeric, and JSON only (no prose, no code fences).
- extract(...) makes one complete_with_system call, parses the response with _parse_json (provided), writes the audit log to log_path if given, checks every field is present and non-empty (raising CaseFactExtractionError(missing=..., raw=...) if not), and returns a typed CaseFacts.

#### Where things live

- Starter code: 02-case-facts-block/starter/
- Provided helpers: complete_with_system in retail_context/client.py, _parse_json in case_facts.py
- Verify against: tests/test_case_facts.py

#### Task List

Work through these in order. Each names the goal, not the keystrokes.

*(The source course page lists the individual tasks in an interactive checklist that did not carry over as text.)*

#### Verify

Unit tests first (no API key needed):

```bash
pytest tests/test_case_facts.py tests/test_pruner.py tests/test_antipatterns.py::test_pruner_has_no_anthropic_import -v
```

All 10 tests should pass. They check the structure: 12 names in REQUIRED_FIELDS, 12 fields on the dataclass, to_markdown() opening with `# Case Facts` and keeping the snake_case tokens verbatim, and a populated CaseFactExtractionError.missing.

To try the real extraction (about $0.01 on Haiku 4.5):

```bash
ANTHROPIC_API_KEY=sk-ant-... python3 -c "
from pathlib import Path
from retail_context import case_facts, transcript
t = transcript.load('data/transcript_48turns.json')
facts = case_facts.extract(t, log_path=Path('runs/ex2-smoke/case_facts_call.json'))
print(facts.to_markdown())
"
```

On the Udacity (Vocareum) key? Use your voc- key and also export ANTHROPIC_BASE_URL="https://claude.vocareum.com" in the same shell (or prepend it to the command). The code reads it automatically — no edits. Without it, a voc- key 401s.

Read the rendered block: every field present, IDs and amounts copied exactly, snake_case status tokens preserved.

#### Troubleshooting

- **The header/order test fails.** You used `## Case Facts` (level-2) instead of `# Case Facts` (level-1), or the snake_case tokens are missing. Render status values exactly as they appear on the dataclass — no title-casing, no spaces.
- **The live extraction raises with payment_update_failure_code missing.** The model returned null because the prompt did not force it to copy the token. Tighten the prompt: call it a "snake_case status token copied verbatim from the CRM" and give an example (AVS_MISMATCH).
- **JSON parse fails with "Expecting value: line 1 column 1".** The model wrapped its answer in a code fence. _parse_json handles that — make sure you call it, not json.loads directly.

#### Going further (optional)

Add a --re-extract flag that ignores the cached extraction log and re-runs the call, so you can iterate on the prompt without deleting case_facts_call.json by hand.

---

### Solution: Extract Case Facts into a Persistent Block

#### Video Transcript

In the last exercise, we built a pruner that trims one tool response down to five fields. This time we go bigger. We take a whole support transcript and pull out the handful of facts that have to stay with the agent on every turn. That's the case-facts block. It sits at the top of the context and survives compression. The model can always re-find a fact by name. One Claude call extracts the facts, and a strict guard makes sure the model can never invent something it didn't find. All of this in one file, case_facts.py, with four tasks to fill in.

Our first task is the fields list. Let's replace this empty tuple with the 12 fields we want to keep, in the order we want them. This order is the contract. The prompt names the keys in this order, the dataclass declares them in this order, and the renderer prints them in this order. And the fields are grouped by issue — the one transcript covers three issues for the same customer: a refund, a subscription cancellation, and a payment update still in progress.

Here's the second task: the data itself and how it renders. Let's drop in the dataclass and its Markdown. Here, these data types are chosen on purpose. The refund amount is a number, so we can format it as money. Everything else is text. The card's last four stays text too — it keeps any leading zeros instead of turning into a plain number. And the status token stays exactly as written.

Now let's look at the rendering. This opens with a Case Facts header, then one labeled group per issue. Each fact has its own line with its name in backticks. It's readable Markdown, not a wall of JSON, so anyone can scan it and find a fact by name.

The next task is the system prompt. This is the heart of it. There's no agentic loop here, no tools, no back-and-forth. One call, one JSON object. The prompt is our only lever for making it reliable. Like the justification last time, this prompt is graded by a reviewer, who checks that the system prompt reliably returns clean JSON.

Let's paste it in. You can notice here that the system prompt names every key with its type and a short example. Then we have the rules. Every field is required. If the model can't find one, it must return null and should not invent anything. IDs and card digits need to stay exactly the same, and the amount has to be a plain number with no dollar sign. And the output is JSON only. There's no prose and no code fences. We want this to parse, not to read well.

The last task is the extract function. Here we want to make one call, then we check the result hard before we trust it. Let's paste the body in. Here we build a message from the full transcript. Here we are making the call, and we parse the reply. This `_parse_json` is already given to us, so it quietly strips a stray code fence if the model adds one. If there is a log path, we write an audit file which contains the model, the token counts, and the raw output.

Now here's the most important line. We check every field for the three ways it can come back empty: the key is missing, or the value is null, or there is a blank string. If any field fails, we raise an error that names exactly what's missing. We never quietly fill a blank. A made-up value would flow downstream, and later the eval would confidently report a fact that was never in the transcript. Only after that guard passes do we build the block, casting each field to its proper type.

Now that all tasks have been completed, let's test this. And we can see all ten tests have passed. The first one checks if the fields tuple has exactly 12 entries. The second one checks if all three issues are covered — refund, subscription, and payment. The third one checks the dataclass really declares every one of those fields, and the fourth one checks the rendering, that it opens with the Case Facts header. The fifth one checks the error names the missing fields. The other five are from the last exercise: the four pruner tests and the audit that keeps the pruner free from any model calls.

Let's take a step back and see what we have done in this video. We turned a long transcript into 12 facts in a fixed order, rendered as readable Markdown, behind a guard that fails loudly instead of inventing. That block sits at the top of the context on every turn and survives compression. That's why the model can recall a status token from turn three, even 40 turns later.

Next, we build the token counter and the compressor that runs alongside this block.

#### Key Takeaways

- Twelve required fields, defined once, render in the same order in the prompt, the dataclass, and the Markdown. That fixed order is what makes the block easy to scan across runs.
- The block is Markdown with a `# Case Facts` heading and grouped, labeled fields, so a reviewer can find any fact by name.
- The system prompt is the first line of defense: every field named, JSON only, and null as the only sanctioned answer for something missing — "do not invent."
- The strict guard checks three failure modes (absent key, null, empty string) and raises rather than letting a hole flow silently into a later answer.

#### Step-by-Step Solution

**Step 1. The contract.** Twelve fields, in the order they render in to_markdown() and the order the prompt names them. The prompt, the dataclass, and the renderer all walk the same order, and that's what keeps the block readable run after run.

```python
REQUIRED_FIELDS: tuple[str, ...] = (
    "customer_id",
    "refund_order_id",
    "refund_amount_usd",
    "refund_status",
    "subscription_id",
    "subscription_plan",
    "subscription_cancel_reason",
    "subscription_status",
    "active_payment_method_last4",
    "new_payment_method_last4",
    "payment_update_failure_code",
    "payment_update_status",
)
```

**Step 2. The dataclass and the rendering.** Explicit types: float for refund_amount_usd, str everywhere else (status tokens are snake_case strings, and last4 strings keep their leading zeros). to_markdown() opens with a level-1 `# Case Facts` heading and groups fields by issue with bold labels, so a reviewer can scan top to bottom.

```python
@dataclass
class CaseFacts:
    customer_id: str
    refund_order_id: str
    refund_amount_usd: float
    refund_status: str
    # ... eight more fields ...

    def to_markdown(self) -> str:
        return (
            "# Case Facts\n\n"
            "**Customer.**\n"
            f"- `customer_id`: {self.customer_id}\n\n"
            "**Refund (resolved).**\n"
            f"- `refund_order_id`: {self.refund_order_id}\n"
            f"- `refund_amount_usd`: ${self.refund_amount_usd:.2f}\n"
            f"- `refund_status`: {self.refund_status}\n\n"
            # ... subscription and payment-update groups ...
        )
```

**Step 3. The strict system prompt.** Every field listed by name with its type. null is the only allowed answer for a missing field, and "DO NOT invent" is in the prompt word for word. Status tokens have to come back in their exact snake_case form. Output is JSON only: no prose, no fences.

```python
_SYSTEM_PROMPT = """You are extracting structured transactional facts from a long
customer-support transcript. ...

Return ONE JSON object with EXACTLY these keys and types:

  customer_id                  : string         (e.g., "CUST-88421")
  refund_order_id              : string         (e.g., "ORD-77310")
  refund_amount_usd            : number         (e.g., 48.99 — numeric, not "$48.99")
  ...

Rules:
- Every field is required. If a field cannot be located in the transcript, set it to
  the JSON value null — DO NOT invent.
- Preserve identifiers verbatim. Preserve `last4` values as zero-padded strings.
- Preserve status tokens verbatim (snake_case strings exactly as they appear).
- Output ONLY the JSON object. No prose, no markdown, no code fences."""
```

**Step 4. The extraction call and the strict guard.** One model call, then validation. The guard checks three conditions, because the model has three ways to fail: the key is missing, the value is null, or the value is an empty string. If anything is on that list, raise. Only after the guard passes do we build CaseFacts with explicit str(...) and float(...) casts, so a stringified number becomes a real float and a numeric ID becomes a real string.

```python
def extract(transcript, *, model=None, log_path=None):
    user = f"Transcript:\n\n{transcript.full_text}"
    text, in_tok, out_tok = complete_with_system(
        _SYSTEM_PROMPT, user, model=model, max_tokens=2048
    )
    raw = _parse_json(text)

    if log_path is not None:
        log_path.parent.mkdir(parents=True, exist_ok=True)
        log_path.write_text(json.dumps({
            "model": model or get_model(),
            "input_tokens": in_tok,
            "output_tokens": out_tok,
            "raw_output": raw,
        }, indent=2))

    missing = [
        f for f in REQUIRED_FIELDS
        if f not in raw or raw[f] is None or raw[f] == ""
    ]
    if missing:
        raise CaseFactExtractionError(missing=missing, raw=raw)

    return CaseFacts(
        customer_id=str(raw["customer_id"]),
        refund_order_id=str(raw["refund_order_id"]),
        refund_amount_usd=float(raw["refund_amount_usd"]),
        # ... nine more typed casts ...
    )
```

Compare your work to the full solution in 02-case-facts-block/solution/retail_context/case_facts.py in the project workspace. After a live --build run, the auditable record lands at runs/<id>/case_facts_call.json.

#### Common Mistakes to Avoid (Optional)

- **Typing refund_amount_usd as str because the model "sometimes returns a string."** That's the wrong fix. The prompt should make the model return a number, and the dataclass should stay float so a stringified number raises early. Loosening the type just hides the bug.
- **Skipping the `f not in raw` check because raw[f] is None covers it.** It doesn't. Sometimes the model leaves the key out entirely, not as null but absent. The membership check is your defense against a KeyError in production.
- **Catching CaseFactExtractionError in the caller and carrying on with a partial dict.** That brings back the exact silent failure the guard exists to stop. If extraction fails, surface it — retry, switch model, fix the prompt — don't ship a partial block downstream.

---

### Coherent Budgets and Tiered Compression

#### Key takeaways

- A token budget is a measurement, not a guess. Use one counting function, in one module, called from everywhere, and record which method you used in the artifact.
- Which counting method you pick isn't graded. Using the same one consistently across the project is. An automated check confirms no other module rolls its own.
- Resolved threads get summarized because their facts have settled. The active thread gets preserved word-for-word because any detail might still matter. A guard stops you from accidentally summarizing the active thread.
- Use a structured summary prompt (outcome, then three to six facts, then resolution). A vague prompt produces a thin paraphrase that passes the token cap but loses every useful fact.
- The per-section token counts should sum to the assembled total. If they don't, something counted differently than the canonical path.

#### A small worked example

Here's the structure of the compressor's per-segment dispatch. You'll write the real version against the forty-eight-turn fixture in the next exercise. The whole idea is visible right here: resolved segments go through the model call, the active one gets joined straight from the raw turns, and we raise if there's no active segment at all.

```python
def compress(transcript, *, model=None):
    summaries = {}
    active_text = ""
    active_id = ""
    for seg in transcript.segments:
        if seg.status == "resolved":
            summaries[seg.issue_id] = summarize_segment(seg, model=model)  # one model call
        else:
            active_text = "\n\n".join(t.render() for t in seg.turns)        # byte-exact
            active_id = seg.issue_id
    if not active_id:
        raise RuntimeError("Transcript has no active segment.")
    return Compressed(summaries=summaries, active_text=active_text, active_issue_id=active_id)
```

> ⚠️ **Note:** the source text for this demo snippet ends without the closing `)` on the final line. It has been closed here so the sample parses.

---

### Exercise: Compress Resolved Segments with a Coherent Budget

Picking up from the last exercise: your pruner and your case-facts extractor are in place. Now you build three pieces that work together — one token counter everything measures with, a compressor that summarizes the finished parts of a case but keeps the live part exactly as-is, and a budget.json file that ties the numbers together honestly.

Two ideas drive this. First, one counter, used everywhere: the compressor's "stay under 500 tokens" cap only means something if the same counter measures both the cap and the result. Second, an asymmetry: threads that are already resolved can be summarized, but the active thread cannot, because any turn-by-turn detail might still matter to the answer.

The part that trips people up is the urge to summarize the active segment too, "for consistency." Good instinct in normal code — wrong here. The whole point is the asymmetry: resolved goes through the model, active is preserved byte-for-byte. A guard in summarize_segment enforces it, and a test checks the active text was never touched.

#### What you'll build

- count(text) and methodology() in retail_context/tokens.py.
- The compression prompt at retail_context/prompts/compression_prompt.md.
- summarize_segment(...) and compress(...) in retail_context/compressor.py.
- The budget dict in retail_context/run.py:_build.

#### Requirements

- tokens.count(text) returns an int. When ANTHROPIC_API_KEY is set, it uses the SDK's messages.count_tokens endpoint. Otherwise it falls back to len(text) / _CHARS_PER_TOKEN, with a max(1, ...) guard so non-empty strings never report 0.
- tokens.methodology() returns a string naming the path actually in use — the same string that lands in budget.json.
- prompts/compression_prompt.md carries the 3-part structure (outcome -> 3-6 facts -> resolution), the rules for copying values verbatim, and the 500-token cap.
- summarize_segment refuses any segment whose status is not "resolved" (raise ValueError naming the issue_id and status). On a resolved segment it loads the prompt, builds the user message with issue_id and turn range, calls complete_with_system(system, user, model=model, max_tokens=1024), and returns a Summary with the issue_id, text, and token counts.
- compress runs the dispatch: resolved -> summarize, active -> byte-exact via "\n\n".join(t.render() for t in seg.turns); raises if there is no active segment. Returns a Compressed with the summaries dict, the active text, and the active issue_id.
- The budget dict in run.py:_build has six keys: token_counter_methodology (from tokens.methodology()), baseline_tokens, assembled_tokens (the sum of the per-section values), reduction_pct (rounded to 2 decimals, guarded against a zero baseline), per_section_tokens (from assembled.section_tokens()), and compression_api (per-issue input/output tokens). Write it with json.dumps(budget, indent=2) to run_dir / "budget.json".

#### Where things live

- Starter code: 03-compress-with-budget/starter/
- Provided helpers: complete_with_system in retail_context/client.py; Segment / Transcript in retail_context/transcript.py; Summary / Compressed and _load_prompt in retail_context/compressor.py
- Verify against: tests/test_tokens.py, tests/test_compressor.py, tests/test_antipatterns.py

#### Verify

Unit tests first (no API key needed):

```bash
pytest tests/test_tokens.py tests/test_compressor.py tests/test_case_facts.py tests/test_pruner.py tests/test_transcript.py tests/test_antipatterns.py -v
```

All 25 should pass. We leave out tests/test_assemble.py on purpose — assemble.py is the next exercise and is still a stub, so it would fail with NotImplementedError.

Live compression smoke-test (about $0.03 on Haiku 4.5):

```bash
ANTHROPIC_API_KEY=sk-ant-... python3 -c "
from retail_context import compressor, transcript, tokens
t = transcript.load('data/transcript_48turns.json')
c = compressor.compress(t)
for issue, s in c.summaries.items():
    print(f'== {issue} ({s.input_tokens} in, {s.output_tokens} out, {tokens.count(s.text)} t) ==')
    print(s.text[:400])
    print()
print(f'active segment: {tokens.count(c.active_text)} tokens, issue={c.active_issue_id}')
print(f'methodology: {tokens.methodology()}')
"
```

Each resolved summary should follow the 3-part structure and stay under 500 tokens. The active segment is the raw turn renderings joined byte-for-byte.

#### Troubleshooting

- **The "only tokens.py measures" test fails on compressor.py.** You called client.messages.count_tokens(...) directly in the compressor. Route all measurement through tokens.count instead.
- **The active-byte-exact test fails after a --build run.** The compressor changed the active text — usually a stray .strip() or .replace(). It must stay byte-identical to "\n\n".join(t.render() for t in seg.turns).
- **summarize_segment raises with "no active segment" on a resolved segment.** You copied the compress-level guard into summarize_segment. The per-segment guard is `if segment.status != "resolved"`; the no-active guard belongs in compress, after the loop.

#### Going further (optional)

Run the compression with Sonnet 4.6 (`python -m retail_context.run --build --model claude-sonnet-4-6`) and compare summary quality and cost. The structured prompt should narrow the gap more than you expect.

---

### Solution: Compress Resolved Segments with a Coherent Budget

#### Video Transcript

So far, we've built a pruner and a case-facts block. Now we deal with the rest of the transcript. We can safely shrink the parts of the conversation that are resolved, and the part that is still being worked on, we keep word for word. In this exercise, we add four pieces: a token counter, a compression prompt, a compressor, and a budget file that shows the savings due to this compression. And one rule ties these together: every token count in the whole project flows through one function. Let's build it now.

The first one is the token counter. It has two paths behind one simple function. With an API key, we ask the model itself how many tokens a string is. Otherwise, we fall back to a rough estimate — the total number of characters divided by 3.8. The exact method isn't graded. What matters is that everything counts tokens from here.

Let's fill in these functions. This methodology function just returns which path is active, as a line of text we save into the budget file, so a reviewer knows how the numbers were measured. And let's look at the count function. This follows the same branch. There's a floor of one, so a non-empty string never reports zero, and we have a small cache, so we never count the same string twice. That's everything with this token counter.

Let's switch to the compression prompt. Here we want to keep this prompt in its own file. A reviewer can check our intent, not just the output. A lazy prompt like "summarize this" gives thin summaries that slip under the limit but lose facts. We will spell out the shape.

Let me add it here. This prompt asks for three parts: an outcome sentence, three to six key-fact bullets, and the resolution. We then have the rules, and the key rule is to keep all the numbers and IDs exactly the same. The model can't turn 48.99 into "about $50" and drop a fact for a later question. The output is the block only, so no preamble or code fences. This is done.

Let's continue to our third task, in compressor.py. Here we have the summarize_segment function, which shrinks one resolved part of the conversation with a single call. But the first thing it does is refuse to run on wrong input. Let's add this. This guard here is the heart of this exercise. If a part isn't marked resolved, it raises. The active thread must never be summarized. A paraphrase might drop the line where the customer gave their new card's last four digits. After this guard, we load the prompt, we name the issue and the turn range, we make one call, and we return a small summary.

Let's look at the second function now, compress. This walks every part of the transcript and decides what to do with each. Let's add this. Here the resolved parts go through the summarizer. The active part we do not send to the model at all — we just join the raw turns as they are. That's the whole idea: shrink what's safe to shrink and keep what isn't, word for word. If there's no active part at all, then we raise. A broken transcript fails loudly.

The last piece is the budget file that we need to reference in run.py. Let me open it and scroll to the build function. The per-section counts and the total are already worked out here. We need to build the budget and write it as JSON. Two things to notice here: the reduction percentage is calculated from the numbers, never typed in by hand, so it can't go stale. And the per-section counts have to add up to the total. That's the visible proof that every number came from our one counter.

We have now completed all the tasks, and let's test this. I'm going to open the terminal and run the tests. We have 25 tests across all the files, and they have passed, with two of them skipped. The compressor tests check the two data shapes, and the one that matters the most: the summarizer refuses to summarize the active segment. We also have the token tests alongside here, checking the token counter against various inputs. The anti-pattern audit here makes sure nothing counts outside our token counter. This keeps that one-counter rule honest. The two skips over here — they only run once the real build exists on disk, and that is our next exercise. Otherwise, the pruner, case-facts, and transcript tests are all carried over, and it's still green.

Let's summarize what we have done so far. We built one token counter that every number flows through, a compression prompt, a compressor that shrinks what's resolved and protects what's active word for word, and a budget that tells the whole story in one file.

The next one is the capstone, where we wire this compressor and the case-facts block into one position-aware context.

#### Key Takeaways

- One canonical token counter. Every measurement in the project routes through it, and the methodology line records which path it took.
- The compression prompt is structured — outcome, three to six facts, resolution — with verbatim preservation of IDs, amounts, and status tokens. That structure is what separates a real summary from a thin paraphrase.
- Resolved segments get compressed; the active segment is preserved byte-for-byte. The summarizer refuses to touch the active segment.
- budget.json tells the whole story in one readable artifact, and the per-section counts sum to the assembled total — proof the counter was honored everywhere.

#### Step-by-Step Solution

**Step 1. The canonical counter.** Two paths, one interface. The Claude endpoint is used when available; a simple length-based estimate is the fallback. The methodology string names whichever path is active, so a reviewer reading budget.json knows how the numbers were measured.

```python
def methodology() -> str:
    if os.environ.get("ANTHROPIC_API_KEY"):
        return "Claude messages.count_tokens endpoint (model-authoritative)"
    return f"len(text) / {_CHARS_PER_TOKEN} heuristic (no API key available)"


@lru_cache(maxsize=4096)
def count(text: str) -> int:
    if not text:
        return 0
    if os.environ.get("ANTHROPIC_API_KEY"):
        resp = get_client().messages.count_tokens(
            model=get_model(),
            messages=[{"role": "user", "content": text}],
        )
        return int(resp.input_tokens)
    return max(1, int(len(text) / _CHARS_PER_TOKEN))
```

**Step 2. The structured prompt.** Three beats — outcome, three to six facts, resolution. The preservation rules name identifiers, amounts, and status tokens directly. The "no preamble, no code fences" line is verbatim so the prompt rejects output that would otherwise pass the cap just by reading well.

```markdown
You are condensing a resolved customer-support conversation segment into a tight
factual summary that will be placed in the *middle* of a longer context window. ...

# Required structure

Produce a Markdown block with exactly this format:

    **Outcome.** <one sentence stating what was resolved, in past tense>

    **Key facts.**
    - <bullet 1 — a specific, decision-relevant fact>
    - <bullet 2>
    - ...

    **Resolution.** <one sentence stating the final state at segment close>

Rules:
- "Outcome" sentence is past tense and concrete.
- "Key facts" list must be 3-6 bullets. Each bullet is a specific fact...
- Preserve every numeric value, ID, and status code verbatim from the source.
- Total length: ≤ 500 tokens. Aim for ~300 tokens.
- Output ONLY the Markdown block above. No preamble, no postscript, no code fences.
```

**Step 3. The per-segment summarizer.** The resolved-only guard is the first thing. The user message names the issue_id and turn range so the model knows where the segment sits in the transcript. One model call; return a Summary with token counts so the budget can audit the spend.

```python
def summarize_segment(segment: Segment, *, model: str | None = None) -> Summary:
    if segment.status != "resolved":
        raise ValueError(
            f"Refusing to summarize segment {segment.issue_id!r} with status {segment.status!r}."
            " Only resolved segments are compressed; the active segment is preserved verbatim."
        )
    system = _load_prompt()
    user = (
        f"Source segment — issue_id `{segment.issue_id}`, turns "
        f"{segment.turn_range[0]}-{segment.turn_range[1]}:\n\n{segment.text}"
    )
    text, in_tok, out_tok = complete_with_system(system, user, model=model, max_tokens=1024)
    return Summary(issue_id=segment.issue_id, text=text, input_tokens=in_tok, output_tokens=out_tok)
```

**Step 4. The orchestrator.** Dispatch per segment. Resolved goes through the model call; active is joined byte-for-byte from the raw rendered turns. The no-active guard at the bottom protects the assembler from a malformed transcript.

```python
def compress(transcript: Transcript, *, model: str | None = None) -> Compressed:
    summaries: dict[str, Summary] = {}
    active_text = ""
    active_id = ""
    for seg in transcript.segments:
        if seg.status == "resolved":
            summaries[seg.issue_id] = summarize_segment(seg, model=model)
        else:
            # Byte-exact preservation — exactly the raw rendered turns.
            active_text = "\n\n".join(t.render() for t in seg.turns)
            active_id = seg.issue_id
    if not active_id:
        raise RuntimeError("Transcript has no active segment.")
    return Compressed(summaries=summaries, active_text=active_text, active_issue_id=active_id)
```

**Step 5. The coherent budget.** Six keys, written as indented JSON so a reviewer can read it. The per_section_tokens values sum to assembled_tokens — the visible test that the canonical counter was honored across the whole pipeline.

```python
section_tokens = assembled.section_tokens()
total = assembled.total_tokens()
budget = {
    "token_counter_methodology": tokens.methodology(),
    "baseline_tokens": baseline,
    "assembled_tokens": total,
    "reduction_pct": round((1 - total / baseline) * 100, 2) if baseline else 0,
    "per_section_tokens": section_tokens,
    "compression_api": {
        issue_id: {"input_tokens": s.input_tokens, "output_tokens": s.output_tokens}
        for issue_id, s in compressed.summaries.items()
    },
}
(run_dir / "budget.json").write_text(json.dumps(budget, indent=2))
```

Compare your work to the full solution in 03-compress-with-budget/solution/retail_context/ in the project workspace — tokens.py, compressor.py, prompts/compression_prompt.md, and the budget block in run.py:_build.

#### Common Mistakes to Avoid (Optional)

- **Calling the token-count endpoint directly from compressor.py instead of routing through tokens.count.** It looks like a small optimization, but it breaks coherence the moment someone needs to change the method, and it produces per-section numbers in budget.json that no longer add up.
- **Summarizing the active segment "for consistency."** The byte-exact check catches it, and the symptom is real: questions about the live payment-update issue start failing because the model's exact wording for the AVS mismatch and the new card's last-four got paraphrased away.
- **A one-line compression prompt like "summarize this conversation."** It produces grammatical-but-thin summaries — "the customer had a refund issue and it was resolved" — that pass the 500-token cap and still fail the eval. The structured prompt is the defense.

---

### Lost in the Middle and the Five-Layer Anatomy

#### The five-layer context window

Every Claude request lives in a context window with five layers, top to bottom. This project lives entirely on Layer 2, the conversation history. That's the layer that grows every turn and needs a real strategy when a session runs long.

```
┌─────────────────────────────────────────────────────────┐
│ Layer 5  System prompt                                  │  set at session start
├─────────────────────────────────────────────────────────┤
│ Layer 4  Project boot file (CLAUDE.md)                  │  walked once at boot
├─────────────────────────────────────────────────────────┤
│ Layer 3  Memory / scratchpad files                      │  loaded on demand
├─────────────────────────────────────────────────────────┤
│ Layer 2  Conversation history   ← THIS PROJECT ──┐      │  appended each turn
│                                                  │      │  auto-compressed when full
├─────────────────────────────────────────────────────────┤
│ Layer 1  Current turn                                   │  the user's new message
└─────────────────────────────────────────────────────────┘
```

#### Where each section goes

Because attention is strongest at the start and end and weakest in the middle, we put the important things at the boundaries and the compressible summaries in between. Case facts sit at the top, the active issue sits at the bottom next to the new user turn, and the resolved summaries sit in the middle where a little fuzziness is fine.

```
┌─────────────────────────────────────────────────────────┐
│ # Case Facts                                            │  ← TOP BOUNDARY (high attention)
│   12 structured fields, ≤ 600 tokens                    │     The model's recall anchor
├─────────────────────────────────────────────────────────┤
│ # Resolved: Refund inquiry                              │
│   3-6 facts, ~300 tokens (compressed)                   │  ← MIDDLE (compressible zone)
│                                                         │
│ # Resolved: Subscription cancellation                   │
│   3-6 facts, ~300 tokens (compressed)                   │
├─────────────────────────────────────────────────────────┤
│ # Active issue: Payment-method update                   │  ← BOTTOM BOUNDARY (high attention)
│   raw turn-by-turn, byte-exact                          │     Adjacent to the new user turn
└─────────────────────────────────────────────────────────┘
       (above this, the next user turn arrives)
```

#### Key takeaways

- The context window has five layers. This project works entirely on Layer 2, the conversation history, and context.md is that layer made real.
- Long-context attention is strongest at the start and end and weakest in the middle. Use that: put compressible content in the middle and reserve the boundaries for content where every detail matters.
- Section headers are how the structure becomes readable to the model. Exact, top-level headers like `# Case Facts`, `# Resolved: …`, and `# Active issue: …` give the model signposts to navigate by.
- We summarize resolved threads but preserve the active thread verbatim, so coherence on the live issue stays intact and the case-facts block backstops anything compression might drop.

#### A small worked example

Here's the structure of the assembler. You'll write the real version in the next exercise. The order is the whole lesson in code form: case facts at the top, the resolved summaries in the middle, and the active issue, byte-exact, at the bottom.

```python
RESOLVED_TITLES: dict[str, str] = {
    "refund": "# Resolved: Refund inquiry",
    "subscription": "# Resolved: Subscription cancellation",
}
ACTIVE_TITLES: dict[str, str] = {
    "payment_update": "# Active issue: Payment-method update",
}


def build(case_facts, compressed) -> AssembledContext:
    # Top boundary
    case_block = case_facts.to_markdown().rstrip() + "\n"
    # Middle (refund, then subscription)
    refund_block = f"{RESOLVED_TITLES['refund']}\n\n{compressed.summaries['refund'].text.strip()}\n"
    sub_block = f"{RESOLVED_TITLES['subscription']}\n\n{compressed.summaries['subscription'].text.strip()}\n"
    # Bottom boundary (byte-exact active)
    active_title = ACTIVE_TITLES.get(compressed.active_issue_id, f"# Active issue: {compressed.active_issue_id}")
    active_block = f"{active_title}\n\n{compressed.active_text}\n"

    markdown = case_block + "\n" + refund_block + "\n" + sub_block + "\n" + active_block
    return AssembledContext(markdown=markdown, ...)
```

---

### Exercise: Assemble the Engineered Context and Locate It on the Anatomy

Picking up from the last exercise: your counter, your tiered compressor, and your budget.json are all in place. This is the capstone. You assemble the finished context with clear section headers, then write a few README sections that place this work on the context-window anatomy diagram and explain why the layout is shaped the way it is. When you finish, `python -m retail_context.run --all` runs end-to-end and the eval proves the layout does real work.

The big idea: models tend to lose track of material buried in the middle of a long context. So we park the compressible, lower-stakes parts in the middle and keep the boundaries — top and bottom — for the parts where exact wording matters. Clear level-1 headers (`# Case Facts`, `# Resolved: ...`, `# Active issue: ...`) give the model an obvious label for each region.

The part that trips people up is the active segment. Every Python instinct says "normalize the whitespace, strip the trailing newline, re-render the turns cleanly." Do not. The active body in compressed.active_text is the contract — the automated check compares against it exactly, and the eval depends on the model seeing the live turns precisely as they appeared. Pass it through unchanged.

#### What you'll build

- RESOLVED_TITLES and ACTIVE_TITLES in retail_context/assemble.py.
- The build(case_facts, compressed) -> AssembledContext body.
- Three README sections: the context-window anatomy diagram, a "Why this layout?" rationale, and a before/after token table sourced from budget.json.

#### Requirements

- RESOLVED_TITLES and ACTIVE_TITLES hold the exact header text: `# Case Facts`, `# Resolved: Refund inquiry`, `# Resolved: Subscription cancellation`, `# Active issue: Payment-method update`. Level-1 headings only — an automated check matches these exact strings.
- build(...) returns an AssembledContext whose markdown runs top -> middle -> bottom: case facts -> resolved refund -> resolved subscription -> active. Sections do not interleave, and the active body is byte-identical to compressed.active_text.
- The AssembledContext carries markdown, case_facts_block, resolved_blocks, active_block, and active_raw_text=compressed.active_text (the check uses active_raw_text to confirm the assembled active body equals the raw turns).
- The README "Context-window anatomy" section has a five-layer diagram (system prompt -> CLAUDE.md -> memory -> conversation history -> current turn) and a paragraph placing this project's work on Layer 2. ASCII or Mermaid is fine.
- The README "Why this layout?" section is 3-5 sentences covering: the lost-in-the-middle effect, the resolved-vs-active fidelity tradeoff, and how this deviates from simply passing the complete history (only for resolved threads). Mentioning the "scratchpad" nickname for the case-facts block is a nice touch.
- The README before/after table comes straight from runs/<id>/budget.json (not written from memory) — per-section counts, assembled total, baseline, reduction percentage, with the methodology line above it.

#### Where things live

- Starter code: 04-assemble-and-locate/starter/
- Provided helpers: AssembledContext.section_tokens() / total_tokens() (already implemented), case_facts.to_markdown() from earlier, the Compressed result from the last exercise
- Verify against: tests/test_assemble.py, tests/test_antipatterns.py, and `python -m retail_context.run --all`

#### Verify

```bash
pytest tests/ -v
ANTHROPIC_API_KEY=sk-ant-... python -m retail_context.run --all
```

All 30 tests must pass. The --all run writes five artifacts to runs/<id>/. Afterward, re-run pytest tests/ — two checks that were skipped now run against runs/<id>/ and should pass, confirming the active body in context.md is byte-identical to the raw turns and the per-section budget counts add up.

What you should see in runs/<id>/:

- **context.md** — case-facts block at the top, two resolved summaries in the middle, the active payment-update segment verbatim at the bottom.
- **budget.json** — per-section counts plus assembled total, baseline, reduction percentage, and the methodology line. Per-section values sum to the assembled total.
- **case_facts_call.json** — the extraction audit log.
- **eval.jsonl** — at least 5 of 6 questions PASS.
- **eval_control.jsonl** — Q6 FAIL (Q1 is also case-facts-only and expected to fail, though a capable model may still answer it from context). Q6 is the reliable signal: its in_progress status token is only recoverable from the case-facts block, so removing the block makes that question fail.

#### Troubleshooting

- **The "canonical order" test fails.** Your build() produced case-facts -> subscription -> refund -> active. The order is part of the contract — iterate ("refund", "subscription") explicitly instead of compressed.summaries.keys().
- **The active-byte-exact test fails after --all.** Your build() is stripping or normalizing compressed.active_text. The active block body must be that text unchanged — no .strip(), no .replace(), no re-rendering.
- **eval_control.jsonl shows Q6 PASS (it should fail).** The case-facts stripper did not actually remove the structured token, usually because your `# Case Facts` header is not exact. The stripper matches on that exact header.

#### Going further (optional)

Build a "lost in the middle" variant: a second assembler that puts the case-facts block in the middle instead of the top, then re-run the eval. If Q1 and Q6 degrade, you have shown the position effect on your own pipeline.

---

### Solution: Assemble the Engineered Context and Locate It on the Anatomy

#### Video Transcript

We've built the pruner, the case-facts block, and the compressor. This is the capstone. We take all three and assemble them into one context in the right order: case facts at the top, the resolved summaries in the middle, and the active issue word for word at the bottom. The order is the whole point, and we'll see why as we build it. It's all in assemble.py. Let's start.

First, the header contract. These are the exact titles that sit above each section. The model reads them as boundaries, and an audit checks them character for character. They are part of the contract. Let's add them. Here we have two resolved titles — refund and subscription — and one active title for the payment update. Notice the single hash, a level-1 heading. Two hashes would still render, but the model reads a weaker boundary, and the audit fails. Single hash, exact text.

The next task is the build function. It takes the case facts and the compressed parts and returns one assembled context. We fill it top to bottom, the same order the model reads.

First, the top: the case-facts block. Let's add it. Render the case facts and end with exactly one newline, so the spacing between sections stays clean. This is the structured anchor at the top, where attention is strongest.

Next, the middle: the resolved summaries. Let's add the loop. Here we go in a fixed order — the refund, and then subscription. The order isn't cosmetic; an audit checks it. The refund was opened first. Inside, we make sure each summary exists or raise a clear error, then wrap it with its title.

And then at the bottom, we want the active issue. Here we look up the active title with a fallback if there isn't one. Then the body is the active text, unchanged — no strip, no re-render. If you clean it up here, you are quietly breaking the contract.

Finally, we stitch all these parts together. Read the string from top to bottom, and you will see the layout: case facts, then refund, then subscription, and the active, with blank lines in between. The last field here, active_raw_text, is the handle the byte-exact test reads to confirm the active body matches the raw turns.

The code is now done. Before we write anything up, let's test this entire pipeline once. The build has now succeeded, and it has created a new run folder with context.md, budget.json, and the call log. Now we have real artifacts to check against.

Now let me run the tests. All 30 tests have passed, and nothing skipped. Two of these were skipped a moment ago because they need a real run on disk. Now that the run exists, they read the real files and pass. And the assembler tests are the new ones. They check the sections come in the right order, the active text is kept byte for byte, and the resolved and the active parts never mix.

One last part we have is a short write-up in the README file, so a reviewer can place this work on the context-window map. Let me open the README file.

Here we have to add the context-window anatomy: five layers, and one line pinning this project to Layer 2, the conversation history. That pointer lets a reviewer read a box and find the matching part of the context we built.

Next, we have to add "why this layout." Let me add it. This names the three reasons: lost in the middle, the resolved-versus-active trade-off, and the baseline we step away from, only for resolved threads.

Last, the budget table. This is one line on how we count. These numbers are measured, not typed in. Re-running the pipeline reproduces them.

If you ran the full pipeline with `--all`, you also got the evaluation files. If you open the control eval, it re-asks two questions against a context with the case-facts block stripped out, and you will notice that question 6 fails. That failure is the whole point. The structured status token lived only in the case-facts block. Strip the block and the model can't recover it. That's the proof the block is load-bearing.

Let's review what we have done so far. This one string is the lesson: structured facts at the top, compressible summaries in the middle, and the live issue byte for byte at the bottom. That's the layout, built against the lost-in-the-middle effect, and it maps straight onto Layer 2 of the context-window anatomy.

That's this module. You now hold a complete, auditable context strategy for a long support conversation. Nice work.

#### Key Takeaways

- The assembled context.md is the lesson in literal form: case facts at the top, resolved summaries in the middle, the live active issue at the bottom.
- Section headers are exact-text, level-1 (#) strings the model reads and an automated check verifies.
- The active block's body is compressed.active_text unchanged — no strip, no normalize — so the model sees the live turns exactly as they appeared.
- The README ties it together three ways: the anatomy diagram, a "why this layout" rationale, and a measured before/after token table. Running everything makes Q6 FAIL — and Q1, also case-facts-only, is expected to as well — which proves the case-facts block carries a fact nothing else does.

#### Step-by-Step Solution

**Step 1. The header contract.** Two dicts of exact-text, level-1 heading strings. These are part of what the model sees, and an automated check verifies them.

```python
RESOLVED_TITLES: dict[str, str] = {
    "refund": "# Resolved: Refund inquiry",
    "subscription": "# Resolved: Subscription cancellation",
}
ACTIVE_TITLES: dict[str, str] = {
    "payment_update": "# Active issue: Payment-method update",
}
```

**Step 2. The top boundary.** Render the case-facts block, then tidy the trailing newline so the assembled Markdown stays consistent.

```python
case_block = case_facts.to_markdown().rstrip() + "\n"
```

**Step 3. The middle, in declaration order.** Iterate ("refund", "subscription") — order matters because the section sequence is checked. Strip each summary's text so the spacing around blocks is consistent, then render as title, blank line, body.

```python
resolved_blocks: dict[str, str] = {}
for issue_id in ("refund", "subscription"):
    if issue_id not in compressed.summaries:
        raise KeyError(f"compressed summaries missing required issue {issue_id!r}")
    title = RESOLVED_TITLES[issue_id]
    body = compressed.summaries[issue_id].text.strip()
    resolved_blocks[issue_id] = f"{title}\n\n{body}\n"
```

**Step 4. The bottom boundary — byte-exact.** Look up the active title; if we don't have a canonical one for this issue, build a `# Active issue: …` on the fly. The body is compressed.active_text unchanged — no strip, no replace, no re-render. That's the whole point: the model sees the live turn-by-turn exactly as it appeared.

```python
active_title = ACTIVE_TITLES.get(
    compressed.active_issue_id,
    f"# Active issue: {compressed.active_issue_id}",
)
active_block = f"{active_title}\n\n{compressed.active_text}\n"
```

**Step 5. The final concatenation.** Sections joined with blank lines between them. AssembledContext carries active_raw_text=compressed.active_text — the field a test reads back to confirm the assembled active body still equals the raw turns.

```python
markdown = (
    case_block
    + "\n"
    + resolved_blocks["refund"]
    + "\n"
    + resolved_blocks["subscription"]
    + "\n"
    + active_block
)

return AssembledContext(
    markdown=markdown,
    case_facts_block=case_block,
    resolved_blocks=resolved_blocks,
    active_block=active_block,
    active_raw_text=compressed.active_text,
)
```

**Step 6. The README writeup.** Three sections turn the diagram into something measurable.

- **Context-window anatomy.** The five-layer diagram plus a sentence locating this project on Layer 2. The pointer line does the real work: it says the `# Case Facts` block at the top of runs/<id>/context.md is the structured anchor inside Layer 2 that survives compression.
- **Why this layout?** The three reasons from the demo — the lost-in-the-middle effect, the resolved-vs-active fidelity tradeoff, and the pass-the-whole-history baseline this project deliberately departs from. (The case-facts block is sometimes called a "scratchpad.")
- **Before / after token budget.** A methodology line on top and a Markdown table below, sourced from budget.json. The numbers are measured, not narrated — re-run the pipeline and you regenerate the same table, give or take a little drift depending on which counter path was used.

A reviewer reads the three sections, opens runs/<id>/context.md and runs/<id>/budget.json, and sees the same story told three ways. That's what "locate this work on the anatomy" means in practice.

Compare your work to the full solution in 04-assemble-and-locate/solution/retail_context/assemble.py and the matching README sections in 04-assemble-and-locate/solution/README.md. The artifacts produced by `python -m retail_context.run --all` land in runs/<id>/.

#### How the Solution Pays Off

You just produced an artifact, runs/<id>/context.md, whose top-to-bottom shape is the lesson in literal form. Case facts at the top sit at the high-attention boundary the model reads every turn. Resolved summaries in the middle occupy the compressible zone where the lost-in-the-middle effect makes condensing safe. The live payment-update segment at the bottom — byte-identical to the raw turns — sits at the second high-attention boundary, right next to where the next user turn arrives.

Run `python -m retail_context.run --all` and eval_control.jsonl shows Q6 FAIL (Q1 is expected to fail too, but a capable model may still recover it). That's the payoff, made empirical. The in_progress status token for the payment-update issue lives only in the case-facts block. Strip that block and the model has no way to recover the token — it was never in the resolved summaries, and the customer described the situation in prose, never using the snake_case word. The persistent block is doing real work, and your README writeup is what a reviewer reads to understand why: diagram, rationale, and measured numbers all pointing at the same context.md.

You finish holding a complete context-engineering harness for a long-conversation customer-support copilot, with auditable artifacts a design-review meeting or compliance reviewer would expect.

#### Common Mistakes to Avoid (Optional)

- **Re-rendering the active segment "to clean up whitespace."** It looks harmless, but it breaks the byte-exact contract and quietly degrades the live-issue answers, because the model sees slightly different text than the transcript held. The active body is compressed.active_text unchanged.
- **Using `## Section` headers instead of `# Section`.** The level-2 form still parses, but it gives the model a weaker anchor. The contract calls for level-1, and the automated check catches the mismatch.
- **Putting the case-facts block at the bottom "for relevance."** That confuses recency with boundary attention. Both are real, but this layout targets the boundary effect. The section-order check catches the swap, and the eval answers shift because the model is reading the anchor from a different region.

---

### Context Engineering Foundations Review

In this lesson, we learned how to:

- Trim a verbose tool response down to exactly the fields the decision needs, with a reason for each kept field and a trimmer that never calls the model
- Pull case facts into a persistent structured block that survives compression, with a strict schema that fails loudly instead of guessing
- Build an honest token counter and use it to compress resolved conversation segments under a budget, while keeping the active segment word for word
- Assemble the context with the important facts at the top and bottom edges, where the model pays the most attention, and explain why that layout works

You now have a pattern you can carry into any future project where the conversation gets too long to just send the whole history every time. The four pieces hold together: the trimmer keeps noise out of the context, the case-facts block is the durable scratchpad, the compressor knows what to summarize and what to preserve exactly, and the assembler puts each piece where the model can use it.

---

## LESSON 10: Introduction to Claude Code

Welcome to Introduction to Claude Code. You're about to move beyond simple code completion and start collaborating with an AI that understands your entire project.

### An Introduction to Claude Code

What if your coding assistant could do more than just suggest the next line of code? Imagine an assistant that understands your project's unique architecture, follows your team's specific coding conventions, and can even run tests for you. This is the difference between a simple tool and a true coding agent.

This module introduces you to an AI assistant designed to act as a partner in your development workflow. You are not just learning about a chatbot that answers questions; you are learning to work with an agent that can take direct action in your coding environment.

### What you will learn

You will discover how to use this powerful assistant to read your project files, write and modify code, and even execute commands in your terminal. This capability allows you to automate tasks and solve problems in a completely new way.

Think bigger than just generating a single function. You can ask this assistant to:

- Refactor an entire module to improve its performance.
- Write a complete set of tests for a feature you just built.
- Analyze a complex codebase and explain its architecture.

To do this, you will learn how to give the AI deep, specific knowledge about your projects. You will also see how it can tackle large requests by breaking them down into smaller, manageable tasks, much like a senior developer would delegate work to a team.

By the end of this module, you will be ready to integrate an agentic AI into your development process, making you a more efficient and powerful programmer.

### Key Terms

- Agentic assistant
- CLAUDE.md
- Skill
- Subagent

---

### Claude Code Platform Overview

#### Video Transcript

In this video, we will explore the Claude Code platform. This is your high-level tour of the different ways you can interact with your new AI pair programmer. You may have learned about Claude models and agentic architecture. Now, let's meet the tool that brings it all together: Claude Code. It runs on your terminal, your IDE, and on the web.

Here's the key idea you need to grasp. This is not just another chatbot. It's an agent. What's the difference? A chatbot talks, but an agent takes action in your environment.

What actions are we talking about? First, it can read your existing files. This is how it builds context and understands the bigger picture of what you're trying to accomplish in your project. Of course, it can also write code. You can ask it to generate new functions, modify existing logic, or refactor complex sections, and it will apply those changes directly to your files for you. This is a real game changer. It can execute commands. It can run tests, start your application, or use command-line tools to analyze your code, just like you would in your own terminal.

You can harness all this power in three distinct environments, each designed for different workflows. You have the command line, your favorite IDE, and a powerful web interface. Let's look at each one.

First stop is the command line interface, or CLI. Think of it as the core engine of Claude Code. Everything else you'll see is built right on top of this powerful foundation. You can start by simply running the `claude` command from any interface. Why would you use the CLI directly? It's all about power, speed, and automation. This is your interface for scripting tasks, integrating with CI/CD pipelines, and having maximum control over the agent. For example, you could write a script that uses Claude to run a complex fraud analysis on new data. This allows you to build automated systems that use Claude's reasoning without any manual steps.

Next is the IDE extension, which brings Claude Code right into your daily coding flow in editors like VS Code. This is where you'll likely spend most of your time as a developer. The IDE is fantastic because it's context aware. It sees the files you have opened and understands your project structure. It's designed for your active day-to-day development and refactoring work. This is perfect when you are deep in your code. Consider you're building a support system — you can ask Claude to classify a ticket and it generates the logic right inside your editor for you. But here's the best part: you don't have to choose. Your IDE extension includes the full power of the CLI, right in the integrated terminal. You get the visuals and the command line together.

Finally, there's the web platform. This gives you a powerful, insulated coding environment right in your browser. You get all the capabilities without needing to install anything on your own machine. The web interface is perfect for jumping into a task quickly. Because it requires no local setup, you can work on repositories that you don't even have pulled down on your computer. This is ideal for architecture questions or bug investigations. You can ask it to find the root cause of an issue in a remote repository, and it will perform the deep analysis for you.

Which one is for you? If you're starting out, your IDE is the friendliest path. For automation, the CLI is your foundation. For remote work, the web Claude environments are perfect.

#### Claude code as an agent

Claude Code functions as an agent, capable of taking direct action within a development environment.

Primary actions this agent can perform include:

- Reading project files to understand context.
- Writing and modifying code directly in files.
- Executing terminal commands, such as running tests or applications.

#### Three environments for development

Claude Code is accessible across three distinct environments, each designed for different developer workflows.

##### Command line interface (CLI)

The CLI is the platform's core engine, used for power and automation. It is the best choice for scripting complex tasks and integrating with CI/CD pipelines.

##### IDE extension

The IDE extension brings Claude Code directly into a code editor, like VS Code. It is context-aware and understands the active project, which makes it effective for daily development and refactoring work.

##### Web platform

The web platform provides a complete, isolated coding environment in a browser. Since it requires no local installation, it is useful for analyzing remote repositories, investigating bugs, or exploring high-level architectural questions without affecting a local setup.

---

### Claude Code - Subagents and Skills

A core strength of Claude Code is its ability to understand the context of an entire project, not just a single file. This deep project awareness is what empowers Claude Code as an agentic assistant, allowing it to reason, plan, and take action toward larger objectives.

This is achieved by teaching the AI about a project using a CLAUDE.md file placed in the project's root directory. This file serves as a guide, containing details about the project's architecture, conventions, and other essential information.

#### Video Transcript

Now, let's look at the features in Claude Code that unlock its real power: giving it relevant knowledge about the project, enabling skilled execution, and adding specialization. The features we're talking about are the CLAUDE.md file, sub-agents, and skills.

The true power of Claude Code isn't the interface. It's the context. It doesn't just see one file — it understands your entire project. How does it get this context? You teach it. You can give your AI assistant project-specific instructions using a CLAUDE.md file. You tell it about your architecture and your coding standards. This project awareness is what moves Claude Code from a simple generative tool to a true agentic assistant. It can reason and act effectively because it understands your project's unique goals. What does this all mean for you? It means you have more than just a code generator. You have a partner that understands the *why* behind your project, helping you build better systems.

Claude Code can also spawn sub-agents — separate Claude instances that work on isolated tasks. Think of it like delegating to a junior developer. You might have the main agent architect a feature while a sub-agent handles the boilerplate, writes tests, or researches documentation. They work in parallel, each with their own context, then report back. This is how you scale complex work without overwhelming a single context window.

Skills extend what Claude Code can do. They are Markdown files that teach Claude specialized knowledge — your deployment process, your API patterns, your team's conventions. Unlike tools that perform actions, skills provide expertise. Claude reads the skill, then applies that knowledge to its work. You can use Anthropic's pre-built skills for things like creating PowerPoints or PDFs, or write your own — drop them in your `.claude/skills` folder, and Claude loads them when relevant.

The features we have discussed here are what make Claude Code an effective AI partner. It knows your project, breaks it into smaller tasks, delegates those tasks, and has expertise.

#### Subagents for Scaled Work

For complex tasks, Claude Code can create and manage subagents. These are separate, independent instances of Claude that work on specific, isolated tasks in parallel.

Think of this process as delegating work to a team. The main AI agent might focus on architecting a new feature, while it assigns subagents to handle smaller, related tasks, such as:

- Writing boilerplate code
- Generating unit tests
- Researching documentation for a specific library

Each subagent works within its own context, preventing confusion and allowing for focused, parallel processing. Once their tasks are complete, they report their results back to the main agent. This approach allows for scaling complex work without overwhelming a single context window.

#### Skills for Specialized Knowledge

Skills are another way to extend Claude Code's capabilities. A skill is a markdown file that teaches the AI specialized knowledge or processes specific to a project or team.

Unlike tools, which perform concrete actions, skills provide expertise. The AI reads the information in the skill file and applies that knowledge to its reasoning and code generation. Examples of skills include:

- Documenting the team's API design patterns.
- Outlining the specific steps for project deployment.
- Explaining internal coding conventions.

To use a skill, place the markdown file in the .claude/skills/ directory within a project. Claude will automatically discover and load these skills when it determines they are relevant to the task at hand. Anthropic provides pre-built skills for common tasks, and custom skills can be written to capture any unique project or team knowledge.

#### Key Terms

- **CLAUDE.md**: A markdown file in the root of a project that provides Claude with project-specific instructions, such as architecture details and coding standards.
- **Agentic assistant**: An AI that uses deep contextual understanding to reason, plan, and act to achieve a project's goals, moving beyond simple prompt-and-response interactions.
- **Subagent**: A separate, temporary Claude instance created to handle a specific, isolated task in parallel with the main agent.
- **Skill**: A markdown file containing specialized knowledge, patterns, or processes that Claude can read and apply to its work.

---

### Module Summary

In this module, you learned how to use Claude Code as an agentic assistant—an AI capable of understanding context, planning, and taking direct action within your development environment. This moves beyond simple code generation to create a more effective, collaborative partner.

#### Understanding claude as an agent

An agent is a system that can perform actions, distinguishing it from a generative tool that only provides conversational responses. Claude Code can:

- Read your project files to understand context.
- Write and modify code directly.
- Execute terminal commands to run tests or applications.

You can interact with Claude Code in three environments designed for different workflows: the command line interface (CLI), the IDE extension, and the web platform.

#### Providing project-specific context

To function as an agentic assistant, Claude needs deep, project-specific context. You can provide this information using two primary methods:

- A **CLAUDE.md** file in the project's root directory serves as a central guide. It contains details about the project's architecture, conventions, and overall goals, allowing the AI to reason and act in alignment with your standards.
- **Skills** are markdown files that teach the AI specialized knowledge or processes. Placed in the .claude/skills/ directory, these files can document anything from API design patterns to unique deployment steps.

#### Scaling work with subagents

For complex tasks, Claude Code creates and manages subagents. These are separate, independent AI instances that work on isolated tasks in parallel. This approach allows the main agent to delegate work, such as writing unit tests or researching documentation, enabling it to handle larger objectives more efficiently.

A practical way to reinforce these concepts is to create a CLAUDE.md file in one of your personal projects. Outlining the project's purpose and a few key conventions is a great first step in teaching Claude how to be a more effective assistant for your work.

#### Key Terms

- **Agentic assistant**: An AI that uses deep contextual understanding to reason, plan, and act to achieve a project's goals, moving beyond simple prompt-and-response interactions.
- **CLAUDE.md**: A markdown file in the root of a project that provides Claude with project-specific instructions, such as architecture details and coding standards.
- **Skill**: A markdown file containing specialized knowledge, patterns, or processes that teaches the AI how to perform tasks specific to a project or team.
- **Subagent**: A separate, temporary Claude instance created to handle a specific, isolated task in parallel with the main agent.

---

## LESSON 11: Configure Claude Code

Welcome to an introduction to configuring Claude Code. In this module, you will move from simply talking to an AI to building and directing a team of intelligent agents.

### Go beyond the prompt

You have likely become skilled at writing prompts to get an AI to perform a task. But what happens when the task becomes complex, with many steps and different kinds of expertise required? A single, massive prompt can become fragile and unpredictable.

This is where configuration comes in. Instead of giving one AI a giant list of instructions, you will learn to build a system of specialized assistants that work together. Think of yourself as the director of an AI team. Your job is to define the project, assign roles, and teach your team the specific knowledge they need to succeed.

### From design to a working system

Imagine building an automated system for researching companies. You could create:

- An AI assistant that is an expert at searching the web for news and product information.
- Another assistant that specializes in finding information about a company's leadership team.
- A "playbook" that teaches the main AI a step-by-step process for combining that research into a final, structured report.

This modular approach is powerful. It allows you to build complex, reliable, and efficient AI applications that can tackle real-world challenges, from routing thousands of customer support tickets to analyzing complex financial data.

### What you will learn

In this module, you will discover how to bring these multi-agent systems to life. You will learn how to:

- Provide Claude with high-level instructions for an entire project.
- Define specialized AI agents, each with a focused mission and a limited set of tools.
- Teach Claude reusable skills and domain-specific knowledge.

By the end, you will be able to configure a complete, working AI system from a set of simple text files, turning your architectural designs into reality.

### Key Terms

- Configuration
- Specialized AI agents
- Reusable skills

---

### Demo: Configuring Claude Code for Multi-Agent Systems

This demonstration translates the multi-agent architecture for a company research system into a working Claude Code configuration. It covers the practical implementation of agentic design patterns using configuration files.

The goal is to implement the company research system by:

- Setting up a project-level configuration.
- Creating specialized subagents with focused responsibilities.
- Defining skills to teach domain-specific knowledge.
- Configuring tool access and permissions for security.

#### Video Transcript

In this lesson, we will focus on configuring Claude Code. I have a demo to show you how to translate the multi-agent architecture that we saw in Lesson 3 — the company research system — into a working Claude Code configuration. You'll learn the practical implementation of agentic design patterns using Claude Code. We will also learn a lot more about Claude Code: how it works, the different aspects of it, and the different tools it provides for you.

In this lesson, we will spend most of our time in the terminal. As you can see, I navigated to Lesson 4, and I will navigate to the demo. Now, the first step to run Claude Code on your machine after installing it is to type in `claude` wherever you want to run it.

Now this is the welcome screen. It says "welcome back," some information about what model you're using, what subscription type, if any — or if you're using API usage, it tells you that you're using API usage. Then it tells you some tips and tricks here to get started. If you had any recent activity, it shows up here.

Now, the first thing I want to tell you about is how to choose the right model. We've seen how to select the appropriate model from Haiku, Sonnet, and Opus based on the task. It's no different when working with Claude Code. In order to change the model, you do `/model`. Slash model would set the AI model for Claude Code. If I hit Enter, I can see that the default and the recommended one is Sonnet 4.5. It tells you about the price — that's $3 per million tokens in, and $15 per million tokens out. We have Opus and then we have Haiku. I'll keep it the default as Sonnet 4.5.

Now we can ask Claude anything we want, ideally about this code base: "explain this repository." Then you can Control-C to interrupt, or you can Control-O to get into the thinking process of Claude, and this is a toggle. Now here, it asks you if it wants to read a certain file, tells you what file it wants to read, invoking the Read tool. Do you want to proceed? You can allow this, or allow it for all read operations during the session, or not allow it. I'll go ahead and allow it now. Then it would read what this repository is about. It would read CLAUDE.md, which I will tell you about later. Then it will come up with an answer to my question. I can always allow just to speed up the process. It'll read all the files it needs.

This is the power of Claude Code: being an agentic development environment, or being an agentic coding assistant, it can use tools however it pleases. Here you can see it's using the Bash tool, it's using the Read tool, and if it needs to make a web search or web fetch, it can use those tools — so it can use tools intelligently and autonomously. Here it came up with a description of what this repo is.

To close Claude Code, you do `/quit`. To rename the session to get back to it later, you just do `/rename`, and then you give it a name. I won't rename this for now. I'll just quit. Now, I'll clear this so we can start from scratch. Let me do `claude` again.

Now let's get into some more powerful features. We can create sub-agents for Claude. Right now, we have a single agent, our main agent, that we talk to. It uses the tools, and then it comes back with a response. But what if we want specialized sub-agents, like, for example, the ones we saw in Lesson 3? We can do `/agents`.

Here you can see all the agents that come pre-configured with Claude. There are some built-in agents here. There's a general-purpose, the statusline help, an Explore agent, a Plan agent, a Claude Code guide agent — so it is aware of its own documentation. That's one of the powerful things about it. Here it tells you which model each of these sub-agents uses.

There are also some sub-agents that are defined in this project. To define sub-agents within this project, they should be configured inside a `.claude` folder slash `agents`. In `.claude`, in the current working directory, there is an `agents` subfolder. That's where your custom agents live.

Let's create a new agent. At the top here, you can select "Create new agent," and it tells you whether you want to create this sub-agent for this project only — something that's specific to what you're doing here — or if you want to create it for your user directory. I'll choose for this project. Then you have two options here. You can generate it with Claude — you can just prompt your way through generating an agent — or you can configure it manually. I'll choose generating with Claude.

Here, I can give a description. Think of it like vibe-coding sub-agents. I can give it a description of what I want. Just to show you, I want to do a weather-checker sub-agent. We generate the agent just from the description I just gave it. This is just for the sake of example; I have some agents to show you that are more focused.

Now, while that is working, if I expand the `.claude` folder here, I can see a few things. One of them is the agents folder. Now that agents folder has two sub-agents that are already defined. Now, I'm adding my weather-checker. Here, it tells you whether you want to give it access to all the tools, or you just want read-only tools, or you want to add edit tools, or you can give it some MCP tools, and so on and so forth, and you can show some advanced options or you can hide those.

Once you choose the tools you want to give it, you can hit Continue. Then you can choose the model — that's Sonnet, Opus, Haiku, or inherit from parent. This is a simple weather agent, so I'll go with Haiku. Then you can choose a color so that when that agent or that sub-agent is used in the terminal, you know exactly what it is. I'll go for orange.

Here, you can see what Claude is trying to generate: give it a name, the location is just for this project, all the tools, the model, a description — "use this agent when the user requests current weather conditions." There is an example here for few-shot learning. This is the system prompt, and that agent has access to all tools, so Claude warned me. Press S or Enter to save, E to save and edit. I'll click Enter to save.

Now, as you can see, I have my weather-checker agent showing up here. Then let's go back to our folder here. Here we can see that we have our weather-checker that's just been added, with a description, the sub-examples, the model, the color, and what this sub-agent specializes in. Now, those are sub-agents. You can define them as Markdown files inside the `agents` subfolder of your `.claude` folder.

There are a few other things we see here. One of the most notable ones is CLAUDE.md. Now, this is your project memory. This is where all the things — or all the instructions — you want Claude to keep in mind while working in this directory. Now here, this is scoped to the project, which means this is scoped to my Lesson 4 demo, and you can also have one that's scoped to your actual user folder. Here, you can start a CLAUDE.md file by typing `/init`, which initializes a new CLAUDE.md file with code-base documentation.

#### Access the workspace

Access the workspace from the Cloud Resources tab and navigate to the lesson-04-claude-code-config/demo folder to find the demo code. If you want to run the code locally, you can also find it on GitHub.

#### Mapping Design to Implementation

| Design Element | Implementation File |
|----------------|---------------------|
| System architecture | .claude/CLAUDE.md |
| Web researcher agent | .claude/agents/web-researcher.md |
| People finder agent | .claude/agents/people-finder.md |
| Analysis methodology | .claude/skills/company-analysis/SKILL.md |

#### Project Structure

All configuration for Claude Code lives within a hidden directory named .claude at the root of your project.

The directory is organized as follows:

```
demo/
├── .claude/
│   ├── CLAUDE.md
│   ├── agents/
│   │   ├── web-researcher.md
│   │   └── people-finder.md
│   └── skills/
│       └── company-analysis/
│           └── SKILL.md
└── README.md
```

#### Configuration File Breakdown

Examine the role of each file in the .claude directory. These files work together to define the behavior of your multi-agent system.

##### The main configuration file: CLAUDE.md

The CLAUDE.md file is the main entry point for configuring Claude Code at the project level. It provides the initial context Claude needs to understand your project.

- **Purpose**: Defines the project's description, available tools, system architecture, and usage examples.
- **YAML Frontmatter**: The top of the file uses YAML frontmatter to set metadata. The description tells Claude what the project is about, and tools lists the tools available to the main agent.
- **Markdown Body**: The rest of the file uses markdown to provide high-level instructions, outline the system's architecture (including the subagents and skills), and give examples of how to interact with the system.

The example below shows the YAML frontmatter and the beginning of the markdown body.

```markdown
---
description: "Company research system using multi-agent architecture"
tools:
    - bash
    - read
    - grep
    - glob
---

# Company Research Assistant

This file configures Claude Code for an AI-powered company research system...
```

##### Specialized subagents

Subagents are specialized AI assistants designed to perform specific, focused tasks. They operate with their own context and a restricted set of tools. You define them in the .claude/agents/ directory.

**The web-researcher.md subagent**

- **Purpose**: A specialist agent for web research tasks, such as gathering company information, product details, and technology stacks.
- **Configuration**: The YAML frontmatter defines its name, a description that tells Claude when to delegate to it, a limited set of tools (WebFetch, WebSearch, Read, Grep, Glob), and a cost-effective model (Haiku).
- **Instructions**: The body of the file provides a detailed mission, a step-by-step research process, a required output format, and clear guidelines.

**The people-finder.md subagent**

- **Purpose**: A specialist for finding information about a company's leadership team, founders, and organizational structure.
- **Configuration**: Like the web researcher, it has a specific name, description, a restricted set of tools, and uses the haiku model for speed and efficiency.
- **Instructions**: The markdown body outlines its specific research process for finding people, the format for its output, and guidelines on what to include and what to avoid.

##### Domain knowledge with skills

Skills teach Claude a reusable methodology or domain-specific knowledge. Claude automatically applies a skill when a user's request matches the skill's description. You define skills in the .claude/skills/ directory.

**The company-analysis/SKILL.md skill**

- **Purpose**: Teaches Claude a standardized, multi-phase process for conducting company research and generating a comprehensive report.
- **Activation**: The description in the YAML frontmatter ("Analyze companies and generate comprehensive research reports...") acts as a trigger.
- **Methodology**: The file details a three-phase research process, provides a standard report template, suggests effective search patterns, and includes a quality checklist.
- **Delegation**: Importantly, the skill instructs Claude when and how to delegate tasks to the web-researcher and people-finder subagents.

#### The Execution Flow

When you ask Claude to perform a task in this configured project, a specific sequence of events occurs.

1. **Skill activation**: Your request to "Research Anthropic" matches the description in the company-analysis skill, so Claude loads and follows its instructions.
2. **Planning**: Claude uses the methodology outlined in the skill to create a plan. It sees that it needs to gather company data and leadership information.
3. **Delegation**: Following the skill's instructions, Claude delegates work to the specialized subagents.
   - It invokes the web-researcher subagent to gather general company information, product details, and the tech stack.
   - It invokes the people-finder subagent to find the founders and executive team.
4. **Synthesis**: Once the subagents return their structured findings, the main Claude agent synthesizes the information. It uses the standard report format provided by the company-analysis skill.
5. **Delivery**: Claude delivers the final, comprehensive report to you, combining the work of both subagents into a single, structured document.

#### Summary

This demonstration shows how to structure a multi-agent system using Claude Code's declarative configuration files. The .claude directory acts as the control center, defining the overall system behavior, specialized subagents, and reusable skills. This approach allows you to translate a high-level architectural design into an executable agentic workflow.

#### Takeaways

- The CLAUDE.md file is the central configuration for your AI-assisted project.
- Subagents are suited for handling specialized, repeatable tasks, improving efficiency and focus.
- Skills provide Claude with domain-specific methodologies and procedural knowledge.
- A clear separation of concerns between the main agent, subagents, and skills creates a powerful and maintainable multi-agent system.
- Architectural designs directly translate into configuration files, bridging the gap between planning and implementation.

---

### Exercise: Claude Code Configuration for Support Ticket System

This exercise challenges you to apply your knowledge of Claude Code configuration to a practical scenario. You will build an intelligent assistant capable of analyzing, classifying, and routing support tickets.

#### Exercise Overview

Your task is to configure Claude Code for the support ticket routing system introduced in a previous lesson. You will start with a set of template files and fill them in to create a complete configuration. This involves defining the main project instructions, creating a specialized subagent for analysis, and building a skill to teach Claude about ticket classification.

#### Your Goal

By the end of this exercise, you will have a working Claude Code configuration that can analyze sample support tickets. When given a ticket, Claude will correctly identify its urgency and category, and recommend which team should handle it.

#### Requirements

To complete this exercise, you will need:

- Node.js and npm installed.
- An Anthropic API key configured as an environment variable.
- The starter files provided for this exercise.

#### Project Files

Access the workspace from the Cloud Resources tab and navigate to the lesson-04-claude-code-config/exercise/starter folder to find your starter code. If you want to run the code locally, you can also find it on GitHub.

Navigate to the exercise/starter/ directory. Inside, you will find the following structure:

- **.claude/**: The directory where you will create your configuration.
- **CLAUDE.md**: The main configuration file for the project. You will complete this file.
- **agents/**: A folder for subagents.
  - **ticket-analyzer.md**: The configuration for a specialized agent that analyzes tickets. You will complete this file.
- **skills/**: A folder for skills.
  - **ticket-classification/**: A directory for a specific skill.
    - **SKILL.md**: A file that teaches Claude how to classify tickets. You will complete this file.
- **sample-tickets/**: Contains .txt files with example support tickets for testing.
- **README.md**: Contains detailed instructions and reference material for the exercise.

#### Instructions

Follow the steps below to build and test your support ticket system configuration. Open the TODO files in the .claude/ directory and complete them according to the instructions.

##### Step 1: configure the main CLAUDE.md file

The CLAUDE.md file is the central hub for your project. It defines the project's purpose, available tools, and overall architecture.

- Open .claude/CLAUDE.md.
- Complete the YAML frontmatter to describe the project and list the allowed tools (bash, read, grep, glob).
- Write a project overview, document the architecture (subagents and skills), and provide example commands for users.
- Define the Service Level Agreement (SLA) requirements for different customer tiers.

##### Step 2: create the ticket analyzer subagent

A subagent is a specialist AI that performs a specific task. Your ticket-analyzer subagent will be responsible for the detailed analysis of individual tickets.

- Open .claude/agents/ticket-analyzer.md.
- Complete the YAML frontmatter, giving the agent a name, a clear description of when to use it, a restricted set of tools, and a recommended model (claude-3-haiku-20240307 is good for speed).
- Define the step-by-step process the agent should follow to analyze a ticket.
- Specify the desired output format, which should be structured JSON.

##### Step 3: define the ticket classification skill

A skill teaches Claude specific domain knowledge. This skill will teach Claude the rules for classifying support tickets based on their content.

- Open .claude/skills/ticket-classification/SKILL.md.
- Complete the YAML frontmatter with a name and a description that helps Claude know when to use this skill.
- Create a classification matrix in a table to define urgency levels and their criteria.
- List keywords that indicate different levels of urgency.
- Provide at least three distinct examples of tickets and their correct classification to give Claude a clear model to follow.

##### Step 4: test your configuration

After completing the configuration files, test your system using the provided sample tickets. Run the following commands from the exercise/starter/ directory:

```bash
# Analyze a high-urgency technical ticket
claude "Analyze the ticket in sample-tickets/technical.txt"

# Analyze a medium-urgency billing ticket
claude "Analyze the ticket in sample-tickets/billing.txt"

# Analyze a low-urgency general ticket
claude "Analyze the ticket in sample-tickets/general.txt"
```

When you run these commands, Claude should use your subagent and skill to produce a JSON output that correctly classifies each ticket's urgency, category, and recommended routing destination.

#### Success Criteria

Your configuration is successful if it meets the following criteria:

- **CLAUDE.md is complete**: It has valid YAML, a project overview, architecture notes, usage examples, and SLA requirements.
- **Subagent is functional**: The ticket-analyzer.md file has complete YAML, a clear purpose, appropriate tools, a specified model, and defines a structured JSON output.
- **Skill is well-defined**: The SKILL.md file includes a classification matrix, keywords for urgency, category rules, and at least three examples.
- **Testing is successful**:
  - technical.txt is classified as HIGH urgency.
  - billing.txt is classified as MEDIUM urgency.
  - general.txt is classified as LOW urgency.
  - All tickets receive the correct category and an appropriate routing recommendation.

---

### Exercise Solution: Claude Code Configuration for Support Ticket System

This exercise solution provides a complete Claude Code configuration for an intelligent support ticket system. This solution demonstrates how to translate an architectural design into a functional set of configuration files, including agents, skills, and security settings.

#### Solution Overview

This solution implements the support ticket system using a clear, modular file structure. It is designed to be efficient, secure, and easily extendable.

##### Configuration structure

The solution is organized into distinct directories for agents and skills, promoting separation of concerns.

```
.claude/
├── CLAUDE.md               # Main project configuration
├── settings.json           # Security and permission settings
├── agents/
│   ├── ticket-analyzer.md  # Subagent for fast ticket triage
│   └── kb-searcher.md      # (Bonus) Subagent for knowledge base search
└── skills/
    ├── ticket-classification/
    │   └── SKILL.md        # Skill for classifying tickets
    └── sla-calculation/
        ├── SKILL.md        # (Bonus) Skill for calculating SLA
        └── examples.md     # (Bonus) Examples for the SLA skill
```

#### Video Transcript

In the exercise for this lesson, you were asked to configure Claude Code for the intelligent support ticket routing system from Lesson 3. We wanted to create a couple of agents, some skills, and a comprehensive project memory so that Claude can easily classify and analyze our tickets that you are given in the sample-tickets folder. Let's walk through the solution for this exercise.

Now, here, if I expand my solution folder, I have my sample tickets. The first one is a billing ticket, the second one is a general ticket, then there is a technical ticket. What you were asked to do is to complete the `.claude` folder.

Let's see what we have. We have two sub-agents. The first one is a knowledge-base searcher: "searches the knowledge base for existing solutions to customer issues. Use when analyzing tickets that may have existing solutions, or when the user asks to check the KB for similar issues."

Let's test this agent. Now, I am in my Lesson 4, exercise solution folder. I'm going to run `claude`. Just to check what sub-agents I have, I do `/agents`, and here you can see, I have my ticket-analyzer and I have my knowledge-base searcher. If I go back from that, let me do `/skills` to check what skills I have. I have my SLA calculation and my ticket classification skill.

If I go back from that as well, let me try to analyze one of the tickets in the sample-tickets folder: "analyze the billing ticket." Now here, the expectation is that it should invoke the appropriate sub-agent and the appropriate skill in order to analyze the ticket.

Now, here it's reading the ticket, the billing ticket. Then it's asking me to invoke the skill ticket-classification, which is one of the skills we have in the skills folder. That is it right there. I will allow that for now. Now it's loaded the skill. Based on the ticket methodology, let me analyze the billing ticket — and now it's calling the ticket-analyzer sub-agent to analyze the billing ticket structure. My sub-agent that's being called is the ticket-analyzer here.

Now it's checking the knowledge base, so I expect it to invoke my knowledge base. This is it here — searching for billing solutions. The idea here is that by giving Claude specialized sub-agents and specialized skills on how to perform certain tasks, it becomes so much more efficient at performing those tasks. Instead of it relying on either its training data or some generic web search, you can embed your actual company knowledge inside skills and execution inside sub-agents, and it would perform so much better than just relying on generic tools.

Here, it's using my SLA calculation. I'm going to allow that. As we can see, it also doesn't stop until it's finished. It determined that it needed to analyze the ticket — it did — then to search the knowledge base, then now to calculate the SLA. It will keep loading the skills, the sub-agents, and the tools that it needs until it's done.

Claude Code is done. Here we can see the risk assessment, we can see the actions required, we can see the classification reasoning, the SLA status. All of this is done for my billing ticket from a single prompt, simply because I have all of these specialized agents and these specialized skills and comprehensive project instructions in CLAUDE.md that allowed Claude Code to be super efficient in analyzing this in line with my company practices.

A pro tip: instead of typing `claude` to go inside Claude, we can also do just `claude` and then we give it what we want — "analyze the technical ticket in the sample folder." You don't have to go inside the actual Claude terminal; you just type in `claude` and give it a prompt. Here we'll do a similar thing: we just open Claude by itself, and then perform all of what we just saw without you entering Claude first.

#### Access the workspace

Access the workspace from the Cloud Resources tab and navigate to the lesson-04-claude-code-config/exercise/solution folder to find the solution code. If you want to run the code locally, you can also find it on GitHub.

#### Step-by-Step Configuration Walkthrough

This section explains the purpose and key content of each file in the solution.

##### Main configuration: CLAUDE.md

This file acts as the central entry point for the system. It defines the project's overall purpose, architecture, and provides high-level instructions for Claude.

**YAML frontmatter**: The frontmatter block at the top of a markdown file defines the system's description and grants access to necessary tools like bash, read, and grep.

```markdown
---
description: "Intelligent support ticket routing and analysis system for 5,000+ daily tickets"
tools:
  - bash
  - read
  - grep
  - glob
---
```

**System instructions**: This section tells Claude how to orchestrate the different components, instructing it to use specific skills and delegate tasks to subagents.

**Classification guide**: It includes a simple urgency classification table to give Claude context directly within the main file.

##### Subagent for triage: ticket-analyzer.md

This subagent is designed for one specific task: rapidly analyzing a ticket to determine its urgency, category, and routing.

- **Model selection**: The frontmatter specifies model: haiku. This is a deliberate choice. Since triage is a relatively simple classification task, the speed and cost-effectiveness of Haiku make it a better fit than a more powerful model like Opus.
- **Specific instructions**: The file provides a clear, structured process for analysis, including keyword matching for urgency levels and rules for categorization.
- **Structured output**: It instructs the agent to return its analysis in a consistent JSON format, making the output predictable and easy for other systems to use.

##### Skill for methodology: ticket-classification/SKILL.md

This skill teaches Claude the methodology of ticket classification. Unlike the agent, which performs the task, the skill provides the underlying knowledge.

**Clear description**: The description is written to be triggered by specific user requests.

```markdown
---
name: ticket-classification
description: Classify support tickets by urgency and category. Use when analyzing tickets, determining priority, routing customer requests...
---
```

- **Classification matrix**: The core of this skill is a detailed matrix that defines urgency levels and categories with specific criteria and keywords. This provides Claude with a robust framework for making classification decisions.
- **Examples**: The file includes concrete examples of different ticket types and the expected classification output, reinforcing the methodology through demonstration.

##### Bonus features

The solution includes additional files to demonstrate more advanced patterns.

- **kb-searcher.md**: A second subagent that searches a knowledge base for existing solutions, helping to deflect tickets.
- **sla-calculation/SKILL.md**: A skill that teaches Claude how to calculate precise SLA (Service Level Agreement) deadlines based on customer tier and urgency. It uses progressive disclosure, a design pattern where complex details are hidden in separate files, by linking to examples.md for detailed scenarios.
- **settings.json**: This file enhances security by explicitly defining which files and commands Claude can and cannot access. This prevents it from reading sensitive files or executing dangerous commands.

```json
{
  "permissions": {
    "allow": ["Read(sample-tickets/**)", "Bash(grep:*)", "Bash(find:*)"],
    "deny": ["Read(.env)", "Read(secrets/**)", "WebFetch"]
  }
}
```

#### Testing the Solution

The complete configuration can be tested by running commands in your terminal from the solution directory.

**Analyze a single technical ticket:**

```bash
claude "Analyze sample-tickets/technical.txt"
```

This should produce a HIGH urgency classification, technical category, and routing to the engineering team.

**Analyze a single billing ticket:**

```bash
claude "Analyze sample-tickets/billing.txt"
```

This should result in a MEDIUM urgency, billing category, and routing to finance.

**Process all tickets at once:**

```bash
claude "Classify all tickets in sample-tickets/ and prioritize by SLA"
```

Claude will use the glob tool to find all tickets, analyze them, and return a prioritized list.

#### Summary

This solution demonstrates how to:

- Structure a project with separate files for orchestration, specialized agents, and knowledge-based skills.
- Write clear, specific descriptions in YAML frontmatter to ensure agents and skills are triggered correctly.
- Select the appropriate model for the task, using faster models like Haiku for simple, high-volume tasks.
- Implement security best practices by restricting permissions with a settings.json file.
- Teach Claude complex processes and methodologies using classification matrices and examples within a skill file.

---

### Module Summary

You have successfully translated a multi-agent system design into a working, configured application. By structuring agents, skills, and project-level instructions within a .claude directory, you brought an intelligent system to life from the ground up. This practical, hands-on work demonstrates an ability to apply agentic design patterns to solve real-world problems.

You configured a complete system that can analyze, classify, and delegate tasks with precision and consistency.

#### How the system works

The multi-agent system is defined by a set of configuration files that work together to control its behavior.

##### The project configuration

All configuration lives within the .claude directory. The main entry point is the CLAUDE.md file, which sets the project's overall context.

- It uses YAML frontmatter to define top-level metadata like a description and a list of available tools.
- It uses markdown to provide high-level instructions about the system's architecture and how the different components, such as subagents and skills, work together.

##### Specialized subagents

You created subagents, which are specialized AI assistants designed for specific, focused tasks. Each subagent is defined in its own file within the .claude/agents/ directory and has its own:

- Clear mission or purpose
- Restricted set of tools
- Specific instructions and output formats

##### Domain knowledge with skills

You also implemented skills, which teach the system a reusable methodology or domain-specific process. Defined in the .claude/skills/ directory, a skill provides a standard process for complex tasks, like conducting company analysis. A skill is triggered when a request matches its description, and it often includes instructions on when and how to delegate work to the appropriate subagents.

#### Key Terms

- **Configuration**: The process of building a system of specialized AI assistants that work together to accomplish complex tasks.
- **Specialized AI agents**: Individual AI assistants designed with focused missions and limited tools to perform specific tasks within a larger system.
- **Reusable skills**: Domain-specific knowledge or methodologies taught to Claude that can be applied automatically when relevant.

#### What You Can Do Now

You are now equipped to build sophisticated AI assistants that can manage complex tasks by delegating work to specialized subagents. Consider applying this new capability to a personal or professional workflow. For example, you could create a personal research assistant that uses one subagent to find articles and another to summarize them.

The modular approach you now understand—separating orchestration, specialized tasks, and domain knowledge—is a powerful method for building scalable and maintainable AI systems.

---

## LESSON 12: Claude Skills

Welcome to Introduction to Claude Skills. By the end of this module, you will be ready to teach an AI agent your team's specific ways of working, ensuring it performs tasks exactly to your standards.

### Key Terms

- Skill
- Tool

### Why Skills Are Important

Imagine explaining the same complex process to a new colleague over and over. It is inefficient and leads to inconsistent results. You face a similar challenge when working with AI agents. How can you make sure an AI not only has the right tools but also understands the expert thinking behind how to use them?

This is where skills come in. Think of a skill as a digital playbook for your agent. It's a reusable package of your unique expertise, methodologies, and best practices. While a skill teaches the agent how to think, a tool is what the agent uses to perform an action.

For example, you can create a skill that teaches an agent:

- How to analyze code quality according to your company's strict engineering standards.
- The exact framework to follow when summarizing financial reports.
- The specific tone and style to use when drafting customer support emails.

By creating a library of these skills, you transform your team's hard-won knowledge from static documents into an active, intelligent resource that the agent can use on demand.

### What You Will Learn

This module introduces the foundational concepts behind skills. You will explore what skills are, how they provide an agent with expertise, and how they work alongside tools to get work done. You will also learn how to structure and write a basic skill so an agent knows precisely when and how to apply it.

Get ready to start building a smarter, more consistent AI assistant that truly understands how your organization operates.

---

### Skills in Claude Agent SDK

When interacting with AI models, it is common to repeat the same instructions or context to ensure consistent and accurate results. This process can be inefficient and lead to variability in outputs. A more structured approach is needed to encode specific methodologies, standards, and expertise for an AI to use reliably.

Skills in the Claude Agent SDK provide a solution by allowing the creation of reusable modules of expertise. A skill is a structured text file that teaches an AI how to think about a particular task or apply a specific framework. By packaging instructions, metadata, and optional resources, skills create a standardized knowledge base that can be applied consistently across different tasks and users.

#### Key terms

- **Frontmatter**: The metadata section at the top of a skill file, written in YAML format, that includes fields like name and description to inform the agent what the skill is and when to use it.
- **Body**: The main content section of a skill file, written in Markdown, that contains the detailed instructions, rules, examples, and frameworks for the agent to follow.

#### Video Transcript

Your company has its own way of doing things: coding standards, communication rules, you name it. You probably find yourself explaining these over and over to an AI, which wastes time and gives you inconsistent results. It's a frustrating loop.

Claude Skills break that repetitive loop. They let you package your team's expertise into reusable modules. It's a simple idea: teach once and let Claude apply that knowledge everywhere for any task.

What is a skill really? It's a structured text file that teaches Claude how to think about a task. Each skill packages instructions, metadata, and optional resources, which may include scripts and/or templates. These components make up your methodologies, your standards, and your frameworks.

Now, let's get one key idea straight: the difference between skills and tools. They sound similar, but they do completely different jobs in your agent's architecture. Getting this right is very important. Skills provide expertise — they teach Claude how to think. Tools, on the other hand, perform actions — they are what Claude uses to do things, like calling an API or running a script. Here's a simple way to picture it: skills are the training that explains how a job should be done; think of it as the training manual. Tools are the hands that actually perform the job. You need both for a good agent.

Let's look at a concrete example. A skill for code quality analysis would define your team's standards, like "code must be DRY and have over 90% test coverage." The tool would be a function like `run_linter` that gets the data. The skill uses that data to make a judgment.

You might be thinking, why not just stuff all this into the system prompt? System prompts are good for setting a general personality, but they are always active, like a constant background instruction for your agent. Skills are different. They are modular, and the agent only activates them when they are relevant to your specific task, provided you have configured it to do so. This makes your agent's knowledge base much more organized, scalable, and easier for you to maintain. This conditional activation also helps performance. By loading only the relevant knowledge for a task, you keep your context window focused and manage your token usage more efficiently. It's a smarter, more economical approach.

How do you build one? Every skill lives in a simple Markdown file at a specific path: `.claude/skills/your-skill-name/SKILL.md`. That's inside your project's `.claude` directory or the user's `home/.claude` directory. It has two parts. The top, the frontmatter, tells the agent what the skill is and when to use it. The bottom, the body, is where you teach the how and why behind your processes.

Inside that frontmatter, the description field is the most important part. You may already know about tools and how they require a description field for the agent to understand when to use them. Skills work the same way. This single sentence is what Claude reads to decide if your skill matches the request. A clear description is the secret to reliable activation.

A vague description means your skill never triggers. A specific description means precise activation. Compare these: "helps with code" versus "analyzes Python code for PEP 8 compliance, type hint coverage, and cyclomatic complexity, then produces a severity-ranked report." The first one — Claude has no idea when to use it. Now, the second one — Claude knows exactly when this skill is the right match.

The body of the file is where you put the actual knowledge. Using standard Markdown, you can use headers, tables, and lists to structure your frameworks. This structure helps the model accurately understand and apply your rules.

Consider your collection of skills as a reference library for your agent. The description is the title on each book's spine. Based on your request, the agent scans the titles to find the most relevant book to open.

Let's look at a practical example: a communication style analyzer. In this skill, you can teach the model by providing contrasting examples. You can show what passive language looks like and compare it to your company's preferred assertive language. The body of a skill is incredibly flexible. You can put rules, step-by-step examples, decision frameworks, checklists — whatever captures your expertise best. It's just Markdown, so you're not locked into any rigid format. The key is to write it the way you'd explain your process to a smart colleague who is new to the team.

Here's another skill you could build: an email etiquette expert. This skill can hold your company's specific rules, providing actionable feedback. It won't just say an email is bad — it can identify the issue, its severity, and suggest a fix.

The real power of this design appears when agents combine multiple skills. For a request like "analyze this email," the agent can autonomously select both the communication style and email etiquette skills to give a complete answer.

For your organization, skills are the path to standardization and scale. You define your best practices once, in one place. Every agent can then use that same skill, giving you consistent quality across your entire company.

Because skills are just files, distribution is just file management. Private skills live version-controlled in your repo. Commit them, review them in PRs, and they travel with your code base. Public skills can be shared across teams or even with the broader community. There's no special registry or package manager. It's files all the way down.

This also improves knowledge transfer. New team members can get up to speed faster by interacting with agents that already know your company's processes. It's like having an expert mentor available on demand.

By creating a library of custom skills, you are building a digital brain for your organization. You are encoding the hard-won wisdom of your best people into a reusable, scalable asset for everyone to use. This does more than make your AI helpful. It preserves and distributes your company's most valuable knowledge. You are turning institutional wisdom into an active part of your daily operations.

#### Skills vs. tools

It is important to understand the distinction between tools and skills, as they serve different functions within an agent's architecture.

- **Tools perform actions.** They are what the agent uses to do things. A tool is a concrete function, like an API call or a script, that executes a specific operation. Think of a tool as the set of hands that carries out the work.
- **Skills provide expertise.** They teach the agent how to think. A skill contains the knowledge, methodology, and evaluation criteria for a task. Think of a skill as the training manual or the expert's guidebook. Skills can also invoke scripts which belong to the scripts folder inside the Skill folder.

For example, a Code Quality Analysis skill would define an organization's coding standards, such as "code must be DRY and have over 90% test coverage." The corresponding tool might be a function like run_linter(), which executes a linting script on a file. The skill uses the output from the tool to make an informed judgment based on the predefined standards. The Code Quality Analysis Skill can also have access to a linter function built into the skill.

#### How skills compare to system prompts

While system prompts can set a general tone or provide high-level instructions, they are always active in the background. Skills are different because they are modular and conditionally activated. The agent only loads and uses a skill when it is relevant to the user's specific request using the frontmatter data as you will see below.

This modular approach offers several advantages:

- **Organization**: Knowledge is structured into discrete, manageable units.
- **Scalability**: It is easy to add, remove, or update individual skills without altering a single, monolithic prompt.
- **Performance**: By loading only relevant skills, the context window remains focused, leading to more efficient token usage.

#### Creating a skill

A skill is defined in a simple Markdown file located at a specific path: .claude/skills/[skill-name]/SKILL.md. This file has two main parts.

##### Frontmatter

The top of the file contains the frontmatter, which is YAML metadata that tells the agent about the skill. The most critical field is the description. This single sentence is what the agent uses to determine if the skill is relevant to a user's request.

A clear and specific description is essential for reliable activation.

- **Vague description**: "Helps with code." The agent will not know when to apply this skill.
- **Specific description**: "Analyzes Python code for PEP 8 compliance, type hint coverage, and cyclomatic complexity, then produces a severity-ranked report." The agent knows exactly when this skill is the right match.

The collection of skills acts as a reference library for the agent. The description of each skill is like the title on a book's spine, allowing the agent to quickly find the right one for the job.

##### Body

The body of the file contains the actual knowledge, written in standard Markdown. This is where the step-by-step processes, rules, frameworks, checklists, and examples are detailed. The flexible format allows expertise to be captured in the most effective way, whether through lists, tables, or descriptive paragraphs.

For instance, a skill for analyzing communication style could include contrasting examples of "passive" versus "assertive" language, teaching the model to identify and correct suboptimal phrasing according to company standards.

The frontmatter metadata is loaded into the LLM at start and the body of the skill is loaded whenever the skill is needed to perform a task.

#### Organizational benefits of using skills

By building a library of custom skills, an organization can create a centralized, digital knowledge base.

- **Standardization**: Best practices are defined once and applied consistently by every agent, ensuring uniform quality.
- **Distribution**: Because skills are just files, they can be version-controlled with tools like Git, reviewed in pull requests, and distributed alongside a codebase.
- **Knowledge Transfer**: Agents equipped with company-specific skills can help onboard new team members by providing instant access to established processes and expertise.

Ultimately, skills transform institutional wisdom from static documentation into an active, scalable asset that enhances daily operations.

---

### Module Summary

Congratulations on completing this module. You can now create reusable modules of expertise, called skills, that teach an AI agent how to think and perform tasks according to your specific standards.

You have learned how to structure and encode your knowledge in a way that makes AI agents more reliable and consistent. By creating a skill file with frontmatter for metadata and a body for detailed instructions, you can build truly helpful assistants. With this understanding, you can translate an organizational best practice—like a code review checklist or a communication style guide—into a skill that any agent can use. This means you can ensure tasks are completed with the same level of quality and attention to detail every single time, turning institutional wisdom into an active, automated asset.

#### Key Terms

- **Skill**: A structured text file that provides an AI agent with specific expertise, instructions, and frameworks on how to approach a task. It can also run scripts assigned to the skill wherever required.
- **Tool**: A function or API that an AI agent uses to perform an action, such as running a script, fetching data, or interacting with an external system.

---

## LESSON 13: Creating Claude Skills

Building agents that can follow instructions and use tools is a powerful capability. Now, it is time to give those agents specialized expertise that can be reused, shared, and combined.

### The Power of Reusable Expertise

Imagine building a team of human experts. It would not be necessary to re-explain their entire job every time they were given a new assignment. A senior developer already knows the principles of a good code review, and a communications coach knows how to analyze professional tone. They can simply be pointed at a task, and they apply their established skills.

This is the core idea behind Claude Skills. They allow a specific set of instructions and knowledge to be packaged into a reusable component. Instead of creating massive, complex prompts, a library of skills can be built that Claude can discover and apply intelligently to solve problems.

### Key Terms

- Skill
- Agent
- settingSources
- Zod
- Structured Output
- Skill Tool

### What to Expect in This Module

This module shows how to transform agents from general assistants into a team of specialists.

- **See it in action**: A demonstration shows an agent that analyzes an email by discovering and combining two distinct skills: one for professional etiquette and another for communication style.
- **Build your own**: A hands-on exercise guides the process of building a practical tool from scratch: an expert JavaScript code reviewer powered by a custom skill.

By the end of this module, the ability to build more sophisticated and organized agents will be clear. The knowledge will be in place to create custom skills to give Claude unique capabilities for any task imaginable.

---

### Demo: Claude Skills - Multi-Skill Email Analysis

This demonstration shows how to build an agent that uses two separate Claude Skills to perform a comprehensive analysis of an email. This showcases how Claude can autonomously discover, select, and combine multiple skills to complete a complex task.

#### Video Transcript

Welcome back. Structured outputs that we saw in Lesson 7 guarantee the shape of Claude's response. But what about the quality of that response? How do you ensure Claude applies specific domain knowledge — say your company's style guide, or your team's code standards, or your industry's regulations if you're in one of the highly regulated industries? That's what skills are for.

Skills in the Claude Agent SDK, or in Claude in general, are reusable knowledge modules stored in `.claude/skills`. As we see here in my Lesson 8 folder in the demo, we can see a `.claude` folder. In here, we have two skills. There's a skills folder with two skills here. First is communication-style, and the second is email-etiquette. That's all you need to define skills: a folder with the name of the skill, and then SKILL.md.

What does this SKILL.md contain? Let's explore one of them. The first thing we notice is it has a name and description. This is the YAML frontmatter — stuff that is very important for Claude to understand what that skill is, what it does, and when to invoke it, or when to actually read the whole file. Because at first, Claude doesn't read the entire thing. This whole file isn't loaded into Claude's context. The only thing that's loaded at first is this frontmatter — so the name and the description. Then Claude autonomously decides whether a task requires this sort of skill, and then and only then, it goes and reads the entire file. That's pretty powerful context engineering stuff, context preservation.

The second skill we have is email-etiquette. Again, the name and the description: "professional email communication expert providing guidance on tone, structure, clarity, and etiquette for business emails." These are two things that are specific to our company, let's say, that we're going to use to review some emails.

The purpose of this demo, or the scenario of this demo, is to review some sample emails according to the skills and the standards that we have in our company. I have a list of emails here — some are too casual, some are appropriate, some are too formal, and so on and so forth. We're going to use some of them to demonstrate the skills in action in the Claude Agent SDK.

Let me go to my index file. I have a test skill discovery just to see when Claude actually loads the skill and what it actually loads. I have a very bare-bones agent, nothing different from what we saw earlier, except now we have two things in our options that I want you to pay attention to.

The first is settingSources. You must specify this in order for Claude to understand where to look for the skills. Here we specify project and user. What does that mean? Project means look in the working directory, or wherever the current working directory of this project is. You must find a `.claude`, or you should find a `.claude/skills`, and that's where you look for skills. If that doesn't exist, then look at the user level. At the user level, there is a `.claude` in your user directory — look at that and see if you get the skills from there. First, we'll look at the project, the current folder, and then it will look at the user folder.

Then we specify our model. Then the second most important thing for skills is that allowedTools must have the Skill tool. This is the tool that allows Claude to actually read and apply the skill files.

Here I have a very simple prompt: "What skills do you have available?" This is just to test Claude's awareness of skills. Does it actually know that they exist? Then let's run this. To run this is npm run start. Here we can see in Claude's response, "I have two skills available." What you see here is very similar, if not identical, to the frontmatter we have — that's the name of the skill, and that is the description of the skill; name of the skill, the description of the skill. As you can see, Claude is already aware of the skills it has.

Now, let me clear this out and collapse this. I want to actually run you through a real example. Here, I'm going to comment this out and then uncomment my review-casual-email. In review casual email, we're going to review one of the casual emails we have here.

Here is our email reviewer. Let me walk you through the agent there. The first is our prompt: "You are an email and communication analyst. Use the available skills to analyze this email," and then we provide one of the emails in the samples, and then we ask it to apply the skills' criteria to assess all of these things. Then we return an analysis with all of these things, including a revised email, strengths, issues, a score, communication style, and overall tone.

Now let's discuss our agent. reviewEmail has a Claude Agent SDK agent. As you can see from the query here, we're listening for messages. We're passing it the prompt we just saw. Then, in options, we specify our current directory, which is the current project root. Then we ask it to look for skills in the project folder, which is this current working directory. As we understand now, allowedTools must have the Skill tool in order for Claude to read and apply the skills. Then we add some outputFormat, just because we need the review to follow a specific schema that is specified here in Zod, like we saw in Lesson 7 — here: overall tone, communication style, score, issues, strengths, and a revised email. Now Claude will return that exact schema.

Here, we check for assistant messages. I'm console logging the tools just so you can see that we're actually correctly using or invoking the Skill tool and the structured output tool. And here, I'm parsing the response from Claude and returning it to the caller. If there are any issues here related to structured outputs, I'm just catching those and throwing an error. Otherwise, I'm just throwing an error in general.

Let's run this and see now what happens. npm run start again. Here we're reviewing this input email: "Hey boss, need you to sign off on that thing ASAP." That's the too-casual one, I believe. Now we can see that Claude is correctly invoking the Skill tool. That's why it's very important to have the Skill tool as one of the allowedTools when you're defining your agent.

Now we're preparing the structured output, and that's the full response from Claude. Let's go through it. Here, it identified the tone as too casual, correctly so. Communication style is passive-aggressive, and it gave it a score of 25 out of 100. It identified six issues. Some of them are critical, and others are warnings. The tone, clarity — here, the tone, for example, "ASAP" thing is too informal and abbreviated, shows a lack of professionalism. Then it flagged a few other things here, according to our schema. It also suggested a revised email, because in our prompt and in our structured output schema, we asked it to give us a revised email if the score is below 80. In this case, it is 25, so it suggested a revised email that is more professional and more structured.

That's it. That's skills in action in the Claude Agent SDK. To recap, the only two things you need really are the settingSources inside your options — this could be project or user — and allowedTools must include the Skill tool. You must define your skills within `.claude/skills` in one of the folders you specified here. That's skills in the Claude Agent SDK.

#### Access the workspace

Access the workspace from the Cloud Resources tab and navigate to the lesson-08-claude-skills/demo folder to find the demo code. If you want to run the code locally, you can also find it on GitHub.

#### Project scenario

Imagine your team needs to improve the quality and consistency of its email communications. You will build an agent that analyzes emails for two aspects:

- **Email Etiquette**: Evaluates tone, structure, clarity, and professionalism.
- **Communication Style**: Identifies assertive, passive, aggressive, or passive-aggressive patterns.

By combining these two skills, the agent can provide a holistic review of any given email.

#### Project structure

The project is organized with a dedicated directory for skills, which is a standard convention. Each skill resides in its own subdirectory.

```
demo/
├── .claude/
│   └── skills/
│       ├── email-etiquette/
│       │   └── SKILL.md        # Skill for reviewing email etiquette
│       └── communication-style/
│           └── SKILL.md        # Skill for analyzing communication style
├── src/
│   ├── email-reviewer.ts       # The main agent function
│   ├── sample-emails.ts        # Sample emails for testing
│   └── index.ts                # Script to run the demo
└── README.md
```

#### Setup and authentication

Follow these steps to set up and run the project.

##### Step 1: Install dependencies

From the repository root directory, run the following command to install the necessary packages:

```bash
npm install
```

##### Step 2: Configure environment variables

You need to create a .env file to store your API credentials.

Copy the example file:

```bash
cp .env.example .env
```

In the Vocareum workspace, the ANTHROPIC_API_KEY is pre-configured. You only need to ensure the .env file specifies the model.

For local development, open the .env file and add your ANTHROPIC_API_KEY.

If you encounter an Error: ANTHROPIC_MODEL is not set, it means the .env file was not created correctly.

#### Understanding the skills

This agent uses two distinct skills, each defined in its own SKILL.md file.

##### The email-etiquette skill

This skill acts as an expert in professional email communication. It assesses an email based on several criteria:

| Category | Issues Analyzed |
|----------|-----------------|
| Tone | Checks if the language is too casual (slang, emojis) or too formal. |
| Structure | Looks for a clear greeting, purpose, and sign-off. |
| Clarity | Identifies vague requests or missing context. |
| Grammar | Spots typos and incomplete sentences. |

##### The communication-style skill

This skill focuses on the underlying communication patterns within the text.

| Style | Characteristics |
|-------|-----------------|
| Assertive | Clear, direct, and respectful language. |
| Passive | Uses excessive hedging or over-apologizing. |
| Aggressive | Contains blaming, demanding, or dismissive language. |
| Passive-aggressive | Uses sarcasm or backhanded compliments. |

#### How claude discovers and uses skills

A critical part of making skills work is the YAML frontmatter at the top of each SKILL.md file. Claude reads the description field to understand what a skill does.

```markdown
---
description: "Analyzes communication style in messages identifying assertive, passive, aggressive, or passive-aggressive patterns"
---

# Communication Style Analyzer Skill
...
```

When you prompt the agent, Claude uses these descriptions to find and select the most relevant skills for the task. This process is called skill discovery.

The following snippet from email-reviewer.ts shows how the agent is configured to discover skills from the project directory.

```typescript
// src/email-reviewer.ts

for await (const message of query({
    prompt: `Use the available skills to analyze this email...`,
    options: {
    cwd: PROJECT_ROOT,                    // Path to where .claude/skills/ lives
    settingSources: ["project"],          // Load skills from the filesystem
    allowedTools: ["Skill", "Read", "Grep", "Glob"],
    },
})) { ... }
```

The combination of a descriptive prompt and the settingSources: ["project"] option allows Claude to autonomously find and use both the email-etiquette and communication-style skills. Here, PROJECT_ROOT refers to the root directory of the demo project.

#### Combining skills with structured outputs

The agent does not just run the skills; it synthesizes their findings into a single, structured JSON object. This is achieved by providing a Zod schema to the agent's outputFormat option.

The EmailReviewResultSchema in email-reviewer.ts defines the final structure, which includes fields for overallTone, communicationStyle, score, and a list of issues. Claude populates this structure by combining insights from both skills, demonstrating a powerful way to build robust and predictable agents.

#### Running the demo

To see the agent in action, run the following command from the demo directory:

```bash
npm start
```

You will see output in your terminal where the agent:

1. Receives a sample email.
2. Indicates that it is using its tools ([Tool]: Skill).
3. Prints a structured analysis of the email.

#### Example output

The final output is a JSON object that combines the analysis from both skills into a single, structured response.

```json
{
    "overallTone": "Slightly Aggressive",
    "communicationStyle": "Aggressive",
    "score": 65,
    "issues": [
    {
      "issue": "The email uses demanding language ('You need to finish this today').",
      "suggestion": "Soften the language to be more collaborative, such as 'Could we prioritize getting this finished today?'"
    },
    {
      "issue": "The email is missing a professional sign-off.",
      "suggestion": "Add a sign-off like 'Best regards' or 'Thanks' followed by your name."
    }
    ]
}
```

#### Summary

This demo shows how you can build sophisticated agents by composing multiple skills. The agent can analyze a problem from different angles by leveraging the specialized expertise defined in each skill. By defining clear skills and using a descriptive prompt, you empower Claude to autonomously select and combine the right tools for the job. Storing skills in the .claude/skills directory provides a conventional way to organize and reuse expertise across different agents.

---

### Exercise: Claude Skills - JavaScript Code Reviewer

In this exercise, an agent will be built that acts as an expert JavaScript code reviewer. It will combine the power of Claude Skills with the reliability of structured outputs to create a tool that can automatically analyze code for quality, bugs, and security issues.

This exercise challenges the integration of skills that are loaded from a project directory and the processing of the agent's response in a type-safe manner using Zod schemas.

#### Goal of the Exercise

The goal is to complete the src/js-reviewer.ts file to create a function that takes a JavaScript file path, uses a Claude Skill to review it, and returns a structured, type-safe analysis of the code.

#### Learning Objectives

- Load Claude Skills from the .claude/skills/ directory using settingSources.
- Combine Skills with structured outputs for type-safe results.
- Use Zod schemas with zodToJsonSchema() for API compatibility.
- Handle structured output validation and error checking.

#### Project Setup

Access the workspace from the Cloud Resources tab and navigate to the lesson-08-claude-skills/exercise/starter folder to find your starter code. If you want to run the code locally, you can also find it on GitHub.

Before beginning, the environment needs to be set up. The starter files for this exercise are located in the exercise/starter/ directory.

Install dependencies: From the root directory of the repository, run the following command to install the necessary packages.

```bash
npm install
```

Configure environment variables: Copy the example environment file to create your own configuration.

```bash
cp .env.example .env
```

In the .env file, ensure ANTHROPIC_MODEL is set. The API key and base URL are pre-configured in the course environment. For local development, add your own credentials.

#### File Structure Overview

The starter project contains several files. Here are the most important ones for this exercise:

- **.claude/skills/js-code-review/SKILL.md**: The skill that defines the agent's expertise in reviewing JavaScript code.
- **src/js-reviewer.ts**: The file where the code will be written. It contains TODO comments for guidance.
- **src/index.ts**: A test file that runs the code reviewer against a sample file. This file does not need to be edited.
- **src/sample-code/issues.js**: A sample JavaScript file with intentional problems for the agent to find.

#### Your Tasks

All work will be focused entirely within the src/js-reviewer.ts file. Follow the TODO comments to complete the implementation.

##### Task 1: define zod schemas

Define the Zod schemas for the structured output. This ensures that the data received from the model is correctly typed and structured.

- **CodeIssueSchema**: Define this schema to represent a single issue found in the code. It should include fields for line, severity, category, message, and suggestion.
- **CodeReviewResultSchema**: This is the top-level schema. It should include the filename, a summary of the review, an array of issues (using CodeIssueSchema), a quality score, and an array of recommendations.

##### Task 2: convert zod schema to JSON schema

Use the zod-to-json-schema library to convert the CodeReviewResultSchema into a JSON Schema format that the Claude API understands. Remember to use the { $refStrategy: "root" } option to ensure all definitions are properly inlined.

##### Task 3: create the review prompt

Write a clear and direct prompt for Claude. The prompt should instruct the model to:

- Act as an expert JavaScript code reviewer.
- Read the content of the file at the provided path.
- Use the js-code-review skill to perform its analysis.
- Return its findings in the structured JSON format that was defined.

##### Task 4: implement the reviewJavaScriptFile function

This is the main part of the exercise. Use the query function from the Claude Agent SDK to interact with the model.

- Use an async generator (for await...of) to process the stream of messages from the agent.
- Configure the query options to load the skill and request structured output.
  - Set cwd: PROJECT_ROOT so the SDK can find the .claude directory.
  - Use settingSources: ["project"] to enable loading skills.
  - Include "Skill", "Read", and other necessary tools in allowedTools.
  - Set outputFormat to use the JSON schema created in Task 2.
- Find the message containing the structured_output.
- Use the CodeReviewResultSchema schema to parse and validate the output. If validation succeeds, return the data. If not, handle the error appropriately.

#### Run and Verify Your Work

Once all the TODOs have been completed, run the test harness from the exercise/starter/ directory.

```bash
npm start
```

#### Success Criteria

The program is working correctly if the console output displays a detailed code review for issues.js. The output should include:

- The file name being reviewed.
- A quality score between 0 and 100.
- A list of issues found, each with a line number, severity, and suggestion for a fix.
- A list of overall recommendations for improving the code.

#### Summary

In this exercise, a practical tool was built by combining a custom Claude Skill with structured outputs. This covered how to make skills available to an agent using settingSources and how to enforce a reliable, type-safe output format using Zod and JSON Schema. This pattern is powerful for creating predictable and robust AI-powered applications.

---

### Exercise Solution: Claude Skills - JavaScript Code Reviewer

In this exercise, an agent was built that reviews JavaScript files for quality, bugs, and security issues. This solution uses a custom skill to provide the agent with specialized knowledge for code analysis and combines it with structured output to ensure predictable, type-safe results.

#### Video Transcript

In the exercise, you're asked to work on a JS reviewer agent. Now that JavaScript reviewer agent will use a JavaScript code review skill to analyze some sample code and provide guidance on what the issues are, or if the code is clean, provide some further enhancements. Let's look at the code for the solution.

Now, here we start with the `.claude` folder. Inside the `.claude` folder here, we have a skills folder, and within that skills folder, we have a js-code-review skill. Now that SKILL.md — just that Markdown file — defines some guidelines to review JavaScript code. The first thing you need to take note of is that we need a name and a description for that skill, because this is all that gets loaded into Claude's context at first. At first, all Claude sees is the name of the skill and a description of what the skill does. It only loads the rest of the actual Markdown if needed — if Claude autonomously decides "I need to review some JavaScript file, let me look at all this guidance about how to review JavaScript files correctly." Now, that's the SKILL.md inside the `.claude/skills` folder.

Now let's look at the sample code that we are given. You have a clean file — that's clean JavaScript code — and then we have some code with issues. As you can see, we have a `var` keyword being used instead of `let` or `const`, and we have an API key that's actually hard-coded in the file. We have some data set to null. We have a bunch more issues here, like we're mutating the array as we are iterating over it. That's a problem, things like that. This code clearly has some issues, and we want our JavaScript reviewer agent to use our js-code-review skill to tell us about all of these issues.

Let's look at the actual agent implementation. That's within the reviewJavaScriptFile function. Here, we have our Claude SDK agent. We have our prompt, which is here at the top. Let's go through it: "You are a JavaScript code reviewer. Use the js-code-review skill to analyze the JavaScript file at" — and we provide a file path. The file path is one of these. We either provide the clean one or the issues one. I will provide the issues one for this exercise. Then we have some steps to follow for the agent, what the agent should focus on, and the shape of the data that it will return. The shape of the data is actually enforced by structured outputs.

Again, for skills, two things are extremely important. What you see in line 105: settingSources within options of the query object must be set to either project, user, or both. And in allowedTools, we must have the Skill tool. The Skill tool in allowedTools is what allows Claude to actually read the skill and use and apply the skill correctly. Now that we have our settingSources, and we have the Skill in our allowedTools, our agent can correctly invoke our skill where needed.

We have some outputFormat, we have a schema that we want Claude to follow to generate a consistent output. Then here I'm console logging the tool use just so you can correctly see that Claude used the Skill tool. Then I'm handling some errors here — nothing you haven't seen before.

Now let's run this and see what happens. I navigate to my Lesson 8, Claude Skills, exercise, solution — npm run start here. We are reviewing the code with issues. We're invoking the Read tool to read the code. Then we're invoking the Skill tool to learn more about how we review JavaScript files, because Claude internally verified that this is a JavaScript file after reading it, and then it invoked the Skill tool to correctly analyze the JavaScript code.

Now we're preparing our structured output, matching the schema. Here are all the issues that Claude found. As you can see, there are 15 issues with this code. Let's see if it figured out some of the ones we spotted in the beginning. Correctly so, we have our hard-coded API key. We have "use const or let instead of var," some more "use let instead of var" here. Then we have "modifying an array while iterating over it causes infinite loop" — that's also correct. Then some more const instead of var.

As you can see, Claude correctly parsed our file, read our skill, applied the knowledge in that skill to analyze the code properly, and returned a structured output with its recommendations. This is a powerful pattern in case you have some proprietary knowledge that you want Claude to apply to its tasks. You put that, you bundle that in a Markdown file, and you put it under a `.claude` skills folder using a SKILL.md, and then in the actual code, in the agent, all you need is to specify the Skill tool in the allowedTools and set your settingSources, and Claude will take it from there.

#### Access the workspace

Access the workspace from the Cloud Resources tab and navigate to the lesson-08-claude-skills/exercise/solution folder to find the solution code. If you want to run the code locally, you can also find it on GitHub.

#### Solution Walkthrough

This solution involves three main parts: defining the skill, creating the agent logic to use that skill, and setting up a test file to run the review.

##### Step 1: define the JavaScript code review skill

The expertise for the agent is defined in the .claude/skills/js-code-review/SKILL.md file. This file acts as a detailed instruction set for the agent on how to perform a JavaScript code review.

- **Expertise and Capabilities**: The skill first establishes its role as a JavaScript and TypeScript code reviewer.
- **Analysis Criteria**: It provides a comprehensive list of what to look for, categorized into quality issues, potential bugs, security vulnerabilities, and best practices. This gives the agent a structured checklist.
- **Output Format**: The skill defines the exact JSON structure for the output. This instruction is essential for getting consistent results, especially when combined with a JSON schema.

````markdown
# Output Format

Return JSON with:
```json
{
  "filename": "path/to/file.js",
  "issues": [
    {
      "line": 10,
      "severity": "error" | "warning" | "info",
      "category": "bug" | "security" | "quality" | "style",
      "rule": "no-var",
      "message": "Description of the issue",
      "suggestion": "How to fix it"
    }
  ],
  // ...
}
```
````

##### Step 2: Define the structured output schema

In src/js-reviewer.ts, the Zod library is used to create a schema that mirrors the JSON structure defined in the skill. This ensures that the data received from the agent is type-safe.

The CodeReviewResultSchema defines the expected shape of the review, including nested objects for individual issues. This schema is then converted into a standard JSON Schema format that the Claude Agent SDK can use.

```typescript
const CodeReviewResultSchema = z.object({
  filename: z.string().describe("Name of the reviewed file"),
  summary: z.string().describe("Brief summary of the code review"),
  issues: z.array(CodeIssueSchema).describe("List of issues found"),
  score: z
    .number()
    .describe("Overall code quality score from 0-100"),
  // ...
});
```

##### Step 3: Implement the agent logic

The core logic is inside the reviewJavaScriptFile function in src/js-reviewer.ts. Here, the agent is configured and called.

The query function is configured with specific options to enable the skill and enforce structured output:

- **cwd: PROJECT_ROOT**: Sets the current working directory to the project root, so the agent can find the .claude/skills/ directory.
- **settingSources: ["project"]**: The settingSources option tells the agent to load skills from the filesystem.
- **allowedTools: ["Skill", "Read", "Grep", "Glob"]**: The Skill Tool ("Skill") must be included to allow the agent to use the loaded skill. The other tools (Read, Grep, Glob) are permissions for the skill itself to use.
- **outputFormat**: This option is passed the JSON schema generated from the Zod schema, forcing the agent's final output to match it.

```typescript
export async function reviewJavaScriptFile(
  filePath: string
): Promise<CodeReviewResult> {
  for await (const message of query({
    prompt: reviewPrompt(filePath),
    options: {
      cwd: PROJECT_ROOT,
      settingSources: ["project"],
      model,
      allowedTools: ["Skill", "Read", "Grep", "Glob"],
      outputFormat: {
        type: "json_schema",
        schema: CodeReviewJSONSchema,
      },
    },
  })) {
    // ... process result
  }
}
```

When a successful result is received, it is parsed with CodeReviewResultSchema.safeParse() to validate the structure before returning the typed data.

##### Step 4: Test the implementation

The src/index.ts file serves as a simple runner to test the agent. It calls reviewJavaScriptFile with the path to src/sample-code/issues.js, which contains multiple intentional code problems. The script then formats and prints the structured JSON result to the console, demonstrating that the agent successfully identified the issues.

#### Common Mistakes to Avoid

- **Forgetting to set settingSources**: If settingSources: ["project"] is omitted, the agent will not load the skill from the .claude/skills/ directory and will not know how to perform the review.
- **Incorrect cwd path**: The cwd path must point to the directory containing the .claude folder. An incorrect path will prevent the skill from being loaded.
- **Missing "Skill" in allowedTools**: The agent can only use tools that are explicitly permitted. If "Skill" is missing from the allowedTools array, it cannot apply the code review skill.
- **Schema Mismatch**: Ensure the Zod schema in the code matches the output format described in the SKILL.md. A mismatch can confuse the model and lead to validation errors.

#### Summary

This exercise demonstrates how to create a powerful, specialized agent by defining a reusable skill. By setting settingSources: ["project"] and including the Skill tool, the agent was instructed to load and apply expert knowledge from a local SKILL.md file.

This was combined with structured output by providing a JSON schema derived from a Zod definition. This forced the agent to return its findings in a predictable, machine-readable format. The final agent can read a file, apply the js-code-review skill, and return a validated, type-safe JSON object detailing its analysis.

#### Takeaways

- Skills allow for the encapsulation and reuse of expert knowledge for specific tasks.
- Filesystem skills are loaded by setting settingSources: ["project"] and providing the correct cwd.
- An agent must have the "Skill" tool enabled in allowedTools to use a loaded skill.
- A skill can only use a limited set of tools: Read, Grep, and Glob.
- Combining skills with structured output creates reliable agents that produce predictable, type-safe data.

---

### Module Summary

Congratulations on completing this module. You have successfully built agents that discover, select, and combine multiple skills to perform complex tasks. You have moved beyond simple prompts to create sophisticated agents that can follow expert instructions and produce reliable, structured data. This is a powerful combination that unlocks new possibilities for building intelligent applications.

You now have the ability to create specialized AI assistants for your own workflows. For instance, you can build a code reviewer that enforces your team's specific coding standards or an email analyzer that ensures all communications meet a certain quality bar.

#### Apply what you have learned

Think about a repetitive analysis task you perform at work. Could you create an agent to automate it? For example, you could build an agent that reviews user feedback from a survey. By combining separate skills for sentiment analysis and feature identification, the agent can produce a single, comprehensive review formatted as a JSON object.

You have learned how to provide your agents with reusable expertise, making them more capable and predictable. This is a fundamental pattern for building robust, production-ready AI applications. Keep exploring and applying these concepts to automate and improve your work.

#### Key Terms

- **Skill**: A reusable component that packages a specific set of instructions and knowledge, allowing an agent to apply specialized expertise.
- **Agent**: An AI system capable of following instructions, using tools, and applying skills to solve problems.
- **settingSources**: An option in the query function that tells the SDK where to look for configuration files, including skills, typically loading from the .claude/ directory when set to ["project"].
- **Zod**: A TypeScript-first schema declaration and validation library used to define and validate data structures, ensuring type-safe results.
- **Structured Output**: A feature that constrains an agent's response to a specific format, such as a JSON schema, ensuring predictable and parsable results.
- **Skill Tool**: A specific tool ("Skill") that must be included in allowedTools for an agent to discover and use a loaded skill.

---

## LESSON 14: Configuring Claude Code for a Multi-Surface Monorepo Team

#### Video Transcript

Hi. So let's say you've just been handed a big job: rolling out Claude Code to a 12-person team that all works in one large monorepo. Right now, everyone sets up their own way. The conventions drift, the reviews come out inconsistent, and the pre-deploy checks dump piles of output right into the conversation. In this module, we're going to fix all of that with one version-controlled setup that the whole team picks up automatically.

Let me show you what it feels like to use. Here I've opened a React component, and the nice part is the rules for React load on their own, just because of the file I'm in. Now, let me ask Claude, right here in the Claude Code session, to make each card row clickable using a div with an onClick. You can see it here — it won't do it, because this directly violates the project rule defined in the react.md file, and it offers to create a button instead. I didn't have to remember this. The configuration did it for me.

Now, let me switch over to the API file, handler.ts. The React rules quietly step aside and the API rules take over here. Let's review this file. I'm back in the Claude session, and I will review this handler file. Here's the thing I like: it's the same review command the whole team runs. But because I'm in API code right now, it checks our API conventions, not the React ones. This has now completed the review and given us the output.

Similarly, right before shipping, we can also run the deploy-check skill that we have. It will look over the working tree, the diffs, and the CI checks. Normally, that's a flood of output. But here all of that work runs off to the side in a forked sub-agent. What comes back is just this one tight verdict — pass or fail, with the three checks. My main conversation stays clean.

You will build all of this across four short exercises: the shared rules, the review command, the forked deploy check, and a decision doc for your team. By the end, the configuration will be yours. So let's get started.

### In this lesson, you'll learn how to:

- Compose modular Claude Code configuration for a team monorepo by combining a CLAUDE.md hierarchy with @-imported standards and path-scoped .claude/rules/ files with glob frontmatter
- Author a project-scoped slash command with read-only allowed-tools and iterative-refinement criteria — explicit categories, worked I/O examples, an interview pattern, and interacting-vs-independent bundling
- Author a project-scoped skill with context: fork and read-only allowed-tools so verbose pre-deployment output stays out of the main session
- Select plan mode vs. direct execution and delegate isolated discovery to the Explore sub-agent, with reasoning anchored in the codebase

By the end, you'll be able to ship a configuration the whole team loads automatically, so the right conventions activate for whichever surface a teammate is editing.

Heads up — this is a hands-on, build-it project, a step up from the concept lessons and quizzes. Instead of writing algorithms you'll author real Claude Code config — CLAUDE.md files, YAML frontmatter, a /review slash command, and a forked skill — checked by a pytest suite and a validator CLI. Each step ships a starter/ with TODO blocks and a solution/ to check against. There's a lot of Claude Code-specific vocabulary here; if a term is new, that's expected — go a step at a time and lean on the starter comments.

### What You'll Build

You'll build a version-controlled Claude Code configuration for a 12-person retail team's monorepo — React frontend, Node API, Postgres data layer, tests co-located throughout.

At the root sits a CLAUDE.md that stays under 200 lines because it @-imports the team's four shared standards instead of inlining them. Three path-scoped rule files under .claude/rules/ activate per surface: the React rule for components, the API rule for handlers, the test rule that cross-cuts both trees. A .claude/commands/review.md slash command runs the team's PR checklist read-only and the same way for everyone. A .claude/skills/deploy-check/SKILL.md runs pre-deployment validation in a forked sub-agent and returns one structured verdict. And a docs/plan-mode-vs-direct-execution.md decision doc names the right mode for four shapes of work, with examples drawn from this repo's actual files.

The included Python validator (ecommerce-team-config) and its 35-test suite certify each piece as you build it, so you're never guessing whether a config is correct.

### How the Project Unfolds

The project comes together in four exercises. Each one picks up where the last left off, and by the end of Exercise 4 you have the full configuration passing all 35 tests.

| # | Exercise | What you add to the team's configuration |
|---|----------|------------------------------------------|
| 1 | Compose Modular Claude Code Configuration | The CLAUDE.md hierarchy with @-imports plus path-scoped .claude/rules/ for API and tests (the React rule is the provided worked example). |
| 2 | Author the Project-Scoped /review Slash Command | .claude/commands/review.md with read-only allowed-tools, an interview pattern, a must-report-vs-skip taxonomy, bundling guidance, and two worked I/O examples. |
| 3 | Author the Forked /deploy-check Skill | .claude/skills/deploy-check/SKILL.md with context: fork, read-only allowed-tools, three checks (each Detect / Pass / Fail), and a skill-vs-CLAUDE.md rubric. |
| 4 | Document the Plan-Mode / Direct-Execution / Explore Decision Framework | docs/plan-mode-vs-direct-execution.md with the Knight-Webb citation and four worked examples drawn from this repo's real files. |

Each exercise leaves the project runnable with its tests green, so you're never far from something that works.

### What You'll Have at the End

- A version-controlled, modular CLAUDE.md hierarchy your team picks up automatically on clone.
- Three path-scoped rule files that load conventions only for the files Claude is editing.
- A /review slash command everyone runs the same way, read-only and with explicit criteria.
- A /deploy-check skill that runs in a forked sub-agent so its verbose output never crowds your main session.
- A team decision doc tying plan mode, direct execution, and the Explore sub-agent to real shapes of work, with the Knight-Webb anchor talk cited correctly.
- A working Python validator and 35-test suite that lets you drift-check the configuration over time.

### Resources

- Exercise 1 starter: 01-compose-modular-claude-code-configuration/starter/
- The /memory slash command, which shows exactly which configuration files actually loaded for your session — your first stop whenever a convention isn't taking effect.

---

### Modular Claude Code Configuration

#### Key takeaways

- The root CLAUDE.md ships in version control and loads automatically for every teammate. Keep it short by composing, not inlining.
- `@.claude/standards/frontend.md` is a bare import directive on its own line — an @ immediately followed by the path, with no import keyword and no space. It pulls in always-loaded standards so the entry point stays scannable. The Markdown-link form ([name](path)) renders but does not import.
- .claude/rules/*.md files carry YAML frontmatter with a paths: glob list and load only when Claude is editing a matching file. That's the difference between always-loaded standards and path-scoped rules.
- Globs cross-cut directories. A test rule with paths: ["**/*.test.tsx", "**/*.test.ts"] matches test files anywhere, so a file under src/components/ can pick up the React rule and the test rule at once — something a directory-scoped CLAUDE.md can't express.
- When a convention isn't being followed, run /memory first. It shows which configuration files actually loaded.

#### A small worked example

Here's the structure you'll build in the next exercise: a root CLAUDE.md that imports the shared standards, and two rule files whose paths: globs decide when they activate. Notice how the test glob cross-cuts both directory trees.

```markdown
<!-- CLAUDE.md (root of repo) -->
@.claude/standards/frontend.md
@.claude/standards/api.md
@.claude/standards/database.md
@.claude/standards/testing.md
```

```yaml
# .claude/rules/react.md frontmatter (the provided worked example)
---
description: Conventions for React components and pages
paths:
  - "src/components/**/*"
  - "src/pages/**/*"
---
```

```yaml
# .claude/rules/tests.md frontmatter (cross-cuts both directory trees)
---
description: Conventions for co-located test files
paths:
  - "**/*.test.tsx"
  - "**/*.test.ts"
---
```

---

### Exercise: Compose Modular Claude Code Configuration

Picking up from the demo: the team's monorepo scaffold is already in place — React frontend, Node API, Postgres data layer, tests co-located throughout. But the Claude Code configuration is empty. The first thing you'll add is the foundation everything else in this project depends on.

This is Exercise 1. The bootstrap scaffold gives you the validator package, the test suite, the src/ tree, and one worked example rule file. You write the CLAUDE.md hierarchy and two more rule files.

#### The idea in one breath

The root CLAUDE.md loads for every session automatically. The @-import directive composes modular standards from .claude/standards/ so the entry point stays scannable. And path-scoped .claude/rules/*.md files with YAML frontmatter add conventions per file Claude is editing.

The mental model that's easy to get wrong is scope. Without a side-by-side comparison, it's easy to conflate user-level (~/.claude/, personal, never shared) with directory-level (a subdirectory's CLAUDE.md, scoped narrower than the whole repo). The scope-distinction table you'll write in CLAUDE.md exists to make that contrast explicit, so a teammate doesn't accidentally put a team-shared convention in their personal config.

And here's the moment that makes path-scoped rules click: a test file like src/components/Cart/Cart.test.tsx sits under src/components/, so the React rule matches it, and it matches **/*.test.tsx, so the test rule matches it too. The same file picks up two rules at once. Your tests.md file is what makes that cross-cut real.

#### What you'll build

A working CLAUDE.md at the repo root that imports the team's four shared standards modularly, plus two path-scoped rule files (.claude/rules/api.md and .claude/rules/tests.md) with YAML frontmatter paths: globs that activate for the right files. The third rule file (.claude/rules/react.md) is provided as the worked example.

#### Requirements

- The root CLAUDE.md contains at least one @-import directive (a line where @ is immediately followed by the path, e.g. @.claude/standards/frontend.md) referencing a file under .claude/standards/, and every @-import path resolves to an existing file (no dangling references).
- The root CLAUDE.md includes a side-by-side scope-distinction block naming project-level, user-level, and directory-level scope, explicitly stating that user-level settings are NOT shared with teammates via version control, and giving one concrete example of content that belongs at user-level (e.g. preferred commit message style).
- The root CLAUDE.md is under 200 lines (modular, not monolithic).
- The root CLAUDE.md includes a troubleshooting one-liner pointing teammates at the /memory slash command for diagnosing why a CLAUDE.md instruction isn't taking effect.
- .claude/rules/api.md exists with YAML frontmatter declaring paths: ["src/api/**/*"] (or semantically equivalent), plus at least one concrete API convention in the body.
- .claude/rules/tests.md exists with YAML frontmatter declaring paths: ["**/*.test.tsx", "**/*.test.ts"] (or equivalent — the glob must cross-cut both the React and API trees), plus at least one concrete testing convention.
- For a React file at src/components/Cart/Cart.tsx, react.md matches and api.md + tests.md do not.
- For an API file at src/api/orders/handler.ts, api.md matches and react.md + tests.md do not.
- For a test file at src/components/Cart/Cart.test.tsx, both react.md and tests.md match (the cross-cut).

#### Where things live

- Starter code: 01-compose-modular-claude-code-configuration/starter/
- The four standards files under .claude/standards/ are already complete — read frontend.md and api.md to get a feel for the always-loaded layer your import block pulls in.
- .claude/rules/react.md is the worked example for the path-scoped layer.

#### Verify

```bash
pytest -q tests/test_us01_claude_md_hierarchy.py tests/test_us02_path_scoped_rules.py
```

Expected: 13 passed.

#### Troubleshooting

- **paths: src/components/**/* is being parsed wrong.** YAML treats a bare string after paths: as a single value, not a list. Write it as a YAML list — paths: ["src/components/**/*"] — or as a block sequence:

```yaml
paths:
  - "src/components/**/*"
```

The validator gives a clear error when this is wrong; if you see a complaint about the glob pattern, this is where to look.

- **The import renders but doesn't import.** If you wrote [frontend](.claude/standards/frontend.md) you used Markdown-link syntax. The directive form is @.claude/standards/frontend.md (an @ immediately followed by the path — no import keyword) on its own line.
- **/memory says my standards file didn't load.** Check that the @-import line is on its own line (no leading text) and that the path resolves from the repo root.

#### Going further (optional)

- Add a fourth rule file .claude/rules/db.md with paths: ["src/db/**/*"] and one concrete repository-pattern convention. Confirm the validator picks it up.
- Add a directory-level CLAUDE.md somewhere under src/ and run /memory from a file in that directory to see how the three scopes layer.

---

### Solution: Compose Modular Claude Code Configuration

#### Video Transcript

In this video, we're going to set up the shared Claude Code configuration for the whole team's monorepo. The idea is simple. Instead of everyone configuring Claude their own way, we put the team's conventions in version control. They load automatically the moment someone clones the repo. We'll do it in two parts: first, a CLAUDE.md that pulls in our shared standards, and then a couple of rules that switch on depending on which file Claude is editing. It's all in the starter you have with you.

Let's start with CLAUDE.md. Here's our CLAUDE.md file. The first thing we want is a small table that spells out where each setting belongs. Let me drop that in. The row that matters most here is the user-level one. Anything a teammate puts in their own home directory stays on their laptop and never reaches the rest of the team. This little table quietly prevents the most common mistake: putting a team convention somewhere only you can see it.

Next is the part that makes this modular. Instead of one giant file, we keep the real conventions in separate standards and pull them in with imports. Let me add those. One thing to watch here: each import is a bare line on its own. It is not a Markdown link with brackets and parentheses. A link would look great, but it wouldn't actually pull the file in. This is what keeps our entry point short and the real conventions in focused files.

The last piece in here is the troubleshooting note. Let me add it. This one line saves so much time. When a convention isn't loading the way you expect, a teammate just runs `/memory` and sees exactly which files are in play instead of guessing.

Now let's open the first rule, which is the api.md file. This is where the real trick is. The frontmatter at the top has a `paths` and a glob, and that glob is what makes the rule load only when Claude is editing a matching file. Let me fill this in. That one glob at the beginning — here, the src/api directory and everything under it — is the whole trigger. When Claude opens the API handler, this rule loads. When it's working somewhere else, the rule just stays quiet. The body is one of our team's API conventions: always throw an ApiError instead of hand-returning a status shape. The reference has a few more, but one solid convention is all you really need here.

Let's now continue to the second rule, which is the tests.md file, and this is one of my favorites because of its glob. Let me add it. See the double star at the front. That means test files anywhere in the tree, not just in one folder. Here's the nice part: a test file sitting right next to a React component picks up both rules at once — the React rule and this test rule. You couldn't do that by dropping a CLAUDE.md in one folder. That's what makes these path-scoped rules so much more flexible.

Now let's make sure all of this holds together. The starter ships a set of checks for exactly this work, and they run offline. Let me open the terminal and run them. Thirteen checks, all green. They confirm the import paths really resolve, the scope table is there, and each rule's glob is valid. If you run the full validator right now, it'll say the review command and the deploy check are still missing. That's expected, because those are the next two exercises.

Let's step back for a second. In just a few small files, we've given the whole team one shared setup: standards pulled in modularly with imports, and rules that load themselves based on the file in front of you. Next, we'll build the team's review command, so everyone reviews a pull request the same way.

#### Key Takeaways

- Scope is something you declare — the three-row scope-distinction table is what stops a teammate from putting a shared standard in ~/.claude/ where nobody else sees it.
- The @-import directive is the composition mechanism. A bare @path, one per line. It's why the entry point is 48 lines instead of 800.
- The /memory troubleshooting one-liner makes CLAUDE.md self-documenting: the answer to "why isn't this loading?" sits right where someone would look for it.
- Path-scoped rules with cross-cutting globs are what directory-scoped CLAUDE.md files can't express. A test file under src/components/ picks up both react.md and tests.md at once.

#### Step-by-Step Solution

**1. The scope-distinction table.** A three-row table in CLAUDE.md mapping each scope to its path and purpose. The user-level row explicitly says "Not shared via version control" and gives an example like "preferred commit message style." This single block prevents the most common teammate misstep — putting shared team standards in ~/.claude/ where teammates will never see them. This is the modular-composition half of the objective: scope is something you declare, not something you stumble into.

**2. The import block.** Four bare-directive lines under a `## Shared standards` heading:

```
- @.claude/standards/frontend.md
- @.claude/standards/api.md
- @.claude/standards/database.md
- @.claude/standards/testing.md
```

The bullet form is fine — Claude Code parses the @-import directive regardless of the preceding bullet. The important part: each is on its own line, a bare @ immediately followed by the path (no import keyword, no space). This is the composition mechanism the objective names.

**3. The /memory troubleshooting one-liner.** Two sentences under a `## Troubleshooting` heading: "If Claude isn't following a convention you expect, run /memory to see which files actually loaded." You can't reason about configuration scope without a way to inspect what actually loaded.

**4. .claude/rules/api.md.** Frontmatter declares paths: ["src/api/**/*"] and the body holds at least one concrete API convention. The reference uses several (handler signature shape, ApiError-throwing pattern, repository-import boundary, request validation), but one substantive convention satisfies the requirement. This is the path-scoped-rules half of the objective: the rule activates ONLY when Claude edits a file under src/api/.

**5. .claude/rules/tests.md.** Frontmatter declares paths: ["**/*.test.tsx", "**/*.test.ts"]. The cross-cutting `**/` prefix is the moment it clicks: a test file under src/components/ is matched by BOTH react.md (because of src/components/**/*) AND tests.md (because of **/*.test.tsx). The same file picks up two rules. You couldn't express "test files everywhere" with a directory-scoped CLAUDE.md.

End-of-solution check: `pytest -q tests/test_us01_claude_md_hierarchy.py tests/test_us02_path_scoped_rules.py` returns 13 passed. Compare your work to the full solution in 01-compose-modular-claude-code-configuration/solution/.

#### Start Workspace

Workspaces will shut down after 30 minutes of inactivity. Any running processes will be stopped.

Workspaces may take up to 5 minutes to start.

#### Common Mistakes to Avoid (Optional)

- **Putting team-shared standards in ~/.claude/CLAUDE.md by mistake.** Anything there stays on your laptop and never reaches teammates. A team convention lives in ./CLAUDE.md or under .claude/standards/.
- **Forgetting the `**/` prefix on the test glob.** paths: ["*.test.tsx"] only matches test files at the repo root, not the co-located ones spread through the tree. The cross-cutting power of path-scoped rules depends on the `**/`.
- **Citing @-import paths that don't resolve.** The validator catches dangling imports. Verify each path against the actual file before saving.

---

### Project-Scoped Slash Commands

#### Key takeaways

- A slash command is a markdown file at .claude/commands/<name>.md (project-scoped, shared) or ~/.claude/commands/<name>.md (personal, never shared).
- The YAML frontmatter declares behavior: description (what it does), argument-hint (how to pass a target), and allowed-tools (the tools it may use). Anything not on allowed-tools is denied for the duration of the command.
- Granular Bash(git diff:*) allows a read-only git operation without unlocking the full shell. Bash(git diff:*) permits any git diff but denies git commit, git push, and so on. That's how a read-only command stays read-only by construction.
- The body shapes the output: an explicit must-report-vs-skip taxonomy beats "be thorough," two concrete I/O examples anchor the format, and an interview step asks before committing to a verdict when intent is ambiguous.

#### A small worked example

Here's the frontmatter shape for a read-only review command — the boundary layer you'll author in the next exercise. Notice what's deliberately absent.

```yaml
---
description: Run the team's PR review checklist against a pull request or local diff
argument-hint: <pr-number | "HEAD~1..HEAD" | path/to/file>
allowed-tools:
  - Read
  - Grep
  - Glob
  - Bash(git diff:*)
  - Bash(git log:*)
  - Bash(git status:*)
  - Bash(gh pr view:*)
  - Bash(gh pr checks:*)
---
```

There's no Edit, no Write, no NotebookEdit, and no unrestricted Bash. A read-only command stays read-only because the tools that could change anything were never granted.

---

### Exercise: Author the Project-Scoped /review Slash Command

Picking up from Exercise 1: your CLAUDE.md hierarchy and path-scoped rules are in place, so every teammate's session now loads the right conventions automatically. This exercise adds the /review slash command that codifies the team's PR-review checklist — so two teammates running it against the same PR reach the same verdict.

#### The idea in one breath

A project-scoped slash command is a markdown file with YAML frontmatter that restricts tools and shapes behavior. The frontmatter declares description, argument-hint, and a read-only allowed-tools allowlist; the body declares the criteria, examples, and patterns the agent applies when invoked.

Four iterative-refinement levers separate a consistent command from a wildly inconsistent one:

1. **Explicit criteria over vague instructions.** "Be thorough" produces a different review every time. Naming a must-report taxonomy and a skip list pins the output.
2. **Concrete I/O examples.** Two worked examples in the body — one independent finding, one interacting bundle — let the agent see what good output looks like before producing its own. Without examples, even explicit criteria leave too much room.
3. **The interview pattern.** When the author's intent is ambiguous (a refactor PR with no tests, a dependency change with no justification), the agent asks BEFORE committing to a verdict. Without this step it commits to a confidently-wrong "needs test coverage" finding when the behavior was already covered upstream — and the author has to argue against it.
4. **Interacting-vs-independent bundling.** Findings that share a single fix (missing await + missing transaction wrapper on the same function) bundle into ONE detailed message. Findings that don't share a fix (a 404 shape in one handler, a raw SQL call in another) report SEQUENTIALLY as discrete items.

On the granular Bash question — which Bash(...) sub-commands are "safe"? The canonical pattern is Bash(git diff:*), Bash(git log:*), Bash(gh pr view:*) and similar read-only operations. The granular form lets the command run read-only git operations without unlocking the full shell.

#### What you'll build

A .claude/commands/review.md file with read-only allowed-tools frontmatter, an interview-pattern subsection naming concrete ambiguity triggers, an explicit must-report-vs-skip taxonomy, interacting-vs-independent bundling guidance, and two worked I/O examples (one independent, one interacting).

#### Requirements

- Valid YAML frontmatter parseable by the validator.
- Frontmatter declares description (≥10 characters) and argument-hint describing how to pass a target.
- Frontmatter declares allowed-tools containing only read-oriented entries — Read, Grep, Glob, and granular Bash(git diff:*)-style entries. No Edit, Write, NotebookEdit, or unrestricted Bash.
- Body includes an "Interview pattern" subsection telling the reviewer agent to ask clarifying questions BEFORE reporting findings when intent is ambiguous.
- Body includes an explicit must-report-vs-skip taxonomy distinguishing the categories the reviewer always reports (bugs, security, convention violations, breaking changes, migration safety) from the categories it always skips (formatting, naming bikeshed, etc.).
- Body includes interacting-vs-independent bundling guidance with a heuristic for telling them apart.
- Body includes at least 2 concrete input/output examples in the format the command produces.
- The file is project-scoped (.claude/commands/, not ~/.claude/commands/).

#### Where things live

- Starter code: 02-author-project-scoped-review-command/starter/
- The starter skeleton has the intro paragraph, the Phase 4 output format, and the Notes section pre-written. Your TODOs are the frontmatter, Phase 1, Phase 2, Phase 3, and the two examples in ## Examples.

#### Verify

```bash
pytest -q tests/test_us01_claude_md_hierarchy.py tests/test_us02_path_scoped_rules.py tests/test_us03_review_command.py
```

Expected: 21 passed.

#### Troubleshooting

- **Frontmatter fails to load.** Quote any value that contains a colon. `argument-hint: <pr-number | "HEAD~1..HEAD" | path/to/file>` is fine because the < prevents YAML mapping interpretation, but `argument-hint: PR number: required` parses as a nested mapping and breaks. Quote it.
- **Validator says my allowed-tools includes write-capable entries.** Granular Bash(git diff:*) is fine; bare Bash is not. Same for Edit, Write, NotebookEdit. The validator is strict about this on purpose — a "read-only" command with Edit in the allowlist isn't read-only.

#### Going further (optional)

- Add a third example demonstrating a [security] finding (e.g. a raw SQL call with user input). The validator only requires 2 examples; a third with a different severity sharpens the format for the agent.
- Add an Interview transcript snippet inside the Phase 1 subsection showing what the reviewer should say verbatim when triggering the pattern.

---

### Solution: Author the Project-Scoped /review Slash Command

#### Video Transcript

In the last exercise, we set up the team's rules and standards. Now let's give the team a slash command — a review command — that reviews a pull request the same way, no matter who runs it. It all lives in one file, in `.claude/commands/review.md`. Let's build it up piece by piece.

Right at the top of this file is the frontmatter, and the important part here is the list of tools this command is allowed to use. Let me add it. Notice every tool here is read-only. We don't allow Edit or Write, and we don't allow plain Bash either. Instead, we spell out exactly which git commands are okay, like `git diff` and `git log`. The review command can look at everything, but it can never change a file or push anything. It's read-only by design.

Next is the interview pattern. This is the part that stops a confidently wrong review. Let me add it. Instead of guessing the author's intent, the command asks first. Take that third one: a refactor with no test changes. Without this, the review might flag "no test coverage" when the behavior was already covered upstream. It asks a question instead of committing to a wrong verdict.

Now, the review criteria. This is where we get specific. Here I've just added it. You can notice here there's a must-report list and a skip list. The must-report side names real categories, like a handler returning a status shape instead of throwing an ApiError. Similarly, the skip side matters just as much. If the command nitpicks formatting or argues about names, people stop trusting it. Teammates running this on the same PR should land on the same verdict.

Then we have a short rule for how to group the findings. Let me add this. And the heuristic is simple: if fixing one thing changes the code the other thing points at, they are connected — bundle them together. Otherwise, report them separately, so the author can land each fix on its own.

The last piece is the one that really makes reviews consistent: a couple of worked examples. The output format is already in the starter, so let me add the two examples here. The first example shows two unrelated problems in one file, reported separately. We have the second example that shows three problems that share a single fix, bundled into one finding. Showing the command what good output actually looks like is what keeps everyone's reviews looking the same.

We're done building this file, so let's check this. Let me open the terminal and run the tests to check what we've built so far. All 21 tests passed. On top of the last exercise's checks, these new ones confirm the command is read-only, the interview and criteria sections are there, and we have at least two worked examples.

Step back a moment. We just turned "review this PR" from a vague request into a repeatable team workflow — read-only by design, with explicit criteria and real examples. Everyone's review comes out the same shape.

Next, we'll build a deploy-check skill, which runs in a forked sub-agent to keep its noisy output out of your main session.

#### Key Takeaways

- The allowed-tools block keeps the command read-only by construction — ten read-only entries, and no Edit, Write, or bare Bash anywhere.
- The Phase 1 interview pattern is a learned move: asking a clarifying question on ambiguous intent prevents the confidently-wrong review.
- The Phase 2 must-report-vs-skip taxonomy turns "be thorough" into repeatable output two teammates can match.
- The two worked examples are the lever that pins the format. Without them, even explicit criteria leave the agent too much room.

#### Step-by-Step Solution

**1. Frontmatter — granular allowed-tools.** The frontmatter declares description, argument-hint, and an allowed-tools list of ten read-only entries: Read, Grep, Glob, and seven granular Bash(...) forms (git diff:*, git log:*, git show:*, git status:*, gh pr diff:*, gh pr view:*, gh pr checks:*). This demonstrates the tool-restriction half of the objective: a project-scoped command stays read-only by construction. If a future maintainer tries to add Edit, the team's own /review command would catch it.

**2. Phase 1 — interview pattern.** Four concrete triggers: dependency changes (package.json / pyproject.toml diffs), public-API or DB-column shape changes, refactors with no test changes, and multi-surface diffs (API + components + DB together). Each is paired with a verbatim question the reviewer asks. The interview pattern is a learned skill (asking before deciding), not a default. The concrete failure mode — a confidently-wrong review on a covered refactor — is what makes the section land.

**3. Phase 2 — must-report vs. skip taxonomy.** Must-report: bugs, security, convention violations, breaking changes, migration safety, each named with a one-line example pulled from this codebase. Skip: minor formatting, naming bikeshed, untracked-style preferences, TODO-with-ticket. This is the explicit-criteria lever: vague "be thorough" instructions produce wildly varying output; this taxonomy pins it down.

**4. Phase 3 — interacting vs. independent bundling.** One-line heuristic: "if fixing finding A changes the code that finding B references, they are interacting; otherwise they are independent." Interacting findings bundle; independent findings report sequentially.

**5. Two worked examples.** Example 1 is an independent pair (a 404 shape AND a raw-SQL call in the same handler — different fixes, reported separately). Example 2 is an interacting bundle (three issues on refundOrder: missing awaits, no transaction wrapper, wrong ordering of paymentService and DB writes — one fix changes the same three lines, reported as one finding). This is the concrete-examples lever: the agent sees what good output looks like before producing its own.

End-of-solution check: `pytest -q tests/test_us01_claude_md_hierarchy.py tests/test_us02_path_scoped_rules.py tests/test_us03_review_command.py` returns 21 passed. Compare your work to the full solution in 02-author-project-scoped-review-command/solution/.

#### Common Mistakes to Avoid (Optional)

- **Bare Bash in allowed-tools.** A read-only command must use the granular form (Bash(git diff:*)). Bare Bash unlocks the full shell — a command meant for review could then write files, push to remotes, or run migrations.
- **"Be thorough" as a criterion.** Replace any vague instruction with a concrete category and an observable signal: "Flag every API handler that returns { status: 4xx } instead of throwing ApiError."
- **Reporting interacting issues sequentially.** Three findings on the same function, each its own item, makes the author fix them one at a time and probably in the wrong order. Bundle them so the fix lands as a unit.
- **Reporting independent issues in one wall of text.** Five unrelated findings in one message is hard to triage. Sequential reporting lets the author land each fix as its own commit.

---

### Forked Skills with context: fork

#### Key takeaways

- A skill is a markdown file at .claude/skills/<name>/SKILL.md. Unlike CLAUDE.md, which always loads, a skill is on-demand — you invoke it when you need it.
- Frontmatter requires name and description, optionally argument-hint and allowed-tools, plus context: fork for forked skills. Quote any value containing a colon to avoid a YAML nested-mapping error.
- context: fork runs the skill in a forked sub-agent. Verbose intermediate output stays in the fork; only the structured return value reaches the main session. It's the skill-layer analog of the Architect's Playbook Branching Reality pattern (fork_session at the session layer).
- Keep allowed-tools read-only — a pre-deployment check should never write files. Listing only Read, Grep, Glob, and granular Bash(git status:*)-style entries keeps it read-only by construction.
- The skill-vs-CLAUDE.md rubric is what prevents the 600-line monolith: on-demand + forked + task-specific → skill; always-loaded + universal → CLAUDE.md.

#### A small worked example

Here's the frontmatter shape for a forked pre-deployment-check skill, and the small, structured verdict it returns to the main session. The fork is what keeps everything between invocation and verdict out of your conversation.

```yaml
---
name: deploy-check
description: Run read-only pre-deployment validation in a forked sub-agent and report a single pass/fail summary
context: fork
argument-hint: "[target-branch] (defaults to main)"
allowed-tools:
  - Read
  - Grep
  - Glob
  - Bash(git status:*)
  - Bash(git diff:*)
  - Bash(gh pr view:*)
  - Bash(gh pr checks:*)
---
```

```yaml
verdict: pass | fail
checks:
  - name: uncommitted-changes
    status: pass | fail
    detail: <one line or empty>
  - name: migrations
    status: pass | fail
    detail: <one line or empty>
  - name: ci
    status: pass | fail | skipped
    detail: <one line or empty>
```

---

### Exercise: Author the Forked /deploy-check Skill

Picking up from Exercise 2: the team's /review slash command is in place, PR reviews are consistent, and the agent stays read-only. Now you'll add the /deploy-check skill that runs the team's pre-deployment validation in a forked sub-agent — so its verbose output never lands in the calling session.

#### The idea in one breath

A skill is an on-demand, task-specific markdown file at .claude/skills/<name>/SKILL.md. Frontmatter declares name, description, context, optional argument-hint, and allowed-tools. When context: fork is set, the skill runs in a forked sub-agent: only the structured return value reaches the main session, while verbose intermediate output (file enumeration, diff parsing, CI lookups) stays in the fork.

The mental model that's easy to skip is the skill-vs-CLAUDE.md decision rubric. Without a concrete contrast, the default failure mode is dumping everything into CLAUDE.md until it's a 600-line monolith that loads on every session. The rubric is:

- **Skill** — on-demand, forked, task-specific. Use when the workload is verbose, the output has no value once the summary is known, and the workflow is triggered by a specific need (e.g. "right before a deploy").
- **CLAUDE.md** — always-loaded, universal. Use for conventions every session needs to see (e.g. "tests are co-located", "throw ApiError for validation failures").

The context: fork rationale ties to the Architect's Playbook Branching Reality pattern at a higher level: both isolate verbose work so the parent context stays clean. fork_session operates at the session layer; context: fork operates at the skill-invocation layer. The exam guide is the authoritative source for the skill-frontmatter schema; the IDE LSP may lag.

#### What you'll build

A .claude/skills/deploy-check/SKILL.md file with frontmatter declaring name: deploy-check, a description, context: fork, a properly-quoted argument-hint, and a read-only allowed-tools allowlist. The body must include a skill-vs-CLAUDE.md rubric, a context: fork rationale (explicitly naming main-session isolation AND the Branching-Reality analogy), three checks (each with Detect / Pass / Fail), and a personal-customization note.

#### Requirements

- Valid YAML frontmatter parseable by the validator.
- Frontmatter declares name: deploy-check, a description, and context: fork.
- Frontmatter declares allowed-tools containing only read-only entries (no Edit, Write, NotebookEdit, or unrestricted Bash).
- Body declares at least three pre-deployment checks, each naming how to detect the condition, what a pass looks like, and what a fail looks like.
- Body includes a rationale paragraph justifying context: fork that (a) explicitly states the goal is to keep verbose intermediate output OUT OF the main session/conversation, AND (b) notes that context: fork is conceptually analogous to the Architect's Playbook Branching Reality pattern but operates at the skill-invocation layer.
- Body includes a 2-3 line skill-vs-CLAUDE.md decision rubric contrasting on-demand/forked/task-specific against always-loaded/universal.
- Body includes a short personalization note identifying the pattern for a teammate who wants a stricter variant (~/.claude/skills/deploy-check-strict/).

#### Where things live

- Starter code: 03-author-forked-deploy-check-skill/starter/
- The starter has the intro paragraph, the Output Format section, and the "What this skill deliberately does not do" section pre-written. Your TODOs are the frontmatter, the skill-vs-CLAUDE.md rubric, the context: fork rationale, the three checks, and the personalization note.

#### Verify

```bash
pytest -q tests/test_us01_claude_md_hierarchy.py tests/test_us02_path_scoped_rules.py tests/test_us03_review_command.py tests/test_us04_deploy_check_skill.py
ecommerce-team-config .
```

Expected: 28 passed + OK.

#### Troubleshooting

- **IDE LSP warns that context or allowed-tools is not a recognized skill-frontmatter key.** The current Claude Code skill-frontmatter schema in the LSP (2026-05) lists only argument-hint, compatibility, description, disable-model-invocation, license, metadata, name, user-invokable. The exam guide is the authoritative source for context: fork and allowed-tools; the LSP is lagging the product spec. Proceed. If the warning is blocking, a temporary workaround is to nest the fields under metadata — but the canonical exam-correct form is the top-level fields.
- **Frontmatter fails to load with a "nested mapping" error.** YAML treats a colon inside an unquoted value as a nested mapping. `argument-hint: <target-branch>: optional` breaks the file. Quote it: `argument-hint: "[target-branch] (defaults to main)"`.

#### Going further (optional)

- Add a fourth check that fires when the diff exceeds a threshold (e.g. 500 lines without a PR description longer than 200 chars).
- Add a metadata: block recording the version of the deploy check, so the team can track which version produced a given verdict.

---

### Solution: Author the Forked /deploy-check Skill

#### Video Transcript

We've already given the team their rules and a slash review command. Now let's add a skill: a deploy check that runs the team's pre-deploy checks. The special thing about this one is that it runs in a forked sub-agent, so all of its noisy output stays out of your main conversation. It's all in one file, SKILL.md. Let's build it.

Right at the top here is the frontmatter. This is where the magic lives. Let me add it. The key line here is `context: fork`. That's what tells Claude Code to run this skill off to the side in its own sub-agent. Just like our review command, the tools are all read-only — so no Edit, no Write, no plain Bash. This skill can never change a file or deploy anything.

And another small thing: notice the argument-hint here. This is in quotes because its value has a colon in it. If you leave those quotes off, the file quietly breaks.

Next here is a short note on why this is a skill and not just more CLAUDE.md. Let me add this. Here, the rule of thumb is simple. If something is on-demand and it spits out a lot of throwaway output, it's a skill. If it's always-on, universal guidance every session needs, it belongs in CLAUDE.md. This skill is what stops your CLAUDE.md from turning into a 600-line monster.

Then the reason for the fork — so let me add this. A deploy check walks the whole working tree, reads diffs, runs check after check. That's a lot of output, and none of it matters once you know whether to ship. We run it in the fork, and only the final verdict comes back to your main session.

We then have the checks themselves. There are three checks, and for each one we say how to detect it, what passes, and what fails. Let me add them. The three checks here are: is the working tree clean, are the migrations in step with the code, and finally, is CI green on the pull request. Notice when something fails, it reports just enough to act on — like the first few uncommitted files, not a wall of output.

The output format below is already in there: a small verdict block, pass or fail, plus the three checks. That tight block is the only thing that comes back from the fork.

The last piece is a short note on personalizing it. Let me add this. Because this skill is project-scoped, the whole team gets the same checks. But if you want a stricter version just for yourself, you can drop a deploy-check-strict in your own home folder and it won't touch anyone else's setup.

Now that we have built the skill completely, let me run the tests — and this time we'll run the validator too. Let me open the terminal and run the tests and the validator. So, 28 checks pass, and now the validator says OK, which means the core of the team's configuration is complete. There's just one piece left.

Step back a second. We gave the team a deploy check that does the work but stays out of the way: read-only, forked, and it hands back just a verdict. For the last exercise, we'll write a short decision doc on when to use plan mode, when to just execute, and when to send in the Explore sub-agent.

#### Key Takeaways

- context: fork runs the verbose enumeration in a sub-agent, so only the structured verdict block lands in the calling session's history.
- The read-only allowed-tools allowlist makes "this skill never modifies files" true by construction, not by author discipline.
- The skill-vs-CLAUDE.md rubric is what stops the next config decision from defaulting to "just add it to CLAUDE.md" until the entry point sprawls.
- Each of the three checks names Detect / Pass / Fail, so the verdict is unambiguous and the same every run.

#### Step-by-Step Solution

**1. Frontmatter.** Five fields:

```yaml
name: deploy-check
description: Run read-only pre-deployment validation in a forked sub-agent and report a single pass/fail summary back to the main session
context: fork
argument-hint: "[target-branch] (defaults to main)"
allowed-tools:
  - Read
  - Grep
  - Glob
  - Bash(git status:*)
  - Bash(git diff:*)
  - Bash(git log:*)
  - Bash(git rev-parse:*)
  - Bash(git ls-files:*)
  - Bash(gh pr view:*)
  - Bash(gh pr checks:*)
```

argument-hint is quoted because its value contains both a [ and parentheses — quoting is the safe pattern for any value that could carry a colon. allowed-tools is the granular form: read-only git and gh operations are explicitly allowed; Edit, Write, NotebookEdit, and bare Bash are not. This demonstrates the skill-authoring half of the objective.

**2. Skill-vs-CLAUDE.md rubric.** Two contrast rows:

- **Skill** — on-demand, forked, task-specific. You only need it right before a deploy, and the verbose intermediate output (file lists, diff parsing, check traces) has no value once the summary is known.
- **CLAUDE.md** — always-loaded, universal. Conventions every session needs to see (e.g. "tests are co-located", "throw ApiError for validation failures").

Rule of thumb: on-demand / forked / task-specific → skill; always-loaded / universal → CLAUDE.md. This is what prevents the 600-line CLAUDE.md failure mode.

**3. context: fork rationale.** One paragraph naming the main-session-isolation goal: a deploy check walks the working tree, inspects diffs, runs enumeration passes — none of that intermediate output has any value to the calling session once we know whether to ship. By running in a forked sub-agent, only the structured summary returns; the megabytes of file lists and git status output stay in the fork. Then the Branching-Reality analogy: context: fork is the skill-invocation-layer equivalent of the Playbook's session-level fork_session. This is the isolation-rationale half of the objective.

**4. Three checks (each Detect / Pass / Fail).**

- **Uncommitted changes**: `git status --porcelain` returns empty → pass. Any output → fail; list the first 10 paths in the verdict.
- **Migrations up-to-date with code**: glob src/db/migrations/*.sql for the highest sequence; grep for new repository imports in the diff. New repo import without a matching migration → fail; report the orphan reference.
- **CI checks green on the open PR**: `gh pr view --json statusCheckRollup` returns all required checks as SUCCESS → pass. Any FAILURE/CANCELLED/PENDING-on-ready → fail; report the check names.

**5. Personalization note.** A teammate who wants a stricter variant can create ~/.claude/skills/deploy-check-strict/ — say, one that additionally fails when the diff is >500 lines without a long-enough PR description. The personal variant stays on their laptop and never reaches teammates.

End-of-solution check: `pytest -q tests/test_us01_claude_md_hierarchy.py tests/test_us02_path_scoped_rules.py tests/test_us03_review_command.py tests/test_us04_deploy_check_skill.py` returns 28 passed; `ecommerce-team-config .` prints OK. Compare your work to the full solution in 03-author-forked-deploy-check-skill/solution/.

#### Common Mistakes to Avoid (Optional)

- **Citing the Architect's Playbook as the source for context: fork.** The Playbook documents Branching Reality at the session layer (fork_session); the skill-frontmatter context: fork is a real, documented Claude Code feature — a top-level SKILL.md frontmatter field (alongside agent: and allowed-tools) in the official Claude Code skills docs, also summarized in the exam guide. Cite both — Playbook for the pattern analogy, the skills docs for the schema — but don't claim the Playbook documents context: fork directly.
- **Dumping a 600-line CLAUDE.md.** Anything on-demand and verbose belongs in a skill, not in CLAUDE.md. The rubric is what keeps the entry point scannable.
- **Bare Bash in allowed-tools.** Same trap as the /review command — a read-only skill must use the granular form.
- **Unquoted argument-hint containing a colon.** YAML interprets it as a nested mapping and breaks the file. Quote anything with a colon in the value.

---

### Plan Mode and the Explore Sub-Agent

#### Key takeaways

- **Plan mode** investigates and proposes before changing anything. Use it for large-scale, multi-file, or architecturally-debatable changes. Its value is preventing costly rework.
- **Direct execution** edits immediately. Use it for simple, well-scoped changes — the bar is that you already know what the diff looks like before invoking Claude.
- **The Explore sub-agent** isolates verbose discovery ("where is this called?"). Only a structured summary returns; the file enumeration stays in the sub-agent. The scratchpad pattern writes findings to a file (e.g. tmp/refund-callsites.md) so the inventory survives the session.
- **The combined workflow** uses plan mode for the discovery part (where you don't yet know the scope) and direct execution for the mechanical part (once the scope is known) — like the findById → getById rename.
- The framing comes from the Knight-Webb anchor talk, "SWE Is Becoming Plan and Review", cited via the Module 8 curriculum doc's anchor-talks table — NOT the Architect's Playbook, which has zero plan-mode content.

#### A small worked example

Here's the skeleton of the decision doc you'll author in the next exercise. Notice the citation lives right at the top — and notice where it's sourced from.

```markdown
# Plan mode vs. direct execution — team decision guide

> Anchor talk: Knight-Webb, "SWE Is Becoming Plan and Review."
> Cited in the Module 8 curriculum doc's anchor-talks table as the framing
> for this decision. (Not in the Architect's Playbook — it has no
> plan-mode content.)

## 1. Plan mode — <multi-file restructuring example>
## 2. Direct execution — <one-function example>
## 3. Explore sub-agent — <discovery example + scratchpad pattern>
## 4. Combined workflow — <investigate-then-mechanical example>
```

---

### Exercise: Document the Plan-Mode vs Direct-Execution vs Explore Decision Framework

Picking up from Exercise 3: the team's /deploy-check skill is in place, pre-deployment validation runs in a forked sub-agent, and you get a clean verdict back. The last piece is a decision doc that tells teammates when to use plan mode, direct execution, the Explore sub-agent, or the combined workflow on the kinds of tasks they hit every day.

#### The idea in one breath

Each mode is for a shape of problem, not a size. Plan mode prevents costly rework on large-scale, multi-file, or architecturally-debatable changes by investigating and proposing before editing. Direct execution is right when you can describe the change in one sentence and predict the diff. The Explore sub-agent isolates verbose discovery output — it returns a structured summary while the file enumeration stays in the sub-agent — and uses the scratchpad pattern so the inventory survives the main session's context window. The combined workflow uses plan mode for the discovery part of a task (where you don't yet know the full scope) and direct execution for the mechanical part once the scope is clear.

The mental model that's hard to internalize: the combined workflow is the most subtle of the four. It's tempting to see plan mode and direct execution as binary and miss that the right move for a rename like ordersRepo.findById → getById is plan mode to find the call sites (catching any dynamic references grep would miss), then direct execution to apply the rename now that the list is known. That rename is the anchor example for the combined-workflow lever.

One citation note, and it's load-bearing. The Knight-Webb anchor talk, "SWE Is Becoming Plan and Review", frames the decision — and it lives in the Module 8 curriculum doc's anchor-talks table, NOT in the Architect's Playbook. The Playbook contains zero plan-mode content. Citing the Playbook for plan mode would be a fabrication the validator (and a careful reviewer) would catch.

#### What you'll build

A docs/plan-mode-vs-direct-execution.md decision doc with a Knight-Webb citation, four worked examples (plan mode / direct execution / Explore sub-agent / combined workflow), and a quick-reference table.

#### Requirements

- File exists at docs/plan-mode-vs-direct-execution.md.
- Includes a citation of the Knight-Webb "SWE Is Becoming Plan and Review" anchor talk, sourced via the Module 8 curriculum doc's anchor-talks table (NOT the Architect's Playbook).
- Includes a "plan mode" example: a restructuring task touching at least 3 files (e.g. extracting a shared cart-state hook used by Cart.tsx, Checkout.tsx, and MiniCart.tsx) with reasoning mapped to Task 3.4 knowledge ("large-scale changes, multiple valid approaches, architectural decisions, multi-file modifications") and explicitly citing "prevent costly rework" (or equivalent) as the value of planning before committing.
- Includes a "direct execution" example: a well-scoped change targeting one function (e.g. adding a min: 0 validation to one quantity field in src/api/orders/handler.ts) with reasoning mapped to Task 3.4 knowledge ("simple, well-scoped changes").
- Includes an "Explore subagent" example: a discovery task (e.g. "find every place we call processRefund") with reasoning mapped to Task 3.4 knowledge ("isolating verbose discovery output and returning summaries to preserve main conversation context"). Must also reference the scratchpad pattern — the discovery agent writes findings to a scratchpad file so they survive the main session's context window.
- Includes a "combined workflow" example demonstrating plan mode for investigation followed by direct execution for implementation on a single task (e.g. plan a small repository-pattern rename, then execute it directly).
- Every backtick-wrapped file path in the doc must resolve to a file that exists in the scaffold (no fabricated references).

#### Where things live

- Starter code: 04-plan-mode-and-explore-decision-doc/starter/
- The starter has the intro paragraph, the four section dividers, and the Quick Reference table pre-written. Your TODOs are the Knight-Webb citation and the four worked examples.
- The Module 8 curriculum doc's anchor-talks table is the authoritative source for the Knight-Webb citation.

#### Verify

```bash
pytest -q && ecommerce-team-config .
```

Expected: 35 passed + OK.

#### Troubleshooting

- **Validator says my doc cites a file path that doesn't exist.** Backtick form (`src/hooks/`) requires the file to exist in the scaffold. For hypothetical or future-state paths, use prose form (no backticks): "into a new file under src/hooks/."

#### Going further (optional)

- Add a fifth example showing the wrong choice for each shape (e.g. plan-moding a one-line fix, direct-executing a multi-file refactor) and what specifically went wrong.
- Add a section linking the four shapes to the team's /review and /deploy-check workflows, so a teammate can map "I'm about to deploy" → "I'm about to review" → "what mode am I in?" automatically.

---

### Solution: Document the Plan-Mode vs Direct-Execution vs Explore Decision Framework

#### Video Transcript

We've already built the team's rules, the review command, and the deploy-check skill. For this last piece, we're not writing config at all. We're writing a short decision doc, and it answers a question every developer hits: when should I use plan mode, when should I just let Claude execute, and when should I send in the Explore sub-agent? It lives in the docs folder, in the plan-mode-vs-direct-execution.md file. Let's fill this in.

Near the top, there is a citation for the talk that frames this whole idea. Let me add this. One thing to get right here: this talk lives in the Module 8 curriculum, not in the Architect's Playbook. The Playbook has nothing on plan mode. Citing it would just be wrong.

The first example here is when plan mode really earns its keep. Let me add this. Here, let's say we want to pull a shared useCart hook out of three components that all duplicate the same logic. Three files change, and there are real design choices — like what shape the hook's API should be — so we plan first and avoid having to redo it later. Notice the hooks folder here is in plain words, not backticks, because that file doesn't exist yet.

The second example is just the opposite case. Let me add this. Here, we're just adding a min check to one function, so a client can't send a negative quantity. One function, one rule, no design debate. The bar is simple: if you can describe the change in one sentence and already picture the diff, then skip planning and just do it.

The third is when you need an inventory, not a fix. Let me add this. Here, let's say Finance asks where we call processRefund. Finding the answer means opening a lot of files and reading around each one, and none of that clutter is worth keeping in your main session. We send in the Explore sub-agent and it comes back with just the list. It even writes its notes to a scratchpad file, so the inventory survives for the next question.

And we then have the fourth, that shows the two modes working together. Let me add this. Here, let's say we want to rename a database function, but we don't know yet every place it's called or whether any of them are dynamic. Plan mode investigates first and proposes the full set of changes. We approve it, and then direct execution makes the mechanical rename and runs the tests. Plan to find the scope, then execute to do the work.

Let's run the full check now, because this is the last piece, and we can run all the tests and the validator. All 35 checks have passed and the validator says OK. That means the whole team configuration is now complete and matches the reference.

Let's take a step back and look at the whole thing. The team now has one shared setup: standards and rules that load on their own, a review command everyone runs the same way, a forked deploy check that stays out of the way, and a decision doc for how to approach a task.

That's the module. You've built the kind of configuration a senior engineer would normally spend a week assembling. Nice work.

#### Key Takeaways

- Naming the four shapes is what lets the team converge — a junior engineer recognizes "multi-file with design debate" as plan mode instead of guessing; a senior stops wasting time planning a one-line fix.
- The Knight-Webb citation is sourced from the Module 8 curriculum's anchor-talks table, not the Architect's Playbook. Source attribution is part of getting it right.
- The Explore sub-agent and plan mode solve different problems — isolate-verbose-discovery vs. propose-before-edit. The scratchpad pattern is what makes a discovery survive the session.
- The combined workflow is the closer: plan to investigate, direct-execute to apply. The modes compose for real tasks, not toy ones.

#### Step-by-Step Solution

**1. Knight-Webb citation.** A short blockquote near the top: "Anchor talk: Knight-Webb, 'SWE Is Becoming Plan and Review.' Cited in the Module 8 curriculum's anchor-talks table as the framing for this decision." The source attribution matters — this talk lives in the curriculum doc's anchor-talks table, NOT in the Architect's Playbook. This demonstrates the framing half of the objective: plan mode isn't a generic technique, it's a decision framework with a named anchor.

**2. Section 1 — plan mode.** Three components currently duplicate the cart-state pattern: src/components/Cart/Cart.tsx, src/components/Checkout/Checkout.tsx, src/components/MiniCart/MiniCart.tsx. The example walks through what the agent reads and how it proposes one hook shape with justification. The "prevent costly rework" phrasing is explicit: if you direct-executed and the chosen API didn't suit MiniCart's lighter needs, you'd refactor twice. This is the plan-mode half of the objective.

**3. Section 2 — direct execution.** One function (handle in src/api/orders/handler.ts) gets a min: 0 validation. The reasoning maps to "simple, well-scoped changes." The bar at the end: "I already know what the diff looks like before invoking Claude. If you can describe the change in one sentence and predict the patch, skip planning." This is the direct-execution half of the objective.

**4. Section 3 — Explore sub-agent.** Finance asks where the codebase initiates a refund ahead of a payment-provider migration. The naive answer (grep -R processRefund src/ in the main session) works, but the exploration around the answer — file opens, surrounding-context reads, test-file checks — has no value once the inventory is in hand and crowds the context window. The Explore sub-agent isolates that verbose discovery and returns a structured summary. The scratchpad pattern is named explicitly: the agent writes findings to tmp/refund-callsites.md so the inventory survives the main session's context window. This is the Explore-isolation half of the objective.

**5. Section 4 — combined workflow.** Rename ordersRepo.findById → ordersRepo.getById in src/db/orders.ts. Plan mode answers the investigation question ("are any of the call sites dynamic?"). Once the plan returns "4 files, all static," approve and direct-execute the rename. The three-step flow (plan → approve → execute) is what makes the combined workflow concrete. This closes the loop — the modes compose for real tasks.

End-of-solution check: `pytest -q` returns 35 passed; `ecommerce-team-config .` prints OK. Compare your work to the full solution in 04-plan-mode-and-explore-decision-doc/solution/ — this is also the complete project module reference state.

#### Common Mistakes to Avoid (Optional)

- **Citing the Architect's Playbook as the source for the Knight-Webb anchor talk.** The talk lives in the Module 8 curriculum doc's anchor-talks table. The Playbook contains zero plan-mode content; citing it for plan-mode framing would be a fabrication.
- **Putting hypothetical file paths in backticks.** Backtick form (`src/hooks/`) requires the file to exist in the scaffold. For paths that don't yet exist — the extraction target of a plan-mode example, say — use prose form ("into a new file under src/hooks/") so the validator doesn't flag a dangling reference.
- **Treating combined workflow as "plan mode for big tasks, direct execution for small tasks."** That misses the point. Combined workflow is for tasks where the investigation needs plan mode (you don't know the full scope yet) and the execution doesn't (once you know it, the edit is mechanical). The findById → getById rename is the canonical anchor.
- **Conflating the Explore sub-agent with plan mode.** They solve different problems — propose-before-edit vs. isolate-verbose-discovery. A task can need one, the other, both (combined workflow), or neither (direct execution).

---

### Configuration Foundations Review

In this lesson, we learned how to:

- Compose modular Claude Code configuration for a team monorepo — a CLAUDE.md hierarchy with @-imported standards and path-scoped .claude/rules/ files whose globs can cross-cut directory trees
- Author a project-scoped slash command with read-only allowed-tools and the four iterative-refinement levers — explicit criteria, worked I/O examples, an interview pattern, and interacting-vs-independent bundling
- Author a forked skill with context: fork and read-only allowed-tools so verbose pre-deployment output stays out of the main session
- Document a decision framework for plan mode, direct execution, and the Explore sub-agent, choosing the mode by the shape of the task and citing sources correctly

You now have a version-controlled configuration the whole team picks up on clone, and a clear sense of why each piece — the hierarchy, the command, the forked skill, the decision doc — lives where it does.

---

## LESSON 15: Building Multi-Shift Quality Monitoring with Layer 3 Claude Orchestration

#### Video Transcript

Hi. Imagine you're wiring Claude into a long-running operational loop. A plant runs around the clock, or a fraud batch runs every hour, or a digest goes out every morning. The tricky part is every Claude session is short-lived, but the work isn't. You can't replay the whole history each time and stay in budget. You can't trust the model to just remember things between the runs.

In this project, we build an orchestration that wakes up on a schedule, looks at only what changed since last time, and survives a crash without losing its work.

Let me show you a single shift running. Here's one 8-hour shift. I'll run it against a recorded Claude response, so it's fast and repeatable. And that's the whole shift: two log lines and a summary. It pulled only the defects newer than the cutoff out of a SQL warm tier, made one Claude call, and finished in under a second.

Now let me open the state it just wrote. Here's one of the things I really want you to notice. This entire hot state is under 5 kilobytes. It isn't the full history. It's just what the next shift reads: a short summary, a few active alerts, and the threshold statuses, two of which are in alarm. And it's written atomically. If the process crashed mid-write, this file would never end up half-written.

This has also appended one line to a shift-wide scratchpad. Let me open this. The findings survive from one session to the next, even though the session itself is gone.

And you'll build this across four exercises: the tiered state, the invocation pipeline, crash recovery with a manifest, and a fork workflow for chasing competing hypotheses. The whole thing is covered by 33 tests. By the end, this orchestration is going to be yours, ready to drop onto any shift-shaped workload your team runs. Let's get started.

### Why This Matters at Work

If you wire Claude into a long-lived operational loop, you'll keep hitting the same wall: every session is ephemeral, but the business problem isn't. A 24/7 plant produces defects all day. A fraud-batch pipeline runs every hour. A customer-success digest goes out at 6 a.m. You can't show the model the full history every time and stay within budget, and you can't trust the model to "remember" anything between calls.

This project is the template you reach for when you need a Claude orchestration that wakes up on a schedule, looks at only what changed since last time, and survives a mid-run crash without losing the work it had already done. By the end you'll own a working Layer 3 orchestration you can transplant to any shift-shaped workload your team runs.

Heads up — this is a hands-on, code-first project, and the most code-heavy in the course. It's a real step up from the concept lessons: you'll read and write Python built on Pydantic models and SQLite, with atomic writes and crash recovery, each step verified by a pytest suite. Every step ships a starter/ with TODO blocks and a solution/ to check against, and the tests run offline. Plenty of terms here may be new — go a step at a time and lean on the comments in the starter files.

### See the Finished Project in Action

The short video above shows the finished orchestration running an 8-hour shift end-to-end against a recorded Claude response, so you can see the inputs, the single Claude call, and the printed shift summary before you start building.

### What You'll Build

A four-file orchestration package (shift_monitor) that runs one Claude session every 8 hours against a manufacturing defect stream. Each session reads a kilobyte-sized hot state plus a SQL-filtered slice of new defects, makes exactly one Claude call, writes the updated hot state atomically, and appends a one-line entry to a shift-wide scratchpad. The same package exposes a fork-and-scratchpad workflow so a quality investigator can chase competing hypotheses about a defect cluster from the same baseline state, with no chance of cross-contamination.

### What You'll Learn to Do

By the end of this project module, you'll be able to:

- Design a tiered hot/warm/cold state layout for ephemeral Claude sessions, with atomic disk writes for the hot tier and an indexed SQL warm tier.
- Push filtering, counting, and dedup work into Python and SQL so the model is left with only judgment, and shape each invocation (thin, rich, or resumed) to match the task.
- Implement crash recovery via an incremental fsync'd manifest, and decide between resuming a session and starting fresh with an injected summary based on staleness.
- Use fork_session-style state-file isolation to explore competing hypotheses from a shared baseline, and persist findings across context boundaries via per-fork scratchpads with a non-destructive merge.

### How the Project Unfolds

Each exercise picks up where the previous one left off. By the end of Exercise 4, you have the full working project.

| # | Exercise | Sub-component you add |
|---|----------|----------------------|
| 1 | Tiered State Foundation | Hot state (HotState + atomic write), warm SQLite tier (WarmStore with an indexed defects_since query), cold monthly Markdown rollup |
| 2 | Push-Work-Down Invocation Pipeline | Three invocation shapes (thin / rich / resumed) and the run_shift loop: one Claude call, atomic state write, one scratchpad entry |
| 3 | Crash Recovery with an Incremental Manifest | Manifest.append_step (binary append + fsync), Manifest.load, and the recovery.decide resume-vs-fresh rule |
| 4 | Fork State for Hypothesis Exploration | fork.fork_for_hypothesis (state-file copy into a namespaced dir) and fork.merge_findings (non-destructive scratchpad merge) |

### What You'll Have at the End

- A shift_monitor Python package that runs one Claude shift end-to-end via `shift-monitor run-shift --shift <ID>`, with the full project's 33 tests passing.
- A data/hot_state.json artifact that stays under 5 KB and is updated atomically.
- A pattern you can lift into other Layer 3 orchestrations: tiered state, SQL pre-filter, single-shot invocation shapes, fsync'd manifest, fork-for-hypothesis.

### Resources

- Exercise 1 starter: 01-tiered-state/starter/
- PRD and acceptance criteria for every exercise: spec/PRD.md
- Claude SDK reference (used by client.AnthropicClaudeClient): https://platform.claude.com/

---

### Tiered State for Ephemeral Sessions

Let's watch how a single Claude session keeps a "memory" of prior shifts without ever growing the prompt. A tiny hot state file gets read on every call, a SQLite warm tier is queried for recent items only, and a cold-tier Markdown rollup sits unread until someone actually needs it. By the end, you'll know which tier to reach for when, and why each one has the storage shape it has.

#### Key Steps

- **Hot tier is for every-call data.** It's a single JSON file (data/hot_state.json) under 5 KB. Each shift reads it whole. The fields are typed by a Pydantic model so a malformed file fails loudly, not silently.
- **Atomic writes mean two-phase, not one.** Write the new bytes into a tempfile in the same directory, fsync the file descriptor, then os.replace the tempfile over the target. The rename is the atomic step. os.rename would work on Linux and macOS, but os.replace is the cross-platform call that also overwrites an existing destination on Windows.
- **Warm tier is for filtered queries.** SQLite with a defects table plus a (shift, ts) index. The query you care about is `SELECT * FROM defects WHERE ts > ? ORDER BY ts DESC LIMIT ?`. EXPLAIN QUERY PLAN confirms the index is used.
- **Cold tier is for occasional rollups.** Monthly Markdown summaries written from SQL counts. Nothing reads them on the hot path; they exist for the rare lookback.
- **The size budget on hot state is doing work.** A 5_120-byte ceiling forces you to filter at the warm tier instead of letting hot state grow into a history dump.

#### Why It Works

The reason this pattern survives a long-running orchestration is that each tier matches its access shape. Hot is small and read every call, so it lives in memory-sized JSON. Warm is queried with a filter, so it lives in indexed SQL. Cold is read once in a blue moon, so it lives as plain Markdown a human can scan. The model never sees the warm or cold tiers directly. It only ever sees hot state plus whatever the warm tier filtered down to.

The atomic-write step is what makes the hot tier safe to share between shifts. A crash one nanosecond after os.replace leaves you with either the old hot state or the new one, never a half-written file. That's the property you want when the next shift might wake up at any moment.

#### Reference code

The demo uses these three files from the reference repo:

```python
# shift_monitor/state.py
class HotState(BaseModel):
    model_config = ConfigDict(frozen=True)
    recent_defect_hashes: list[str] = Field(max_length=MAX_RECENT_HASHES)
    current_shift_summary: str
    active_alerts: list[str]
    threshold_statuses: dict[str, str]

    def write_atomic(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        payload = self.to_json_bytes()
        if len(payload) > HOT_STATE_BYTE_BUDGET:
            raise ValueError(f"hot state {len(payload)} bytes exceeds {HOT_STATE_BYTE_BUDGET}-byte budget")
        with tempfile.NamedTemporaryFile(mode="wb", dir=path.parent, delete=False,
                                          prefix=".hot_state.", suffix=".tmp") as tmp:
            tmp.write(payload)
            tmp.flush()
            os.fsync(tmp.fileno())
            tmp_path = Path(tmp.name)
        os.replace(tmp_path, path)
```

The full warm-tier and cold-tier code lives in 01-tiered-state/solution/shift_monitor/warm.py and cold.py.

#### Related Resources

- Pydantic v2 field constraints reference. Use this when you decide what types and constraints to put on HotState's fields.
- SQLite EXPLAIN QUERY PLAN docs. Read this before you write the index check in warm.explain_defects_since.

---

### Exercise: Tiered State Foundation

Picking up from the bootstrap scaffold: you have the package skeleton, the fixtures, the Pydantic and SQLite imports wired up, and a test suite waiting. This exercise gets the three storage tiers in place so every shift session can stay small.

#### What You're Learning Here

Every Claude session is a fresh process with no memory of prior calls, so continuity has to live on disk. But the disk layout you pick is what decides whether the model gets useful context or drowns in history. Match each tier to its access pattern:

- Kilobyte-sized hot state read on every call,
- an indexed warm tier queried by filter,
- occasional cold rollups read by humans.

The hot tier also has to be durable. A crashed write must leave you with the old file or the new one, never half of each. That's the job of an atomic write: write to a tempfile, fsync, then os.replace (not os.rename) into place.

The preceding Demo Tiered State for Ephemeral Sessions page walks through the mechanics in isolation; come back to that if you want to see the three tiers laid out side by side before you build them.

#### Now Apply It to the shift_monitor Storage Layer

Northridge Plant 3 runs three shifts a day, all year. A sub-agent already writes per-shift defect reports into a SQLite warm tier; your job is to give the orchestration the three storage tiers it needs so every 8-hour Claude session can read a small hot state plus a SQL-filtered slice of new defects, instead of the full defect history.

#### What You'll Build

The three storage modules of the shift_monitor package:

- **state.py** (the HotState Pydantic model with atomic write),
- **warm.py** (the WarmStore SQLite wrapper with an indexed defects_since query),
- **cold.py** (the monthly Markdown rollup).

When you're done, the 9 test_us01_* tests should pass.

#### Requirements

- HotState is a Pydantic model with exactly four fields: recent_defect_hashes: list[str] (capped at 20 items), current_shift_summary: str, active_alerts: list[str], threshold_statuses: dict[str, str].
- HotState.to_json_bytes() returns UTF-8 JSON bytes for the fixture under 5_120 bytes; HotState.from_json_bytes() round-trips.
- HotState.write_atomic(path) writes durably: tempfile in the same directory → fsync → os.replace. It raises ValueError if the serialized payload exceeds HOT_STATE_BYTE_BUDGET.
- WarmStore.initialize() creates the defects table with columns (id TEXT PK, ts TEXT, shift TEXT, component TEXT, severity TEXT, description TEXT) and a named index idx_defects_shift_ts on (shift, ts).
- WarmStore.defects_since(ts, limit=50) runs `SELECT ... WHERE ts > ? ORDER BY ts DESC LIMIT ?` and returns dict rows. No Python-side filtering.
- WarmStore.explain_defects_since(...) returns the EXPLAIN QUERY PLAN row tuples for that same query, so a test can scan the detail column for the index name.
- ColdStore.write_monthly_summary(year, month) writes cold_dir/<YYYY-MM>.md with a `# YYYY-MM` heading, a `Total defects: N` line, and a `## Top components` section listing the top three components for that month. An empty month still produces a valid file with Total defects: 0.

#### How This Exercises Tiered State Design

Each requirement above pins one storage decision: the field shape of hot state, the byte budget that forces filtering, the index that makes the warm query cheap, the atomic-write contract that keeps state safe across crashes, and the cold-tier format that stays human-readable. Together they are the data layer's part of the LO.

#### Resources

- Starter code: 01-tiered-state/starter/
- Sub-agent-generated defect fixture: fixtures/defects.json (40 rows, used by tests)
- Pydantic v2 fields reference
- SQLite EXPLAIN QUERY PLAN docs

#### Verify

```bash
.venv/bin/pytest tests/test_us01_tiered_state.py -v
```

Goal: 9 passed.

#### Troubleshooting

- **test_defects_since_uses_index_and_does_not_load_full_table fails with the index name not found.** EXPLAIN QUERY PLAN returns rows shaped (id, parent, notused, detail). The index name shows up in the detail column (the last one), not in row[0]. The test joins the detail column across all returned rows and scans for idx_defects_shift_ts. Make sure your explain_defects_since returns the raw tuples, not just the first column, and that your CREATE INDEX statement uses exactly that index name.
- **test_hotstate_rejects_more_than_20_hashes passes when you didn't write the constraint.** Pydantic v1 used max_items on list fields. In Pydantic v2 that argument was renamed to max_length and the old key is silently ignored, so the constraint appears to be there but never fires. If your test is passing without you having written the constraint, double-check this rename.
- **test_hotstate_atomic_write works locally but you can't reproduce it on Windows.** Use os.replace, not os.rename. They behave the same on POSIX, but os.rename raises FileExistsError on Windows when the destination already exists, which defeats the whole point of an atomic write.

#### Stretch Challenges (Optional)

- Add a second index on ts alone and re-run EXPLAIN QUERY PLAN. SQLite picks the smaller index when the query doesn't filter by shift. Try defects_since with and without the second index and see what changes.
- Write a property test that generates random HotState instances and asserts every serialised payload is under 5_120 bytes. Use the failing cases to refine the model.

---

### Solution: Tiered State Foundation

#### Video Transcript

In this video, we are laying the foundation for an orchestration that wakes up every shift and has to remember things between runs. The trick is to use the three tiers of state: a tiny hot state that fits in every prompt, a warm SQL tier we can filter quickly, and a cold tier of monthly summaries for the archive. We'll build them in that order, starting with the hot state in state.py.

The hot state is a small typed model. Its whole job is to fit inside every prompt, so a later shift can trust what the last one wrote. Let me fill in the fields and the round trip — and one detail that bites people. The cap on that hash list is `max_length`. In older Pydantic, it was `max_items`, and that name is now silently ignored, so the cap just wouldn't fire. The rest is a clean round trip: `to_json_bytes` and `from_json_bytes`.

Now the important method, which is `write_atomic`. This is what makes the hot state survive a crash. Let me add this. First, there is a budget check. If the state is over about five kilobytes, we raise, instead of quietly writing something too big. That budget is what forces us to pre-filter in SQL instead of dumping everything into the prompt.

Then we have the write itself. Write to a temp file in the same folder, flush it, and force the OS buffers so the bytes really reach the disk. And then `os.replace` swaps it in in one atomic step. A crash leaves either the old file or the new one, never a half-written mess.

Notice we use `os.replace` here and not `os.rename`. This is on purpose. On Windows, a plain rename refuses to run when the target file already exists, which is exactly our situation here. `os.replace` does the swap cleanly on every platform.

Now, let's open the warm tier, warm.py. Here we have a SQLite table of defects. First, the schema — let me add it. Notice here, we give the index a name. The name matters because a test actually checks that the query planner uses it.

Now, let me fill in the methods that use this table. The one that we really need to pay attention to is `defects_since`. It pulls only the defects newer than a timestamp, newest first, right there in SQL. There's no loading the whole table into Python and filtering it there. That SQL filter is what keeps the next exercise's prompt cheap.

Then we have the last tier, which is the cold one. I'll open cold.py, and this just writes a plain Markdown summary for a whole month from the warm tier. Let me add this. This one pulls the month's total and the top components, and it writes a readable file — and even an empty month still gets a valid file with "Total defects: 0", instead of being skipped.

That's everything with the code, so let's check this now. The starter code has already shipped the tests for this tier, and they all run offline. Here I run them. All nine checks have come out green. This confirms the hot state caps its hash list and writes under the budget, the warm tier really uses its index, and the cold summary renders for both an empty month and a busy one.

Let's step back and review what we've done in this video. We picked the right shape for each access pattern: a tiny hot file read on every call, an indexed table we filter in SQL, and a readable rollup for the archive. And the hot tier is durable, so every later shift can just trust it.

Next, we'll wire these tiers into the invocation pipeline, where one shift makes exactly one Claude call.

#### Step-by-Step Solution

The hot state's job is to fit inside every prompt. That's why HotState is a Pydantic v2 model with a frozen model_config and explicit field types: a malformed file fails at parse time, and the typed shape is what lets every shift trust the prior shift's output. The max_length=MAX_RECENT_HASHES on recent_defect_hashes is the v2 spelling of the cap. The v1 keyword max_items was renamed and is ignored, which is why some references-online versions silently accept a 30-item list.

```python
class HotState(BaseModel):
    model_config = ConfigDict(frozen=True)
    recent_defect_hashes: list[str] = Field(max_length=MAX_RECENT_HASHES)
    current_shift_summary: str
    active_alerts: list[str]
    threshold_statuses: dict[str, str]
```

write_atomic is the durability lever. It writes to a NamedTemporaryFile in the same directory as the target (so the rename is on one filesystem, not across two), then tmp.flush() + os.fsync(tmp.fileno()) pushes the bytes through the kernel buffer to disk, then os.replace(tmp_path, path) swaps the new file in atomically. A crash one nanosecond after os.replace leaves you with the new file fully on disk; a crash one nanosecond before it leaves you with the old file untouched.

```python
def write_atomic(self, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = self.to_json_bytes()
    if len(payload) > HOT_STATE_BYTE_BUDGET:
        raise ValueError(f"hot state {len(payload)} bytes exceeds {HOT_STATE_BYTE_BUDGET}-byte budget")
    with tempfile.NamedTemporaryFile(mode="wb", dir=path.parent, delete=False,
                                      prefix=".hot_state.", suffix=".tmp") as tmp:
        tmp.write(payload)
        tmp.flush()
        os.fsync(tmp.fileno())
        tmp_path = Path(tmp.name)
    os.replace(tmp_path, path)
```

In warm.py, SCHEMA_SQL creates the table and a named index on (shift, ts). The name matters because the test reads EXPLAIN QUERY PLAN's output and checks the detail string for idx_defects_shift_ts. defects_since is a parameterised SQL filter that returns dict rows in newest-first order, capped by limit. There is no Python-side filtering, and that constraint is what makes the next exercise's pipeline cheap.

```python
def defects_since(self, since_ts: str, limit: int = 50) -> list[dict[str, Any]]:
    with self._connect() as conn:
        cur = conn.execute(
            "SELECT * FROM defects WHERE ts > ? ORDER BY ts DESC LIMIT ?",
            (since_ts, limit),
        )
        return [dict(r) for r in cur.fetchall()]
```

cold.py writes a Markdown rollup from two warm-tier helpers (count_for_month, top_components_for_month) and handles the empty-month case by emitting a valid file with Total defects: 0 rather than skipping it. Cold tier reads are rare; the format is human-readable on purpose.

Compare your work to the full solution in 01-tiered-state/solution/.

#### How the Solution Demonstrates Tiered State Design

What you proved here is that you can pick the right storage shape for each access pattern: a 5 KB hot file read on every call, an indexed SQL table queried by filter, a human-readable Markdown rollup written for occasional review. You also proved you can make the hot tier durable across crashes, which is the property that lets every subsequent exercise read prior state without checking whether it's valid. This is the same pattern you'd reach for in any Layer 3 orchestration: on-call shift digests, fraud-batch summaries, customer-success morning reports. The technology changes; the tiered shape does not.

#### Common Mistakes to Avoid (Optional)

- **Using max_items for the hash cap on Pydantic v2.** The argument was renamed to max_length. The old key is silently ignored, so the field accepts arbitrary list sizes and the test that should have failed quietly passes.
- **Calling os.rename instead of os.replace.** On Linux and macOS the two are interchangeable for this use case. On Windows, os.rename raises FileExistsError when the destination already exists, which is exactly the case an atomic write is designed for. os.replace is the cross-platform call.
- **Reading EXPLAIN QUERY PLAN output by column index.** Its rows are (id, parent, notused, detail). The index name lives in the detail column, not row[0]. A code path that reads only the first column passes a "schema not empty" check but never confirms the planner actually used the index.
- **Loading the whole defects table into Python to filter by timestamp.** The whole point of the warm tier is that the filter runs in SQL. The next exercise's tests will catch this, but it's worth getting right here.

---

### Push Work Down the Stack

Let's look at why filtering, counting, and deduplication belong in code (not in the model) and how to shape a Claude invocation so the model only ever gets the work it actually needs to do. By the end you'll know when to reach for a thin, rich, or resumed prompt shape.

#### Key Steps

- **The model is the most expensive call in your loop.** Filtering, counting, dedup, and time math are cheap in code and unreliable in the model. Move them to the warm tier (SQL) or to a Python helper before you build the prompt.
- **gather_new_defects is a pass-through to SQL.** It does not re-filter in Python. The test for this exercise reads the function's source with AST and rejects any if / filter / comprehension that drops rows.
- **The rich shape is for fresh shifts.** It carries hot state + new defects + a trailing instruction asking for Summary / Findings / Recommended actions / Updated hot state JSON. The hot state lives in the prompt so the model can refer to alerts and thresholds without you re-passing them.
- **The thin shape is for one-shots.** A single user-supplied prompt, no project context. Use it when you're delegating work that doesn't need to know about the shift state.
- **The resumed shape is for re-entry.** Prior partial findings + prior summary + new defects since the last partial step + a latest instruction. You'll wire this to the manifest in Exercise 3.
- **One Claude call per shift.** run_shift invokes client.complete() exactly once. The test asserts this with RecordedClaudeClient.call_count == 1.

#### Why It Works

The constraint "the model only sees what needs judgment" sounds soft, but it's enforced by tests. The "no Python filter" assertion in gather_new_defects keeps you honest. The 4_000-character ceiling on the rich prompt keeps the prompt small even when defect descriptions grow. The single-call rule means you can never accidentally fan a shift into ten Claude calls when the user expected one.

The three invocation shapes look like a small detail, but they protect you from a real failure mode: a single mega-prompt-builder that takes every parameter and grows tentacles. Three named shapes makes the cost of "yet another shape" visible. If you find yourself reaching for a fourth, that's a signal to stop and look at the architecture.

#### Reference code

```python
# shift_monitor/pipeline.py
def gather_new_defects(warm: WarmStore, since_ts: str, limit: int = 50) -> list[dict[str, Any]]:
    return warm.defects_since(since_ts, limit=limit)  # no Python-side filtering

def build_rich_prompt(role: str, hot_state: HotState, new_defects: Sequence[Mapping[str, Any]]) -> str:
    return rich(role=role, hot_state=hot_state, new_defects=new_defects).prompt

# shift_monitor/invocation.py. Three shapes, each returns Invocation(shape, prompt)
def thin(prompt: str) -> Invocation: ...
def rich(role, hot_state, new_defects) -> Invocation: ...
def resumed(session_id, summary, latest_message, prior_steps, new_defects) -> Invocation: ...
```

The full run_shift body lives in 02-invocation-pipeline/solution/shift_monitor/pipeline.py.

#### Related Resources

- Claude API: messages.create. The API call wrapped by AnthropicClaudeClient.complete.
- Python inspect.getsource. How the test scans gather_new_defects for Python-side filtering.

---

### Exercise: Push-Work-Down Invocation Pipeline

Picking up from Exercise 1: you have a working data layer (hot / warm / cold tiers). This exercise wires that data layer to Claude through a Python pipeline that filters in SQL and calls the model exactly once per shift.

#### What You're Learning Here

The skill here is deciding what the model does and what code does. Filtering, counting, deduplication, and time math are cheap in Python and SQL and unreliable in the model. The model is for judgment, language, and taste.

Once you've made that decision, you also pick the shape of the invocation: thin (one prompt, no context), rich (hot state + new items + ask for output), or resumed (prior partial findings + new items since the last partial step). Different shapes aren't stylistic preferences. They're commitments to what each call needs to know.

This is the first time the course teaches this skill. The preceding Demo Push Work Down the Stack page shows the three shapes side by side; come back to it if you want a refresher on what each shape carries before you write the builders.

#### Now Apply It to run_shift

A sub-agent is dropping defect rows into the warm tier all shift long. Your orchestration wakes up once per shift, looks at only the new rows since the previous shift's cutoff, and produces a shift report (Summary / Findings / Recommended actions / Updated hot state) with exactly one Claude call. The same module also has to support thin one-shots and resumed re-entries, which Exercise 3 will use.

#### What You'll Build

Two modules of the shift_monitor package. invocation.py exposes thin / rich / resumed as three structurally distinct prompt builders, each returning an Invocation(shape, prompt) value object. pipeline.py exposes gather_new_defects (pure pass-through to SQL), build_rich_prompt (≤ 4_000 characters for the fixture batch), and run_shift (one Claude call, atomic state write, one scratchpad entry). When you're done, the 6 test_us02_* tests should pass on top of the 9 from Exercise 1.

#### Requirements

- invocation.thin(prompt) returns Invocation(shape="thin", prompt=prompt). The prompt is whatever the caller supplied, unchanged.
- invocation.rich(role, hot_state, new_defects) returns Invocation(shape="rich", prompt=...) where the prompt has a `## Current hot state` section listing the four hot-state fields and a `## New defects since last shift` section enumerating each defect.
- invocation.resumed(session_id, summary, latest_message, prior_steps, new_defects) returns Invocation(shape="resumed", prompt=...) with `## Prior partial findings`, `## Prior summary`, `## New defects since last partial step` (or `- (none)`), and `## Latest instruction`.
- pipeline.gather_new_defects(warm, since_ts, limit=50) is a single SQL call: warm.defects_since(since_ts, limit=limit). No if, no filter, no list comprehension.
- pipeline.build_rich_prompt(role, hot_state, new_defects) returns the rendered prompt string under 4_000 characters for the fixture batch.
- pipeline.run_shift(...) reads prior HotState, gathers new defects, builds the rich prompt, calls client.complete([Message(role="user", content=prompt)]) exactly once, parses any JSON fence in the response for current_shift_summary / active_alerts / threshold_statuses, updates and atomically writes hot state, and appends a single ScratchpadEntry to the shift scratchpad.

#### How This Exercises Push-Work-Down + Invocation Shape

The "no Python filter" assertion in gather_new_defects is what makes the push-work-down principle observable in code. The three distinct invocation shapes are what makes the shape decision a first-class object instead of a tangled parameter list. The exactly-one-call assertion on run_shift is what makes the cost contract real.

#### Resources

- Starter code: 02-invocation-pipeline/starter/
- Recorded Claude response (offline mode): fixtures/recorded_responses/shift_C_2026-04-30.json
- Claude Messages API reference
- Python AST docs. Useful for understanding the no-filter assertion

#### Verify

```bash
.venv/bin/pytest tests/test_us01_tiered_state.py tests/test_us02_invocation_pipeline.py -v
```

Goal: 15 passed.

#### Troubleshooting

- **test_gather_new_defects_is_pure_passthrough_to_sql fails even though your function returns the right rows.** The test reads the function's source with inspect.getsource + AST and rejects any if, filter, or filtering comprehension. Keep the body to a single `return warm.defects_since(...)` and nothing else.
- **test_invocation_shapes_are_distinct fails on the snapshot.** Each of thin, rich, resumed must produce a prompt with section headers the others don't have. If rich and resumed both emit a `## New defects since last shift` block, the snapshot will collapse them.
- **test_run_shift_invokes_client_exactly_once_and_writes_state fails because the call count is 2.** A common cause is calling client.complete inside a helper that also calls it once. Trace the path: run_shift should produce exactly one Message, pass it to client.complete, and not re-enter.

#### Stretch Challenges (Optional)

- Add a fourth invocation shape, delegated, that wraps an arbitrary tool-use payload. Make sure the snapshot test still passes (no two shapes share a structure) and decide whether run_shift should ever switch into the new shape.
- Wire up AnthropicClaudeClient against a real API key (export ANTHROPIC_API_KEY=...; on the Udacity/Vocareum key also export ANTHROPIC_BASE_URL="https://claude.vocareum.com", which the code reads automatically — no edits) and run a live shift. Compare the live model's hot-state update JSON to the recorded fixture; what does the live model say differently?

---

### Solution: Push-Work-Down Invocation Pipeline

#### Video Transcript

Last time we built the tiered state that contained the tiny hot file, the SQL warm tier, and the cold rollup. Now let's actually run a shift. The whole idea here is to push the heavy work down into Python and SQL, so the model is left with just the judgment. One shift makes exactly one Claude call.

We'll do this in two files. First, the shapes a call can take, in invocation.py, then the pipeline that ties it together.

There are three shapes a call can take. Let me add the first two now. Here, the thin shape is just a prompt, nothing else. And the rich shape is the everyday one — it folds in the small hot state and the new defects and asks for a shift report. Notice it only includes the new defects, never a full history.

The third shape is for picking up after a crash. Let me add it. The resumed shape carries the partial findings from before the crash, the prior summary, and only the defects that arrived since the last step. We'll actually use this one in the crash-recovery exercise.

It's worth saying why these are three separate named shapes instead of one big function that branches on every option. Three small named shapes each stay simple, and each one gets its own test.

Now let's open pipeline.py. Two small pieces first: pulling the new defects and building the prompt. Let me add these. The key thing here is that gathering new defects is just that SQL query from last time. The filtering happens in SQL, so the prompt only ever sees the slice that's actually new. It really is just that one line. There's actually a test that scans this function and fails if you sneak any filtering into Python here, like keeping only the high-severity ones. The whole point is that the SQL does the filtering, not us.

Now, the heart of it, which is `run_shift`. This runs one whole shift with exactly one Claude call. Let me add this. When you read it from top to bottom, you'll notice it's the whole shift in one place. We load the hot state, pull only the new defects, build the prompt, and make one Claude call. Then we take the model's proposed update, build a fresh hot state, trim it back under budget if it grew too big, and write atomically. Finally, we append one line to the scratchpad. One call, one atomic write, one scratchpad entry. That's the shift.

That one call isn't just a guideline. There's a test that fails if a shift calls the model twice. It's an easy slip — asking once for the draft summary and again for a final one. But the right move is to ask for everything in a single shaped prompt.

Let's test this now. Great, six green. They confirm the three shapes build the right prompts, the new-defects gathering stays in SQL, and a full shift makes exactly one call and writes the state back under budget.

Let's review what we have done so far. We pushed all the filtering and counting down into Python and SQL and shaped the call to fit the task. The model gets a small focused prompt, and we get back one clean update.

Next, we make this survive a crash with an incremental manifest and a resume-or-start-fresh decision.

#### Step-by-Step Solution

The pipeline's job is to keep the model fed with only what needs judgment. gather_new_defects is a single return statement that calls warm.defects_since. The AST scan in the test rejects any branching or filtering inside the function body, so the cleanest implementation also happens to be the only one that passes:

```python
def gather_new_defects(warm: WarmStore, since_ts: str, limit: int = 50) -> list[dict[str, Any]]:
    return warm.defects_since(since_ts, limit=limit)
```

invocation.rich is the workhorse for fresh shifts. It frames the role, lays out the four hot-state fields as Markdown bullets, enumerates each new defect on its own line, and closes with an explicit ask for Summary / Findings / Recommended actions / Updated hot state JSON. The structure is deliberate: it gives the model a small, predictable surface and a single output format to follow.

```python
def rich(role, hot_state, new_defects):
    lines = [
        f"You are the on-call {role} for Northridge Plant 3.",
        "",
        "## Current hot state",
        f"- Recent defect hashes (last {len(hot_state.recent_defect_hashes)}): "
        f"{', '.join(hot_state.recent_defect_hashes)}",
        f"- Current shift summary: {hot_state.current_shift_summary}",
        f"- Active alerts: {hot_state.active_alerts}",
        f"- Threshold statuses: {hot_state.threshold_statuses}",
        "",
        "## New defects since last shift",
    ]
    for d in new_defects:
        lines.append(
            f"- {d['id']} / {d['ts']} / {d['shift']} / {d['component']} / "
            f"{d['severity']} / {d['description']}"
        )
    lines.extend([
        "",
        "Produce a shift report: Summary, Findings, Recommended actions, "
        "and an Updated hot state proposal as a JSON block.",
    ])
    return Invocation(shape="rich", prompt="\n".join(lines))
```

invocation.thin and invocation.resumed are the two other shapes. Thin is for one-shot work that doesn't need shift context; resumed is for re-entering a partially-finished session, which Exercise 3's recovery.decide will use.

pipeline.run_shift is where everything composes. It reads the prior HotState, gathers new defects via SQL, builds the rich prompt, calls client.complete exactly once, parses the JSON-fenced state proposal from the response, applies _new_hashes and _trim_to_budget to keep hot state inside its byte budget, atomically writes the result, and appends one ScratchpadEntry to the shift scratchpad.

```python
def run_shift(shift_id, client, warm, hot_state_path, scratchpad_path, since_ts, role="quality engineer"):
    hot_state = HotState.from_path(hot_state_path)
    new_defects = gather_new_defects(warm, since_ts, limit=50)
    prompt = build_rich_prompt(role=role, hot_state=hot_state, new_defects=new_defects)
    response = client.complete([Message(role="user", content=prompt)])
    parsed = _parse_hot_state_update(response.content)
    # ... build the updated HotState, then write_atomic + scratchpad append
```

Compare your work to the full solution in 02-invocation-pipeline/solution/.

#### How the Solution Demonstrates Push-Work-Down + Invocation Shape

You proved you can take a problem that looks like "ask the model to figure it out" and split it correctly: cheap, deterministic work in SQL and Python; expensive, judgment-flavored work in one focused Claude call. You also gave the system a vocabulary for invocation shape — thin / rich / resumed — which means the next time you add a code path that talks to the model, you decide which shape it belongs to before you write the call. That same vocabulary will carry forward when Exercise 3 wires resumed to the crash-recovery manifest.

#### Common Mistakes to Avoid (Optional)

- **"Just one little filter" inside gather_new_defects.** A `[r for r in rows if r["severity"] == "high"]` looks harmless but pushes filtering back into Python and makes the warm-tier index meaningless. The AST scan in the test exists because this is the most common path of least resistance.
- **Calling the model to deduplicate or count.** "Which of these are new defects?" is filtering. "How many high-severity defects did we see this week?" is counting. Both belong in SQL and _new_hashes, not in a prompt.
- **A single mega-prompt-builder that branches on every parameter.** It works at first, but every new shape adds another branch, and the function becomes the place where mistakes hide. The fix is the one this exercise enforces: three named shapes, each tested for structural distinctness.
- **Calling client.complete twice in a single shift.** Easy to do if you call it once to get a "draft summary" and once to get a "final summary". The exactly-one-call assertion catches it; the right architecture is to ask for everything in one shaped prompt.

---

### Crash Recovery and Resume Decisions

Let's see how an incremental manifest keeps a partially-finished shift recoverable, and how a three-branch decision rule turns that manifest into either a resumed Claude call or a fresh one with the captured findings injected as summary. By the end you'll know which boundary cases trip learners every time.

#### Key Steps

- **Durable means binary append + fsync.** Manifest.append_step opens the file with open(path, "ab") (not "a"), writes one JSON-encoded line, flushes, then os.fsync(f.fileno()). Text mode would buffer the write through Python's text layer and let the file lie about its durability state.
- **Each step is a typed Step, not a free-form dict.** Five fields: step_id, name, ts (datetime), invocation_shape (literal "thin" | "rich" | "resumed"), payload (dict[str, Any]). The fixed shape is what lets the next shift parse a partial manifest without bespoke logic.
- **Manifest.load handles partial files.** It reads line by line, parses each non-empty line with Step.model_validate_json, and reports complete=True iff at least one step exists and the last step's name is exactly "complete". An empty file is not complete.
- **recovery.decide is a three-branch rule.** Empty manifest → "fresh". Complete manifest → "fresh". Incomplete-and-recent → "resume". The "recent" check is now - last_step.ts <= STALE_RESUME_THRESHOLD_MINUTES.
- **The threshold is a named constant with a reason.** Thirty minutes is about one-sixteenth of an 8-hour shift cycle. A resume inside that window is still operating on the same shift's working set; older than that, you've moved on and should treat the partial findings as a summary, not a context.
- **At exactly 30:00 the boundary goes to resume.** Use <=, not <. A < shrinks the window by one second and silently fails a boundary test.

#### Why It Works

The split between "write durably after every meaningful step" and "decide what to do with what's on disk" is the same pattern WAL-style databases use, just at a different layer. The manifest captures what already happened; the resume decision captures what to do next. Keeping them separate is what lets you swap the threshold without rewriting the manifest format, and what lets you load the manifest in a test without invoking the recovery logic.

The 30-minute rule sounds arbitrary, but it's anchored to a real operational tempo: a shift is 8 hours, and the working set rolls over with each shift. Resuming an hour-old partial means asking the model to pick up where it was when the world has moved on. Starting fresh with the prior findings injected as a one-paragraph summary is cheaper and produces a better answer.

#### Reference code

```python
# shift_monitor/manifest.py. Append + fsync, never text-mode
def append_step(self, step: Step) -> None:
    self.path.parent.mkdir(parents=True, exist_ok=True)
    line = step.model_dump_json() + "\n"
    with open(self.path, "ab") as f:        # binary append, not "a"
        f.write(line.encode("utf-8"))
        f.flush()
        os.fsync(f.fileno())

# shift_monitor/recovery.py. Three-branch rule
STALE_RESUME_THRESHOLD_MINUTES = 30

def decide(state: ManifestState, now: datetime) -> Decision:
    if not state.steps:
        return "fresh"
    if state.complete:
        return "fresh"
    last_step = state.steps[-1]
    if now - last_step.ts <= timedelta(minutes=STALE_RESUME_THRESHOLD_MINUTES):
        return "resume"
    return "fresh"
```

The full solution code lives in 03-crash-recovery/solution/shift_monitor/.

#### Related Resources

- Python os.fsync docs. The call that forces the kernel buffer to disk.
- Pydantic v2 Literal types. Used for invocation_shape in Step.

---

### Exercise: Crash Recovery with an Incremental Manifest

Picking up from Exercise 2: you have a working shift pipeline that makes one Claude call and writes hot state atomically. This exercise makes that pipeline crash-resilient. A SIGKILL mid-analysis can be recovered from on the next invocation.

#### What You're Learning Here

A long-running orchestration is a long-running target for crashes. Without an incremental manifest, a shift that dies halfway through loses every finding it had captured up to that point. The mental model is write durable progress after every meaningful step, and on restart decide what to do with what's on disk.

Two pieces matter. The manifest itself must use binary append + fsync (text mode silently lies about durability), and the resume-vs-fresh decision must handle three branches: empty, complete, and incomplete-and-recent — with the staleness window as a named constant tied to the shift cycle.

This is the first time the course teaches this skill. The preceding Demo Crash Recovery and Resume Decisions page walks through the three-branch rule and the 30-minute boundary; come back to it if the staleness window is still abstract.

Heads-up on a special case: an empty manifest (one that exists but has zero steps) is "fresh", not "resume". Learners forget this branch alongside the complete-vs-incomplete check. Make sure decide returns "fresh" when state.steps is empty.

#### Now Apply It to the Shift Pipeline

Northridge's overnight shift was interrupted by a host reboot three hours into the analysis. The next shift wakes up and finds a manifest with seven completed steps but no "complete" marker. Your job is to make the right call: resume the in-flight analysis if it's recent enough, or start fresh and inject the captured findings as a one-paragraph summary.

#### What You'll Build

Two modules: manifest.py with Step + ManifestState + Manifest.append_step + Manifest.load, and recovery.py with STALE_RESUME_THRESHOLD_MINUTES + decide. When you're done, the 14 test_us03_* tests should pass on top of the 15 from Exercises 1 and 2.

#### Requirements

- Step is a Pydantic v2 model with step_id: str, name: str, ts: datetime, invocation_shape: Literal["thin", "rich", "resumed"], payload: dict[str, Any].
- Manifest.append_step(step) writes a single JSON line and calls os.fsync before returning. A test that opens the file mid-write (between two appends) must see the prior complete line.
- Manifest.load(path) returns ManifestState(complete: bool, steps: list[Step]). complete is True iff at least one step exists and the last step's name == "complete". A missing file returns complete=False, steps=[].
- STALE_RESUME_THRESHOLD_MINUTES = 30 is a module-level named constant. Document the shift-cycle rationale in a comment so the next reader doesn't read it as a magic number.
- recovery.decide(state, now) returns "resume" only when the manifest has steps AND complete is False AND now - last_step.ts <= 30 minutes. Every other case is "fresh". Including the empty-manifest case.
- When decide returns "resume", the next shift uses invocation.resumed(...) whose rendered prompt has a "Prior partial findings" section listing each prior step's name and a one-line summary, and a "New defects since last partial step" section listing any defect rows whose ts is greater than the manifest's last step ts. (You already wrote invocation.resumed in Exercise 2. The test wires the two together here.)

#### How This Exercises Crash Recovery + Resume Decisions

The "mid-write read recovers prior complete lines" assertion is what makes the binary-append + fsync discipline observable. The three-branch decide truth-table test is what makes the resume rule a contract, not a vibe. The boundary case at exactly 30 minutes is what makes <= vs < a real decision, not a typo.

#### Resources

- Starter code: 03-crash-recovery/starter/
- Python os.fsync
- Pydantic v2 Literal field types

#### Verify

```bash
.venv/bin/pytest tests/test_us01_tiered_state.py tests/test_us02_invocation_pipeline.py tests/test_us03_crash_recovery.py -v
```

Goal: 29 passed.

#### Troubleshooting

- **test_mid_write_read_reveals_prior_complete_lines fails because the prior line is missing.** Almost always caused by opening the file in text mode ("a"). Switch to "ab" and encode the JSON string yourself; the fsync after flush only guarantees durability for whatever bytes the kernel sees, and text-mode writes can sit in Python's buffer indefinitely.
- **test_recovery_decide_truth_table passes on most cases but fails at the 30-minute mark.** Off-by-one second. Use `<= timedelta(minutes=30)`, not `<`. At exactly 30:00 the case should return "resume".
- **test_recovery_decide_empty_manifest_is_fresh fails because decide raises an IndexError.** You're reaching for state.steps[-1] without the no-steps guard. Add the `if not state.steps: return "fresh"` branch first.

#### Stretch Challenges (Optional)

- The 30-minute window is a single constant. Add a per-invocation-shape threshold (e.g., resumed sessions allow 60 minutes, others stay at 30) and update decide's signature so the test fixture can choose. Decide whether the per-shape value belongs on the Step or as a recovery-side config.
- Add a Manifest.replay(state, run_shift_fn) helper that, given a recent partial state, calls run_shift_fn(invocation.resumed(...)) with the right prior-steps payload. What's the right unit boundary for this helper, and which tests would you write against it?

---

### Solution: Crash Recovery with an Incremental Manifest

#### Video Transcript

We can now run a full shift with a single Claude call. But what happens if the process dies halfway through? That's what we are solving here. We'll keep an incremental manifest — a little log of each step, written durably as we go — then a simple rule that decides, after a crash, whether to resume or just start fresh.

Let's start with the manifest in manifest.py. The manifest is just a file of JSON lines, one per step. The important part is that each line is on disk before we move on. Let me add the append. Here we open the file in append mode, write the one line, flush it, and force the OS buffers — so that fsync is the whole point. It pushes the bytes through to the disk. If the power drops a moment later, that step is still there. Because we only ever append, the steps already written are never at risk.

Here's a subtle but important detail: it's binary append mode, with that "b". If you used plain text mode instead, Python buffers the write behind its own layer, and the fsync only pushes what the kernel has already seen. The line could look written and still vanish on a real crash. Binary append is what makes that fsync actually mean something.

Now reading it back — let me add the load. If there's no file yet, we just return an empty state. Otherwise, we read each line back into a step, and we mark the run complete only if the very last step is the one named "complete". That little flag is what the recovery rule leans on next.

Now let's open recovery.py. This is the decision after a crash: do we resume the old session or start a clean one? First, the threshold — let me set it. Thirty minutes is our staleness line. It's about a sixteenth of an eight-hour shift, so a crash within that window is still the same shift's work. Anything older, we treat as stale.

Now the decision itself. Let me add it. There are three cases here. If there are no steps at all, we start fresh. If the run already finished, we also start fresh — there's nothing to resume. Otherwise, if the last step was recent enough, we resume. If it's gone stale, we start fresh and just carry forward whatever the manifest already captured.

One small detail that matters: the comparison is less-than-or-equal. A crash at exactly 30 minutes still counts as recent, and we resume. Switch it to a plain less-than and that exact boundary quietly flips to fresh — which a test will catch.

Let's test this now. These tests run offline, so let me run them. Fourteen green. They confirm each step lands durably, a half-written manifest still loads cleanly, and the resume-or-fresh rule picks the right answer for a recent crash, a stale one, and a finished run.

In this video, we made the work crash-safe without any heavier machinery: an append-only log that's fsynced as it goes, and one clear rule for resuming versus restarting.

For the last exercise, we'll let an investigator fork the state and chase competing theories about a defect from the same starting point, without stepping on each other.

#### Step-by-Step Solution

Manifest.append_step is short on purpose. The body is four lines, and each one is doing real work: make the parent directory, open the file in binary append mode, write the encoded JSON line, flush, then fsync the file descriptor before returning. The fsync is the call that forces the kernel buffer to disk. Without it, a crash one nanosecond after f.write returns leaves the file in whatever state the kernel happens to have flushed so far. The binary-append mode matters because text mode buffers writes through Python's text layer, and that buffer is not what fsync flushes.

```python
def append_step(self, step: Step) -> None:
    self.path.parent.mkdir(parents=True, exist_ok=True)
    line = step.model_dump_json() + "\n"
    with open(self.path, "ab") as f:
        f.write(line.encode("utf-8"))
        f.flush()
        os.fsync(f.fileno())
```

Manifest.load reads the file line by line and uses Step.model_validate_json for each non-empty line. The complete flag is true only when steps exist AND the last step's name is exactly "complete". The empty-file branch returns ManifestState(complete=False, steps=[]) so the rest of the system has one shape to handle:

```python
@classmethod
def load(cls, path: Path) -> ManifestState:
    if not path.exists():
        return ManifestState(complete=False, steps=[])
    steps: list[Step] = []
    with open(path, "rb") as f:
        for raw in f:
            line = raw.decode("utf-8").strip()
            if line:
                steps.append(Step.model_validate_json(line))
    complete = bool(steps) and steps[-1].name == "complete"
    return ManifestState(complete=complete, steps=steps)
```

recovery.decide is the three-branch rule. The order matters: check empty first (so state.steps[-1] is safe), then check complete (a finished manifest is always fresh), then compare the last step's age to the threshold. The boundary uses <=, which means exactly 30:00 goes to resume:

```python
STALE_RESUME_THRESHOLD_MINUTES = 30  # ~1/16 of an 8-hour shift

def decide(state: ManifestState, now: datetime) -> Decision:
    if not state.steps:
        return "fresh"
    if state.complete:
        return "fresh"
    last_step = state.steps[-1]
    if now - last_step.ts <= timedelta(minutes=STALE_RESUME_THRESHOLD_MINUTES):
        return "resume"
    return "fresh"
```

When decide returns "resume", the next shift wires the manifest's prior steps into the invocation.resumed shape you already wrote in Exercise 2. The test (test_resumed_prompt_has_both_sections) confirms the resulting prompt has both a Prior partial findings section and a New defects since last partial step section.

Compare your work to the full solution in 03-crash-recovery/solution/.

#### How the Solution Demonstrates Crash Recovery + Resume Decisions

You proved you can write durable progress fast enough that a crash mid-shift doesn't cost you a single step's worth of work, and you can decide what to do with the surviving manifest without hand-tuning per case. The same pattern transfers directly to other long-running orchestrations: a batch pipeline that takes an hour, a multi-stage report that fans out to several Claude calls, a periodic compliance review that can't afford to start over from scratch. The interesting decisions are which steps deserve a manifest entry (anything that takes more than a few seconds and produces a result you don't want to recompute) and where the staleness window sits (tied to the natural cadence of the workload, not a round number).

#### Common Mistakes to Avoid (Optional)

- **Using "a" instead of "ab" for the manifest append.** Text mode buffers writes through Python's text layer. flush() + os.fsync() only force whatever bytes the kernel has seen, so a write that's still in Python's buffer never makes it to disk. The append looks durable, the test passes locally, the production system loses lines on a real crash. Binary append + UTF-8 encoding is the fix.
- **Off-by-one second at the 30-minute boundary.** Writing `now - last_step.ts < timedelta(minutes=30)` shrinks the window by one second and silently fails the boundary test. The right comparison is `<=`. Exactly 30:00 belongs to "resume".
- **Forgetting the empty-manifest branch.** Without an `if not state.steps: return "fresh"` guard, decide raises IndexError on state.steps[-1]. Learners often handle complete-vs-incomplete and forget that "no steps at all" is a third case.
- **Writing the manifest only at end of run.** A manifest that says "complete: true" once after every shift offers nothing on a crash. There's nothing on disk to read. The whole point of the incremental manifest is that each meaningful step appends a line before you move on.

---

### Forking State for Hypothesis Exploration

Let's see how a Layer 3 fork_session works without an SDK primitive: a single state-file copy into a namespaced directory, plus a per-fork scratchpad. Two competing hypotheses can run from the same baseline at the same time, and neither one can leak into the other or back into the main shift state.

#### Key Steps

- **A fork is a state-file copy, not a process fork.** fork_for_hypothesis(base_hot_state_path, hypothesis_id, forks_root) creates forks_root / hypothesis_id /, calls shutil.copyfile(base_hot_state_path, fork_dir / "hot_state.json"), and returns the fork directory.
- **The base file is byte-identical before and after.** That's the test (fork_for_hypothesis_copies_state_without_mutating_base), and it's the property that lets two forks share a baseline without coordinating.
- **Each fork has its own scratchpad path.** Per-fork scratchpads at data/forks/<id>/scratchpad.jsonl are how findings stay isolated. The contamination bug almost always lands in the scratchpad path the fork writes to, not in the hot-state copy.
- **merge_findings re-appends through Scratchpad.append.** It opens each fork's scratchpad with Scratchpad(...).read() and feeds every entry into Scratchpad(main_scratchpad).append(entry). That keeps fsync semantics uniform. Every write to the main scratchpad goes through the same durable code path.
- **Skip forks that didn't produce anything.** If a fork's scratchpad file doesn't exist, just continue. A fork that produced no findings shouldn't crash the merge.

#### Why It Works

The Layer 3 framing is that you don't need an SDK fork primitive to get the semantics of fork_session. What fork_session actually buys you is (a) a shared baseline, (b) isolated working storage per branch, and (c) a merge step that combines findings without overwriting the base. All three are achievable with shutil.copyfile plus a per-fork directory plus an append-only scratchpad. The SDK primitive lives at Layer 2 and is the subject of a later course; here the state-file abstraction makes the reasoning about forking concrete.

The reason to route the merge through Scratchpad.append instead of raw file appends is uniform durability. Every other write to a scratchpad in the system fsyncs. A merge that bypasses that path silently weakens the guarantee, and a later operator who finds half a merge after a crash will not be able to tell why.

#### Reference code

```python
# shift_monitor/fork.py
def fork_for_hypothesis(base_hot_state_path: Path, hypothesis_id: str, forks_root: Path) -> Path:
    fork_dir = forks_root / hypothesis_id
    fork_dir.mkdir(parents=True, exist_ok=True)
    target = fork_dir / "hot_state.json"
    shutil.copyfile(base_hot_state_path, target)
    return fork_dir

def merge_findings(scratchpad_paths: Iterable[Path], main_scratchpad: Path) -> None:
    main = Scratchpad(main_scratchpad)
    for path in scratchpad_paths:
        if not path.exists():
            continue
        for entry in Scratchpad(path).read():
            main.append(entry)  # routes through fsync, every time
```

The full code lives in 04-fork-scratchpad/solution/shift_monitor/fork.py.

#### Related Resources

- Python shutil.copyfile. The cross-platform byte-copy used for the hot-state fork.
- Claude Agent SDK: session-fork primitive. The Layer 2 fork primitive a later course will introduce; here you're reproducing its semantics at Layer 3.

---

### Exercise: Fork State for Hypothesis Exploration

Picking up from Exercise 3: your shift orchestration is crash-resilient. This exercise adds a side-channel for quality investigators. Isolated working copies of the current state, with per-hypothesis scratchpads that merge back without contaminating the main shift stream.

#### What You're Learning Here

Forking, at this layer, is a discipline about where state lives and which append path you use. The mental model is: a fork shares a baseline (a byte-equal copy of the hot state in a namespaced directory) but writes to its own per-fork scratchpad. The base file is never touched by a fork.

The merge step takes findings from each fork's scratchpad and re-appends them into the main scratchpad through the same durable code path the rest of the system uses, so fsync semantics stay uniform. The Layer 2 SDK's session-fork primitive lives in a later course; here you're reproducing the semantics with a shutil.copyfile plus a per-fork directory.

This is the first time the course teaches this skill. The preceding Demo Forking State for Hypothesis Exploration page walks through both halves (the copy + the merge); come back to it if the "where does the contamination bug actually land" question is still abstract.

#### Now Apply It to a Two-Hypothesis Investigation

A quality investigator at Northridge sees a defect cluster on capacitor-bank-C-7 and wants to chase two competing hypotheses in parallel: H1 ("it's the lot from impregnation"), H2 ("it's the test-station calibration drift"). Each investigation runs from the same baseline state, writes its findings to its own scratchpad, and merges back into the main shift scratchpad once decisions are made. Your job is to make this possible without either fork contaminating the other and without overwriting the main shift's running record.

#### What You'll Build

The fork.py module of the shift_monitor package. Two functions: fork_for_hypothesis (state-file copy into a namespaced dir) and merge_findings (non-destructive scratchpad merge through Scratchpad.append). When you're done, the 4 test_us04_* tests should pass on top of the 29 from Exercises 1-3, bringing the full project to 33 passing tests.

#### Requirements

- fork_for_hypothesis(base_hot_state_path, hypothesis_id, forks_root) creates forks_root / hypothesis_id / if it doesn't exist, copies base_hot_state_path to <fork_dir>/hot_state.json via shutil.copyfile, and returns the fork directory.
- After fork_for_hypothesis runs, the base hot-state file is byte-identical to its pre-call state (the test verifies via hash).
- Two forks H1 and H2 running sequentially against the same baseline produce scratchpad entries at distinct paths (data/forks/H1/scratchpad.jsonl vs data/forks/H2/scratchpad.jsonl). The contamination test does content inclusion: neither fork's findings appear in the other's scratchpad.
- merge_findings(scratchpad_paths, main_scratchpad) appends entries from each fork's scratchpad to the main scratchpad without rewriting existing lines (the test hashes the pre-existing content and re-checks after the merge).
- Every appended write goes through Scratchpad.append, not raw open(..., "a"). The durability semantics of the main scratchpad must match the rest of the system.

#### How This Exercises Fork-and-Scratchpad

The byte-equality assertion on the base file is what makes "shared baseline" a property of the code, not a slogan. The per-fork scratchpad isolation test is what catches the most common bug (forgetting to namespace the scratchpad path). The "hash of pre-existing content survives the merge" assertion is what makes non-destructive merge mechanical, not aspirational. The routing through Scratchpad.append is what keeps fsync semantics uniform across the whole system.

#### Resources

- Starter code: 04-fork-scratchpad/starter/
- Python shutil.copyfile
- Scratchpad class: shift_monitor/scratchpad.py. Already implemented; use .append() and .read().

#### Verify

```bash
.venv/bin/pytest tests/ -v
```

Goal: 33 passed. The full project.

#### Troubleshooting

- **test_two_forks_produce_independent_scratchpads fails on content inclusion.** Almost always means both forks ended up writing to the same scratchpad path. Check the fork directory you compute against your hypothesis_id. Is each H1 and H2 actually getting its own subdirectory under forks_root? The test uses content inclusion (not path comparison) on purpose: `assert h1.path != h2.path` would pass even if both fork loops shared a Scratchpad instance.
- **test_fork_for_hypothesis_copies_state_without_mutating_base fails on the post-call hash.** You probably opened the base file for writing somewhere. shutil.copyfile(src, dst) reads src and writes dst; it never modifies the source. If your code does anything besides copy, audit it.
- **test_merge_findings_appends_without_rewriting_existing shows a different hash for the pre-existing prefix.** You bypassed Scratchpad.append and opened the main file with open(..., "a") or, worse, open(..., "w"). Route every appended entry through the typed helper so the fsync path is uniform.

#### Stretch Challenges (Optional)

- Add a fork.diff_against_base(fork_dir) helper that returns the structural diff between a fork's hot state and the base. Decide what "structural diff" means here. Exact JSON equality, or a semantic comparison of active_alerts and threshold_statuses?
- Wire a "two-hypothesis run" CLI: `shift-monitor fork-shift --shift C --hypotheses H1 H2 --merge`. What's the right boundary for "run a shift inside a fork" so the existing run_shift doesn't need a new flag for every fork case?

---

### Solution: Fork State for Hypothesis Exploration

#### Video Transcript

We have built the state tiers, the one-call shift pipeline, and the crash recovery. For this last piece, picture a quality investigator with a cluster of defects and two or three competing theories about the cause. They want to chase each theory from the same starting point, without one investigation contaminating another. That's a fork. Each hypothesis gets its own copy of the state, off to the side. It's all in one small file, fork.py.

The first function creates the isolated copy here. Let me add it. Here, we make a folder named after the hypothesis and copy the baseline hot state into it. Now each investigation works on its own copy, so nothing that one fork does can leak into another. It's the same idea as forking a session, just done here with a state-file copy.

When the investigations are done, we want to bring their findings back together. That's the merge. Let me add it. Here we go through each fork's scratchpad and append its entries into the main one. Notice this is non-destructive. We only ever add; we never overwrite. Every theory's findings survive in one place — even the ones that didn't pan out, which is exactly what you want when you revisit the investigation later.

One thing worth calling out: we append through the same scratchpad helper that every other write uses, not a raw file open. That keeps the typed check and the fsync the same everywhere. The copy of the hot state is almost never where things get contaminated — it's the scratchpad path, so that's where the care goes.

Let's check this exercise first. Let me run the tests. Four green. They confirm each fork gets its own copy, the forks stay isolated, and the merge brings every finding back without losing any.

Since this is the last piece, let me run the whole project. Thirty-three, all green. The entire orchestration is now complete.

Let's take a step back and look at the whole thing. We built an orchestration that wakes up each shift, reads a tiny hot state and only the new defects, makes one Claude call, and writes everything back atomically. It survives a crash with an fsync'd manifest, and it can fork to chase competing theories from a shared baseline.

That's the module. You now have a Layer 3 template you can drop onto any shift-shaped workload — a plant, a fraud batch, or a morning digest.

#### Step-by-Step Solution

fork_for_hypothesis is intentionally small. The whole responsibility is "make a per-hypothesis directory and put a byte-equal copy of the hot state in it." Nothing else. The base file is not opened for writing; the only filesystem mutation is the new file under forks_root / hypothesis_id /:

```python
def fork_for_hypothesis(base_hot_state_path: Path, hypothesis_id: str, forks_root: Path) -> Path:
    fork_dir = forks_root / hypothesis_id
    fork_dir.mkdir(parents=True, exist_ok=True)
    target = fork_dir / "hot_state.json"
    shutil.copyfile(base_hot_state_path, target)
    return fork_dir
```

The returned directory is the fork's working root. Whatever runs inside the fork (a run_shift invocation, a scratch script, an investigator's interactive session) writes its findings to that directory. Typically <fork_dir>/scratchpad.jsonl. The namespacing is what keeps two forks from stepping on each other.

merge_findings reads each fork's scratchpad and re-appends every entry into the main scratchpad through Scratchpad.append. The skip-if-missing branch handles forks that produced no findings. The routing through Scratchpad.append (not raw open(..., "a")) is what keeps fsync semantics uniform with every other write in the system:

```python
def merge_findings(scratchpad_paths: Iterable[Path], main_scratchpad: Path) -> None:
    main = Scratchpad(main_scratchpad)
    for path in scratchpad_paths:
        if not path.exists():
            continue
        for entry in Scratchpad(path).read():
            main.append(entry)
```

The contamination test in test_us04 uses content inclusion, not path comparison, on purpose. A weaker test like `assert h1.path != h2.path` would still pass if both fork loops accidentally shared a Scratchpad instance. The real bug surface is "did findings from H1 end up in H2's file?". That's exactly what content inclusion catches.

Compare your work to the full solution in 04-fork-scratchpad/solution/.

#### How the Solution Demonstrates Fork-and-Scratchpad

You proved you can give an orchestration a fork primitive at Layer 3 without an SDK call, by being deliberate about where state lives (per-fork directory) and which append path you use (one durable helper, used everywhere). That's the same pattern you'd reach for in any system that needs isolated branches with safe merge: a research workflow exploring two prompts against the same dataset, a customer-support investigation chasing two refund explanations, a debugging session running two model versions on the same trace. The technology is unchanged; the discipline is what makes it safe.

#### Common Mistakes to Avoid (Optional)

- **Worrying about the hot-state copy when the bug is really in the scratchpad path.** Learners often write defensive code around shutil.copyfile, then forget to namespace the scratchpad. The base file is essentially never the place contamination happens. The scratchpad path almost always is. Spend the attention budget there.
- **Bypassing Scratchpad.append to "speed up" the merge.** Reaching for open(main_scratchpad, "a") skips the typed-entry validation and the fsync. Both costs are silent until a crash, at which point you discover the durability guarantee you thought you had wasn't there. Route every appended entry through the same typed helper.
- **Verifying "no cross-contamination" by comparing file paths.** `assert h1.path != h2.path` reads like a contamination check but passes even when both fork loops share the same Scratchpad instance and write to the same file. The real test is content inclusion: confirm no findings from H1 appear in H2's file and vice versa.
- **Re-deriving starter(N) from scratch each exercise.** This isn't a fork-and-scratchpad mistake, but it's worth naming once across the arc: each starter is byte-identical to the prior solution. Copying, not re-implementing, is what keeps the cumulative chain trustworthy.

---

## LESSON 16: Project — Harness Engineering with Claude and Claude Code

### Project Overview

In this capstone, you build, run, and verify the four systems from this course, then write a reflection brief that defends each system's design.

You receive complete reference implementations with full test suites. You do not write code. You:

- Stand each system up
- Run it against its fixtures
- Run its tests
- Capture what it produces
- Explain why it is built that way

The reflection brief's questions require citing your own run output, so generic answers will not pass.

#### The Four Systems

**Agentic loop** — processes intake conversations, calls tools to gather and classify, routes or escalates each case. Control flow driven by stop_reason.

**Context strategy** — compresses a long, multi-issue conversation to under half its tokens while still answering evaluation questions.

**Claude Code config** — a CLAUDE.md hierarchy, path-scoped rules, a custom slash command, and a forked-context skill, checked by a validator.

**Layer 3 orchestrator** — runs as a fresh session per shift, keeps state tiny through tiered storage and SQL pre-filtering, recovers from crashes, supports forked investigations.

#### Learning Objectives

By the end of this project, you will be able to:

- Operate a stop_reason-driven agentic loop and identify its termination logic and the anti-patterns it avoids
- Engineer a position-aware context strategy that cuts token load while preserving answerability
- Configure a Claude Code harness with a CLAUDE.md hierarchy, path-scoped rules, commands, and a forked-context skill
- Implement Layer 3 orchestration with tiered state, crash recovery, and session forking
- Verify each system against its test suite and explain what the tests guarantee
- Defend architectural trade-offs in an evidence-grounded reflection brief

#### Deliverables

- **Evidence** — passing test output for all four systems (29 + 30 + 35 + 33) and the key run artifact from each, one folder per system
- **Reflection brief** — the reflection-brief-template.md, completed, every answer citing your own run artifacts

#### Resources

- **Capstone materials** (Project-Harness Engineering with Claude and Claude Code/) — README.md and reflection-brief-template.md
- **The four systems** — each is the final-exercise solution/ of its course project: Build a Claims Intake Agent with a stop_reason-Driven Loop/exercises/03-dynamic-decomposition/solution/, Engineer a Long-Conversation Context Strategy for a Retail Support Copilot/04-assemble-and-locate/solution/, Configure Claude Code for a Multi-Surface Monorepo Team/04-plan-mode-and-explore-decision-doc/solution/, and Build a Multi-Shift Quality Monitoring System with Claude Orchestration/04-fork-scratchpad/solution/. Each project has its own README.md.
- **Claude API key** (ANTHROPIC_API_KEY) — required for three of the four systems. Setup is on the next page.

---

### Environment Setup

#### Prerequisites

- **Python 3.11+** — check with `python --version`
- **A Claude API key** — required for three of the four systems:

```bash
export ANTHROPIC_API_KEY="voc-your-key-here"
# Using the Udacity-provided (Vocareum) key? Also point the SDK at the
# proxy. The system code reads this automatically — no code edits needed:
export ANTHROPIC_BASE_URL="https://claude.vocareum.com"
```

If you set ANTHROPIC_API_KEY but skip ANTHROPIC_BASE_URL, a `voc-` key is sent to api.anthropic.com and fails with a 401. See Lesson 1 → "Accessing and Using the Claude API Vocareum Key" for full details.

- **git and a terminal** (macOS, Linux, or Windows with WSL)

⚠️ Running all four systems against the live API costs about $1–$5 total on the default models. The orchestrator can run fully offline with a recorded response. The Claude Code config system needs no key.

Two systems pin different anthropic versions (0.39.0 and 0.69.0). Use a separate virtual environment per system.

#### Project Files

```
/workspace/
├── Build a Claims Intake Agent with a stop_reason-Driven Loop/   # System 1 → exercises/03-dynamic-decomposition/solution/
├── Engineer a Long-Conversation Context Strategy for a Retail Support Copilot/   # System 2 → 04-assemble-and-locate/solution/
├── Configure Claude Code for a Multi-Surface Monorepo Team/   # System 3 → 04-plan-mode-and-explore-decision-doc/solution/
├── Build a Multi-Shift Quality Monitoring System with Claude Orchestration/   # System 4 → 04-fork-scratchpad/solution/
└── Project-Harness Engineering with Claude and Claude Code/   # README + reflection-brief-template.md
```

Each system is the complete reference implementation in that project's final-exercise solution/ folder. You do not edit it. What you produce: evidence artifacts (run output, test logs) and your completed brief, copied from Project-Harness Engineering with Claude and Claude Code/reflection-brief-template.md.

#### Setup Steps

Same pattern for each system: enter the directory, create a venv, install with dev dependencies, run the tests.

```bash
# repeat for each of the four system directories
cd <system-directory>
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest tests/ -v
deactivate
```

Expected: 29 (System 1), 30 (System 2), 35 (System 3), 33 (System 4) tests passing.

On Windows without WSL, activate with `.venv\Scripts\activate`.

#### Verify Your Setup

From inside each system, with its venv active:

```bash
python -c "import sys; print(sys.version)"   # 3.11+
pytest tests/ -q                              # all pass
```

For the three API systems, confirm the key — and, for the Vocareum key, the base URL — are visible:

```bash
python -c "import os; print('key set:', bool(os.environ.get('ANTHROPIC_API_KEY')), '| base_url:', os.environ.get('ANTHROPIC_BASE_URL'))"
```

Four passing suites and a set key (with the base URL, if you are on the Vocareum key) means you are ready.

---

### Project Instructions

Work through the tasks in order. Task 1 gets all four environments healthy. Tasks 2–5 run each system and capture its evidence. Tasks 6–7 organize the evidence and complete the brief.

Every task maps to a rubric criterion. Keep every terminal log and run artifact — you submit them.

#### Task List

Complete these in order. Tasks 2–5 each produce an evidence artifact; task 7 produces your brief.

- [ ] **Build and verify all four environments**: create a venv, run `pip install -e ".[dev]"`, and `pytest tests/ -v` in each repo. Save the passing output (29 + 30 + 35 + 33). Document any environment failure you hit and fix.
- [ ] **Run the agentic loop**: `python -m claims_intake.run --all`. Capture `summary.md` and one trace from `runs/<timestamp>/`. Confirm each claim routes or escalates, and the trace shows `stop_reason` continuing on `tool_use` and stopping on `end_turn`.
- [ ] **Run the context strategy**: `python -m retail_context.run --all`. Capture from `runs/<run_id>/`: `budget.json` (≥50% reduction), `eval.jsonl`, and `eval_control.jsonl`. Note which question regresses in the control.
- [ ] **Validate the Claude Code config**: `python -m ecommerce_team_config .` (expect `OK`). Capture the output and the `.claude/` structure — glob frontmatter in the rules, the `/review` command, and the skill's `context: fork` and `allowed-tools` lines.
- [ ] **Run the orchestrator.** First seed the warm tier once:

```bash
python -c "import json; from pathlib import Path; from shift_monitor.warm import WarmStore; w=WarmStore(Path('data/warm.sqlite')); w.initialize(); w.insert_many(json.load(open('fixtures/defects.json')))"
```

  Then run

```bash
python -m shift_monitor run-shift --shift C --warm-db data/warm.sqlite --recorded-response fixtures/recorded_responses/shift_C_2026-04-30.json
```

  Capture the shift output, the byte size of `data/hot_state.json`, and the defects returned vs the warm-tier total.

- [ ] **Organize evidence** into one folder per system, each with its test log and key artifact(s).
- [ ] **Complete the brief**: copy `reflection-brief-template.md` and answer every prompt, citing at least one of your own run artifacts per answer. Uncited answers do not meet the standard.

#### Verify Your Implementation

Run each scenario and confirm the output before submitting.

**Tests pass**

```bash
pytest tests/ -v   # run inside each system's own venv → 29, 30, 35, 33
```

**Agentic loop** — `python -m claims_intake.run --all` → `runs/<ts>/` with summary.md, traces/, queues/*.jsonl, escalations.jsonl; exit 0.

**Context strategy** — `python -m retail_context.run --all` → budget.json ≥50% reduction; eval.jsonl ≥5/6; control regresses on ≥1.

**Claude Code config** — `python -m ecommerce_team_config .` → OK, exit 0.

**Orchestrated shift** — `run-shift … --recorded-response …` → summary prints; hot_state.json updates, under ~5 KB; a line appends to shift_scratchpad.jsonl.

#### Writing the Brief

Two rules separate a passing brief from a generic one:

- **Cite your own artifacts.** Every answer references something only your runs produced — a run ID, a token count from budget.json, a claim outcome from summary.md, the size of hot_state.json, a trace line. An answer identical for every learner does not pass.
- **Synthesize across systems.** Part 2 asks you to connect two or more systems: locate the three layers, contrast deterministic enforcement with prompt guidance, compare context management within one conversation vs across sessions.

#### Submission Instructions

Confirm you have included:

- [ ] Passing test output for all four systems (29 + 30 + 35 + 33), each identifiable to its system
- [ ] System 1: `summary.md` + one trace showing per-turn `stop_reason`
- [ ] System 2: `budget.json`, `eval.jsonl`, `eval_control.jsonl`
- [ ] System 3: validator `OK` output + the `.claude/` structure
- [ ] System 4: shift output + `hot_state.json` size
- [ ] Evidence in one folder per system
- [ ] Completed `reflection-brief-template.md`, every answer citing a run artifact

Package the evidence folders and the brief together (e.g. one `.zip`) and submit.

#### How It's Evaluated

Your reviewer checks two things: that the evidence shows all four systems built, run, and passing tests; and that the brief is accurate and grounded in that evidence. Cited numbers are cross-checked against your artifacts.

Valid runs vary — token counts, turns, and outcomes differ by model and input. There is no single correct set of numbers. What matters is that your analysis fits the behavior *your* runs produced. See the project rubric in the classroom for full criteria and stand-out suggestions.

---

### Project Rubric

Use this project rubric to understand and assess the project criteria.

#### Building the Projects

| Criteria | Submission Requirements |
|----------|------------------------|
| Operate a stop_reason-driven agentic loop with integrated tools | Test output shows the agentic-loop system's suite passing (29 tests).<br><br>A run artifact shows claims processed end-to-end, each terminating in either a routing decision or an escalation.<br><br>At least one submitted trace shows turn-by-turn stop_reason values, with the loop continuing on tool_use and terminating on end_turn.<br><br>The reflection brief identifies, by file and function, where loop termination is decided, and names one anti-pattern the loop avoids. |
| Implement Layer 3 orchestration with tiered state, crash recovery, and session forking | Test output shows the orchestration system's suite passing (28 tests).<br><br>A run artifact shows a shift processed using a SQL-filtered slice of defects rather than the full history.<br><br>Submitted evidence shows the hot-state file remaining within its size budget (under ~5 KB) after a run.<br><br>The reflection brief explains the resume-vs-fresh recovery decision and the staleness threshold that drives it, and explains how a forked investigation stays isolated from the main state. |
| Engineer a context strategy that reduces token load while preserving answerability | Test output shows the context-strategy system's suite passing (17 tests).<br><br>A budget.json artifact shows the assembled context is at least 50% smaller than the raw baseline.<br><br>Evaluation results show the assembled context answers at least 5 of 6 evaluation questions.<br><br>The control-variant results (with the persistent facts block removed) show at least one question regressing relative to the full run.<br><br>The reflection brief explains which information was summarized, which was preserved verbatim, and why, citing the learner's own token numbers. |
| Criteria: Configure a Claude Code harness with hierarchy, path-scoped rules, commands, and skills | The configuration validator runs and reports a passing result (OK, exit code 0).<br><br>Test output shows the configuration system's suite passing (35 tests).<br><br>Submitted evidence shows a CLAUDE.md that uses @import to pull in modular standards.<br><br>Submitted evidence shows path-scoped rule files whose YAML frontmatter declares glob patterns, a project-scoped slash command, and a skill configured with context: fork and a read-only allowed-tools set.<br><br>The reflection brief explains why a path-scoped rule is preferred over a directory-level CLAUDE.md for conventions that span the codebase, and why the skill runs in a forked context. |

#### Verification

| Criteria | Submission Requirements |
|----------|------------------------|
| Verify each project against its automated test suite | Passing pytest output is submitted for all four systems (29 + 17 + 35 + 28 tests).<br><br>Each test log is identifiable to its system (file path or header visible).<br><br>The reflection brief names one behavior that a test suite guarantees which manual inspection of a single run would not reveal. |

#### Reflection & Synthesis

| Criteria | Submission Requirements |
|----------|------------------------|
| Defend architectural trade-offs in an evidence-grounded reflection brief | Every reflection answer cites at least one concrete artifact from the learner's own runs (a run ID, file path, token count, test count, or claim outcome).<br><br>The cross-project synthesis locates each of the three layers (Model, Harness, Orchestration) in a named file from at least one of the four systems.<br><br>The brief contrasts deterministic enforcement with prompt-based guidance, citing one example of each from the projects built.<br><br>The brief compares how context management appears in the context-strategy system versus the orchestration system, with cited numbers from both. |

#### Suggestions to Make Your Project Stand Out

- **Run the same system on two models.** Re-run projec 1 with `--model claude-sonnet-4-6` and compare turn counts, escalation rates, and cost against the Haiku baseline. Note where the stronger model changes routing behavior.
- **Break a system on purpose.** Temporarily strip the case-facts block in System 2, or feed System 1 a deliberately ambiguous claim, and document how the system degrades. Understanding failure modes is core to architecture.
- **Exercise the fork path end-to-end.** In System 4, fork the state to investigate two competing hypotheses about a defect cluster, then show both forks' scratchpads stayed isolated from the main stream.
- **Map a system to a new use case.** Pick a real-world product scenario you know and write a short note on which of the four systems you would reuse to implement it and why.
- **Personalize it.** Re-frame one system for an industry vertical you actually work in, and describe in the brief what would change about the tool set, the context strategy, or the state design.

---

## VIDEO TRANSCRIPTS — STATUS

All written course materials (concept pages, demos, exercises, and solutions) for **Lessons 1–16** are complete in this file, including the capstone project (Project Overview, Environment Setup, Project Instructions, and Project Rubric).

The project's **Task List** and **Submission Instructions** checklists render in the classroom as unchecked HTML checkboxes, which copy out of the page as empty text. Both were recovered from screenshots of the live page and are reproduced here as Markdown task lists.

## ✅ COMPLETE

**All 37 video transcripts are inserted in place**, each under a `#### Video Transcript` heading at the exact point in the lesson where it belongs. Nothing is outstanding.

- **18** were recovered from the `.srt` files under `Subtitles/M02`–`M13` (Lessons 2, 3, 4, 5, 6, 7, 10, 11, 12, 13).
- **19** were supplied separately for the four project modules (Lessons 8, 9, 14, 15), which had no subtitle files.

All were reflowed from cue-per-line into readable paragraphs — timestamps and cue numbers stripped, obvious speech-to-text garbles lightly corrected (e.g. "Cloud" → "Claude", "Pruna" → "pruner", "forged sub-agent" → "forked sub-agent", "12% team" → "12-person team", "val Dogson" → "eval.jsonl"). Wording, structure, and technical content are otherwise unchanged.

### Transcripts by lesson

| Lesson | Count | Source |
|--------|-------|--------|
| 2 | 2 | `.srt` |
| 3 | 2 | `.srt` |
| 4 | 2 | `.srt` |
| 5 | 2 | `.srt` |
| 6 | 1 | `.srt` |
| 7 | 2 | `.srt` |
| 8 | 4 | supplied |
| 9 | 5 | supplied |
| 10 | 2 | `.srt` |
| 11 | 2 | `.srt` |
| 12 | 1 | `.srt` |
| 13 | 2 | `.srt` |
| 14 | 5 | supplied |
| 15 | 5 | supplied |
| **Total** | **37** | |

### Full list

| Lesson | Video |
|--------|-------|
| 2 | Claude 4.5 Model Family |
| 2 | Trade-offs in the Claude 4.5 Model Family |
| 3 | Demo: Claude Model Selection |
| 3 | Solution: Claude Model Selection |
| 4 | The Perception-Reasoning-Action Loop |
| 4 | Components of an Agentic System |
| 5 | Demo: Design Agentic Workflows |
| 5 | Solution: Multi-agent Support Ticket Architecture |
| 6 | Claude Agent SDK |
| 7 | Demo (skills / sub-agents / plan mode) |
| 7 | Solution: Contract Standardizer |
| 8 | Project intro: Claims Intake Agent |
| 8 | Solution: Build the Agentic Loop |
| 8 | Solution: Tool Kit + Anti-Pattern Audit |
| 8 | Solution: Clarification and Escalation |
| 9 | Project intro: Context Engineering |
| 9 | Solution: Trim the lookup_order Response |
| 9 | Solution: Extract Case Facts |
| 9 | Solution: Compress Resolved Segments |
| 9 | Solution: Assemble the Engineered Context |
| 10 | Claude Code Platform Overview |
| 10 | Claude Code — Subagents and Skills |
| 11 | Demo: Configuring Claude Code for Multi-Agent Systems |
| 11 | Solution: Support Ticket System Configuration |
| 12 | Skills in Claude Agent SDK |
| 13 | Demo: Multi-Skill Email Analysis |
| 13 | Solution: JavaScript Code Reviewer |
| 14 | Project intro: Multi-Surface Monorepo Team |
| 14 | Solution: Compose Modular Configuration |
| 14 | Solution: /review Slash Command |
| 14 | Solution: /deploy-check Skill |
| 14 | Solution: Plan-Mode Decision Doc |
| 15 | Project intro: Multi-Shift Quality Monitoring |
| 15 | Solution: Tiered State Foundation |
| 15 | Solution: Push-Work-Down Pipeline |
| 15 | Solution: Crash Recovery |
| 15 | Solution: Fork State for Hypothesis Exploration |

### Two filename caveats

Both are noted inline where they occur:

- **Lesson 5's solution transcript** comes from a file named *"Solution Extended Thinking For Fraud Detection"* — a leftover label from another course. The content is the correct support-ticket architecture solution.
- **Lesson 7's demo transcript** is a Claude Code walkthrough (skills, sub-agents, plan mode), not the Document Summarizer demo the page describes. This mismatch exists in the source course, not in this compilation.

### Two source truncations

Also noted inline:

- The Lesson 8 demo page *"Tools Are the Agent's API"* cuts off mid-word at "the erro".
- The Lesson 9 demo snippet for `compress()` is missing its closing parenthesis; it has been closed so the sample parses.

### Test counts contradict themselves in the capstone

Reproduced as written, not reconciled. The project states two different sets of expected test counts:

| Where | System 1 (loop) | System 2 (context) | System 3 (config) | System 4 (orchestration) |
|-------|-----|-----|-----|-----|
| Deliverables, Environment Setup, Task List, Submission Instructions | 29 | **30** | 35 | **33** |
| Project Rubric (both the per-criterion counts and the Verification total) | 29 | **17** | 35 | **28** |

Systems 1 and 3 agree at 29 and 35. Systems 2 and 4 do not. The instructions and the rubric disagree with each other, and the rubric is internally consistent within itself. Since the rubric is what a reviewer grades against, treat 17 and 28 as the counts under assessment — but the discrepancy is in the source course, so verify against whatever your own suites actually report.

### One typo left as-is

The first stand-out suggestion reads "Re-run projec 1" (missing the *t*).

### One page not captured

The project has a **Project Workspace** page between Environment Setup and Project Instructions. It was not included in the source paste. Based on the equivalent pages elsewhere in this program it is a workspace-launcher widget rather than instructional content, so nothing was written for it rather than guessing at its wording.


