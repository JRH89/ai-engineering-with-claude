# MCP In Action — Complete Course Materials

---

## LESSON 1: Introduction to MCP in Action

### Video Transcript

Hey, everyone, and welcome to the course on Model Context Protocol, or MCP. We're going to take a deep dive into the AI world's hottest new protocol.

You've most likely come across MCP. And if you're like me, you probably have many questions. Who writes these MCP servers, and what's the point? Is this just another fancy name for an API? What's the difference between MCP servers and LLM tools? We'll answer all these questions and more.

By the end of the course, you'll be able to understand why MCP was built in the first place and then open sourced; how MCP standardizes the interface between AI applications and data sources; what the main components of the MCP ecosystem are; and how to build your own MCP servers and clients. We have a lot to go over, so let's get started.

Imagine you're a product engineer at a real estate company, and you're responsible for building a web application that lets users search for available listings from your company's portfolio. You have an idea: expose a natural language query interface so users can make more advanced queries. Like, "show me all the properties that are within one mile of a grocery store, within the allowed zone of a public elementary school, rated at least seven out of ten, in a registered historical district, over 100 years old, and have two bedrooms and two bathrooms, for under one million dollars."

What would you have to do to enable this? You know an LLM can help translate the user's question into a set of queries — some for your company's proprietary data, and others for an online search engine. However, the LLM alone cannot access your company's data or the internet.

But you've heard of LLM tools before. So you think, if only you can make a set of tools to interact with these external data sources, you will be set. That would be a great idea. You can develop a tool to call the Firecrawl API to search the web, and another tool to query your company's Google Sheets for relevant listings. This approach would work great.

But what if I told you that the tools already exist, and were written by the application developers themselves? All you have to do is just call them. Not only does this help you, but it helps all the users who have similar use cases. Now, everyone is using the same standard and singing from the same song sheet.

A few weeks later, you overhear your colleague in the Human Resources department expressing the need for an AI application to help them with their year-end reviews. They're concerned about having to sift through multiple Google Sheets from quarterly reviews and consolidate them into a single review template. Another engineer suggests building a tool to query Google Sheets and using an LLM to summarize the quarterly reviews. You realize there's no need to build this tool, because they can also use the Google Sheets MCP server. You've just saved them hours of development work, and they're very grateful.

This scenario should help you begin to understand the problem MCP is solving and the power of a standardized solution. Now that we've set the stage, let's get into more specifics.

---

### Welcome to MCP in Action

An LLM on its own is stuck. It can't read your files. It can't call your API. It can't look up a row in your database. It knows only what it was trained on.

The Model Context Protocol, or MCP, fixes that. MCP is a standard way to connect an AI application to the tools, data, and systems it needs. You write one connection to a tool, and any AI application that speaks MCP can use it.

This course teaches you MCP by building with it.

#### What you'll learn

You'll start with how MCP works. MCP has three parts: a host, a client, and a server. You'll see what each part does and how the parts talk to each other.

Then you'll go deeper. You'll learn the features a server offers: tools, resources, and prompts. You'll learn the features a client offers: roots, sampling, and elicitation.

After that, you build. You'll write your own MCP server. You'll connect a server to an agent built with the Claude Agent SDK. You'll add custom tools of your own. You'll set up governance so an agent is safe to run at a real company.

#### What you'll build

You build with your own hands the whole way. A few of the things you'll make:

- A calculator server any AI application can call.
- An agent that reviews code and reports what's wrong.
- An inventory agent for a retail chain.
- A governance layer that blocks leaked secrets and logs every tool call.

You finish with **PriceScout**, a project of your own. PriceScout is an agentic analyst. You ask it about a competitor's prices, and it goes and finds them, then reasons over what it found.

#### Python and TypeScript

Some lessons use Python. Some use TypeScript. This is on purpose.

MCP is a protocol, not a library. It works the same in every language. A server written in Python can serve a client written in TypeScript, and neither side has to care. You'll see this yourself in the PriceScout project: a Python client talks to a server run with Node.js.

So the language changes, but the ideas don't. The Claude Agent SDK lessons use TypeScript, because that's where the SDK is strongest. The server and project lessons use Python. You don't need to be fluent in both. If you can read basic code in each, you're ready.

Let's get started.

---

### Prerequisites

Before starting this course, you should be comfortable with the following. You don't need to be an expert in any of them — a working familiarity is enough.

#### Programming

- **Python.** You can read and write basic Python, including functions, classes, and async/await. Most of the exercises and both hands-on projects are in Python.
- **TypeScript (helpful, not required).** A few lessons — integrating MCP servers and building custom tools with the Claude Agent SDK — are in TypeScript. You should be able to read basic typed TypeScript (async/await, modules, typed function signatures). You do not need to be fluent.
- **Package tooling.** The TypeScript lessons use Node.js and npm; the Python projects use uv (a fast drop-in for pip and venv). You can install dependencies and run scripts.

#### Tooling

- **Command line.** You're comfortable running commands in a terminal (macOS, Linux, or WSL on Windows).
- **Git.** You can clone a repo, create branches, and commit changes.
- **A code editor** such as VS Code.

#### AI concepts

- General experience using an LLM (Claude, ChatGPT, or similar) as a user. You don't need prior experience building with LLMs — that's what this course teaches.
- Basic understanding of APIs (requests, responses, API keys).

---

### Course Resources, Workspaces, and Repositories

This course gives you two tools: a Claude API key and Claude Code. Both can be used in the Vocareum workspace. Feel free to install and configure whatever dependencies in the Vocareum Workspace you need.

#### Your resources

- **A Claude API key.** Your key starts with `voc-`. It works through Vocareum's proxy. You'll see how to use it on the following pages.
- **Claude Code.** Claude Code is Anthropic's coding agent. It runs in the terminal inside your Vocareum workspace. The workspace already has your key loaded, so Claude Code works as soon as you open it.

Claude Code runs in the Vocareum workspace. You can use the provided Claude API key in the Vocareum workspace or locally.

#### The course repositories

The code for this course lives in three GitHub repositories:

- **cd14712-exercises** (opens in a new tab): the exercises you'll work through.
- **cd15828-Claude-AI-MCP-in-Action** (opens in a new tab): course project code.
- **Agentic Engineering with Claude Course** (opens in a new tab)

To use Claude Code across all the course code at once, clone the three repositories into the Vocareum workspace or locally.

#### Clone the repositories

**1. Open a terminal.** In the Vocareum Claude Code workspace, click Terminal > New Terminal from the top menu.

**2. Clone the three repositories.** Run these commands one at a time:

```bash
git clone https://github.com/udacity/cd14712-exercises.git
git clone https://github.com/udacity/cd15828-Claude-AI-MCP-in-Action.git
git clone https://github.com/udacity/cd14715-claude-code-classroom.git
```

Each command downloads one repository into a folder of the same name. The repositories are public, so you don't need to log in.

**3. Check what you have.** List the folders to confirm all three are there:

```bash
ls
```

#### Start Claude Code with the course code

Move into the repository you want to work in, then start Claude Code:

```bash
cd cd15828-Claude-AI-MCP-in-Action
claude
```

Claude Code now sees every file in that folder. Ask it to explain a file, find where something is defined, or help you finish an exercise.

To work in a different repository, exit Claude Code, `cd` into the other folder, and run `claude` again.

#### Keep the code up to date

If a repository changes during the course, get the latest code. Move into the folder and run:

```bash
git pull
```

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

## LESSON 2: MCP Fundamentals

### Why MCP?

Let's look at the motivation behind MCP and address some common questions or confusion about why this protocol is necessary in the first place.

We'll begin by discussing the limitations of LLMs and traditional AI systems, how adding context solves these limitations and how MCP facilitates and standardizes the process of adding this context.

#### Video Transcript

In this next section, we'll look at the motivation behind MCP and address some common questions or confusion about why this protocol is necessary in the first place. We'll begin by discussing the limitations of LLMs and traditional AI systems, how adding context solves these limitations, and how MCP facilitates and standardizes the process of adding this context.

When it comes to building AI applications that leverage LLMs, developers should be aware of a few key limitations. LLMs are limited by their training data, both in terms of diversity and date coverage. LLMs don't have access to real-time information. LLMs don't have access to specialized tools, limiting their ability to act on a plan. Most importantly, LLMs don't have access to the external world.

The consequence for AI application developers is that the LLM driving their application is unable to provide relevant, accurate, and helpful responses in specialized environments. For example, if you wanted to integrate an LLM into a customer support chatbot, and a user asks "when will my package be delivered?", the LLM will likely respond with something like "I don't have access to your company's delivery database to check on that for you."

Back in June 2023, OpenAI released function calling as a new way to reliably connect the model's capabilities with external tools and APIs. Since then, this capability in OpenAI's models, as well as other LLMs, has extended beyond calling user-defined functions or common APIs. Now, when we think of an LLM calling tools, it can include web search, file search, image generation, code interpreter, and computer use. However, this actually led to some redundancy, as we will see in the next few slides.

As tool use became more popular as a way to resolve LLM limitations, a couple of problems arose. The first problem was that many AI application developers began developing their own custom integrations between the same LLMs and the external world. For example, 100 developers realizing they needed OpenAI models to connect to Salesforce resulted in 100 different OpenAI-to-Salesforce connectors.

The second problem was that developers found themselves building a new integration for every model provider, since each provider had a slightly different way of integrating with the external world. This included custom prompt logic, custom tool calls, and custom implementations to make that specific provider's integration work.

These problems led to the canonical M-by-N integration problem, which describes the challenge of connecting M different AI applications to N different external tools. For every application, a custom integration was required. In this example, if you built three AI applications and you wanted each application to connect to Atlassian for project management, AWS for cloud infrastructure, and GitHub for code versioning, you would need to build these three integrations for each AI application, leaving you with nine custom integrations.

Thankfully, the smart folks at Anthropic were experiencing this problem firsthand. They developed an internal protocol to standardize the bridge between AI applications and external capabilities. When they realized how useful this tool was, they decided to open source it in November 2024. While their focus was on helping Claude Desktop users connect their applications to external data, business tools, and development environments, it quickly became the standard protocol across the entire AI world.

Instead of an M-by-N integration setup, MCP enables an M+N setup. If you have three AI applications and three tools, you only need six integrations, as each AI application can reuse the same connection to each tool rather than having to create its own connection. In the same example we saw before, you would first build MCP connections to each of the three tools, and then reuse these connections for each application. Now, you only need to build three integrations, one from each application to MCP, plus the three tool connections, totaling six integrations instead of nine.

The result of using MCP to build AI applications is a much simpler and more reliable way to connect AI applications to the external world.

#### LLM Limitations

When it comes to building AI applications that leverage LLMs, developers should be aware of a few key limitations:

- LLMs are limited by their training data, both in terms of diversity and data coverage
- LLMs don't have access to real time information
- LLMs don't have access to specialized tools, limiting their ability to act on a plan
- Most importantly, LLMs don't have access to the external world

The consequence for AI application developers is that the LLM driving their application is unable to provide relevant, accurate and helpful responses in specialized environments.

For example, if you wanted to integrate an LLM into a customer support chat bot, and a user asks, "when will my package be delivered?" The LLM will likely respond with something like "I don't have access to your company's delivery database to check on that for you."

#### The Rise of Function Calling

Back in June 2023, OpenAI released function calling as a new way to reliably connect the models capabilities with external tools and APIs.

Since then, this capability in OpenAI's models, as well as other LLMs, has extended beyond calling user defined functions or common APIs.

Now, when we think of an LLM calling tools, it can include:

- Web search
- File search
- Image generation
- Code interpreter
- Computer use

However, this actually led to some redundancy, as we will see in the next few slides.

#### The Integration Problem

As tool use became more popular as a way to resolve LLM limitations, a couple of problems arose.

The first problem was that many AI application developers began developing their own custom integrations between the same LLMs and the external world. For example, 100 developers realizing they needed Open AI models to connect to Salesforce resulted in 100 different OpenAI to Salesforce connectors.

The second problem was that developers found themselves building a new integration for every model provider, since each provider had a slightly different way of integrating with the external world. This included custom prompt logic, custom tool calls and custom implementations to make that specific providers integration work.

These problems led to the canonical M by N integration problem. Which describes the challenge of connecting different AI applications to N different external tools. For every application, a custom integration was required.

In this example, if you built three AI applications and you wanted each application to connect to:

- Atlassian for project management
- AWS for Cloud infrastructure
- GitHub for code versioning

You would need to build these three integrations for each AI application, leaving you with nine custom integrations.

#### MCP: The Solution

Thankfully, the smart folks at Anthropic were experiencing this problem firsthand. They developed an internal protocol to standardize the bridge between AI applications and external capabilities.

When they realized how useful this tool was, they decided to open source it in November 2024. While their focus was on helping Claude Desktop users connect their applications to external data, business tools, and development environments, it quickly became the standard protocol across the entire AI world.

Instead of an M by N integration setup, MCP enables an M+N setup.

If you have three AI applications and three tools, you only need six integrations. As each AI application can reuse the same connection to each tool, rather than having to create its own connection.

In the same example we saw before, you would first build MCP connections to each of the three tools, and then reuse these connections for each application. Now, you only need to build three integrations, one from each application to MCP, plus the three tool connections, totaling six integrations instead of nine.

The result of using MCP to build AI applications is a much simpler and reliable way to connect AI applications to the external world.

#### Resources

- MCP Documentation

---

### Core Concepts of MCP

Now that we've gone over the reasons why the Model Context Protocol was created, we're ready to see it in action.

However, before your first use case walk through, I'll briefly introduce the core concepts of MCP to build some intuition behind what you'll see.

Let's go!

#### Video Transcript

Now that we've gone over the reasons why the Model Context Protocol was created, we're ready to see it in action. However, before your first use-case walkthrough, I'll briefly introduce the core concepts of MCP to build some intuition behind what you'll see. After the walkthrough, we'll spend more time on each of the three components. Let's go.

The Model Context Protocol is made up of three main components. Let's start with the server, since this is likely the component you're most familiar with. The server is an external program that exposes capabilities the AI model can use to be more useful to the user. For example, Google Sheets' MCP server exposes capabilities such as getting sheet data, adding columns, updating cells, etc. However, the MCP server doesn't just expose tools. It actually has a few other capabilities, as we will see later.

The next component you're likely familiar with is the host, although you've probably never thought about AI applications in this way. The host is the user-facing application that users directly interact with, such as Claude Desktop, ChatGPT, Windsurf, or Cursor. The host's main job is to orchestrate the overall flow: receiving user queries through Claude Desktop, for example, processing the query through the selected LLM, such as Claude Sonnet 4.5, and initiating connections to MCP servers when appropriate.

The last component is the one you're likely the least familiar with, because it happens in the background, and it's called the client. The client is the hidden component within the host application that manages the communication with a specific MCP server. The client acts as an intermediary between the host and the server, and is therefore responsible for the nitty-gritty details of the communication protocol.

> **Note:** The list of MCP hosts mentioned in the video is different from what is explained in the text below. The list shown in the video is not mentioned in the text.
>
> The MCP hosts listed in the video are:
>
> - Claude Desktop
> - IDE
> - AI Tools

#### The Three Main Components

The Model Context Protocol is made up of three main components.

##### 1. The Server

Let's start with the server. Since this is likely the component you're most familiar with.

The server is an external program that exposes capabilities the AI model can use to be more useful to the user. For example, Google Sheets' MCP server exposes capabilities such as:

- Getting sheet data
- Adding columns
- Updating cells
- And more

However, the MCP server doesn't just expose tools. It actually has a few other capabilities, as we will see later.

##### 2. The Host

The next component you're likely familiar with is the host. Although you've probably never thought about AI applications in this way.

The host is the user-facing application that users directly interact with, such as:

- Claude Desktop
- Chat GPT
- Windsurf
- Cursor

The host's main job is to orchestrate the overall flow, receiving user queries through Claude Desktop, for example, processing the query through the selected LLM, such as Claude Sonnet 4.5, and initiating connections to MCP servers when appropriate.

##### 3. The Client

The last component is the one you're likely the least familiar with because it happens in the background, and it's called the client.

The client is the hidden component within the host application that manages the communication with a specific MCP server. The client acts as an intermediary between the host and the server, and is therefore responsible for the nitty-gritty details of the communication protocol.

#### Resources

- Model Context Protocol Documentation (opens in a new tab)
- MCP Official Blog (Further Reading) (opens in a new tab)
- MCP Specification on GitHub (Documentation)

---

### MCP Case Studies

You may be wondering, how is MCP actually used in the world?

I'm here to tell you that in the last year since the Model Context Protocol was developed, literally hundreds of production-ready MCP servers have been developed and are ready for you to use immediately.

All you have to do is:

- Run the server's Python script, or
- Use a host to call the MCP server

#### Video Transcript

You may be wondering, how is MCP actually used in the wild? I'm here to tell you that in the last year since the Model Context Protocol was developed, literally hundreds of production-ready MCP servers have been developed and are ready for you to use immediately. All you have to do is run the server's Python script, or use a host to call the MCP server. Hosts, as we saw, include Claude Desktop, Claude Code, VS Code, Cursor, and any of your favorite IDEs. Let's see some of these in action.

Supabase is an open-source tool that comes with a full PostgreSQL database. Supabase has a great MCP server that offers many tools for interacting with your database. When you connect a host of your choice to the Supabase MCP server, you can use natural language to interact with your database. For example, if you hook up Claude Desktop to your database of sales data, you can ask a question like, "what was my highest performing product last year?" Claude Desktop will use a Claude model of your choice to decide which tool to call in order to answer your question. The Supabase MCP server offers a tool called Execute SQL, which works great, as LLMs are adept at generating SQL queries based on natural language text. Once the SQL query has been defined, it can be passed to the tool call, which will execute the query on the database side. When the result is ready, it can be passed back to the user to answer their question.

Another useful application for MCP servers is interacting with file systems and code repositories. For example, GitHub offers an MCP server for interacting with your code repositories. A useful workflow would be connecting your IDE of choice to the GitHub MCP server, so you can interact with your remote GitHub repositories using natural language queries. You can ask questions like, "when was this class last changed?" "What pull request was it part of?" This brings your development process to an entirely new level.

A third real-world application of MCP servers is connecting hosts to business and productivity software, such as Slack, Notion, or Google Drive. All three of these software companies offer robust, production-ready MCP servers that you can easily connect Claude Desktop to. You can ask Claude Desktop to summarize a document stored on Google Drive or find a relevant conversation in Slack. As a user, you don't need to know at all how these MCP servers are working, as they're all connected to the host in a seamless fashion.

The last real-world application of MCP that we will cover is using MCP in agentic workflows. These are workflows that allow the LLM to work on behalf of the user to answer a question by choosing a path, backtracking if necessary, and arriving at an answer. As the LLM and the agent decides which path to take, it may decide to call a function in order to retrieve context for the conversation or perform an action on behalf of the user. When the LLM decides it needs to call a tool, it can now find and use tools exposed by MCP servers that clients are connected to. Since multiple clients can connect to multiple servers, the LLM has many options for which tool to use.

One benefit of using MCP servers and their tools is that the agent does not need to deal with diverse implementations of different LLMs and how they choose to call tools. Since the interface with MCP servers is defined in the protocol itself, there is no custom implementation required. This makes building agents a joy.

Let's see one actual use case of building an agent connected to MCP servers. Let's take an example of a company we will call PermitNow. The company's purpose is to help users apply for different residential permits for their home construction projects. Permits are often required to perform renovations such as building a new kitchen, constructing a garage, or moving the location of a stairway.

Currently, PermitNow has a long question-driven flow that attempts to ask users all the questions necessary to apply for the permit. These flows have many divergent paths and are all hard-coded in their code base using business logic. The main challenge with this workflow is that the user has to complete lengthy questionnaires to get to the final step where the company is ready to submit their permit. This lengthy process ends up causing very high conversion rates as users get frustrated and abandon the process.

One of the developers at PermitNow has an idea that they can replace the lengthy questionnaire with an agent. Instead of the standard questionnaire interface, the agent will offer a chat interface to ask users relevant questions and choose the correct path based on the user's answers. Each step of the process can be converted into an API call, and each API call can be converted to an MCP server.

For example, an MCP server can be created for each of the steps along the process. First, a permit database MCP server can be created, which includes tools for querying permit requirements by location, project type, and property details. Next, a document generation MCP server can be built, which includes tools for creating permit applications, generating required forms, and assembling submission packages. Lastly, we can create a municipal API MCP server, which includes tools for interfacing with city and county permit systems, checking application status, or retrieving fee schedules.

This architecture allows the agent to dynamically gather information through natural conversation while making real-time API calls to validate requirements, check constraints, and guide users toward the correct permit path. Instead of forcing users through a rigid form, the agent can ask contextual follow-up questions like, "I see you're planning a deck addition. Will this be attached to your existing structure?", immediately validate zoning compliance, or suggest alternative approaches based on the responses. Each MCP server operates independently, making the system modular and allowing different teams to maintain their respective services while the agent orchestrates the entire permit discovery process.

Hosts, as we saw, include:

- Claude Desktop
- Claude Code
- VS Code
- Cursor
- And any of your favorite IDEs

Let's see some of these in action.

#### Case Study #1: Supabase - Database Interactions

Supabase is an open-source tool that comes with a full PostgreSQL database. Supabase has a great MCP server that offers many tools for interacting with your database.

When you connect a host of your choice to the Supabase MCP server, you can use natural language to interact with your database.

##### Example Workflow

For example, if you hook up Claude Desktop to your database of sales data, you can ask a question like:

*"What was my highest performing product last year?"*

Claude Desktop will:

1. Use a Claude model of your choice to decide which tool to call
2. The Supabase MCP server offers a tool called Execute SQL
3. LLMs are adept at generating SQL queries based on natural language text
4. Once the SQL query has been defined, it can be passed to the tool call
5. The query executes on the database side
6. When the result is ready, it can be passed back to the user to answer their question

#### Case Study #2: GitHub - Code Repository Management

Another useful application for MCP servers is interacting with file systems and code repositories.

For example, GitHub offers an MCP server for interacting with your code repositories.

##### Example Workflow

A useful workflow would be connecting your IDE of choice to the GitHub MCP server, so you can interact with your remote GitHub repositories using natural language queries.

You can ask questions like:

- *"When was this class last changed?"*
- *"What pull request was it part of?"*

This brings your development process to an entirely new level.

#### Case Study #3: Business & Productivity Software

A third real-world application of MCP servers is connecting hosts to business and productivity software, such as:

- Slack
- Notion
- Google Drive

All three of these software companies offer robust production-ready MCP servers that you can easily connect Claude Desktop to.

##### Example Queries

You can ask Claude Desktop to:

- Summarize a document stored on Google Drive
- Find a relevant conversation in Slack

As a user, you don't need to know at all how these MCP servers are working—they're all connected to the host in a seamless fashion.

#### Case Study #4: Agentic Workflows

The last real-world application of MCP that we will cover is using MCP in agentic workflows.

These are workflows that allow the LLM to work on behalf of the user to answer a question by:

- Choosing a path
- Backtracking if necessary
- Arriving at an answer

##### How It Works

As the LLM and the agent decides which path to take, it may decide to call a function in order to:

- Retrieve context for the conversation
- Perform an action on behalf of the user

When the LLM decides it needs to call a tool, it can now find and use tools exposed by MCP servers that clients are connected to.

Since multiple clients can connect to multiple servers, the LLM has many options for which tool to use.

##### Benefits

One benefit of using MCP servers and their tools is that the agent does not need to deal with diverse implementations of different LLMs and how they choose to call tools. Since the interface with MCP servers is defined in the protocol itself, there is no custom implementation required.

This makes building agents a joy.

#### Detailed Case Study: PermitNow

Let's see one actual use case of building an agent connected to MCP servers.

##### The Company

Let's take an example of a company we will call PermitNow. The company's purpose is to help users apply for different residential permits for their home construction projects.

Permits are often required to perform renovations such as:

- Building a new kitchen
- Constructing a garage
- Moving the location of a stairway

##### The Problem

Currently, PermitNow has a long question-driven flow that attempts to ask users all the questions necessary to apply for the permit. These flows have many divergent paths and are all hard-coded in their codebase using business logic.

The main challenge with this workflow is that the user has to complete lengthy questionnaires to get to the final step where the company is ready to submit their permit.

This lengthy process ends up causing very high conversion rates as users get frustrated and abandon the process.

##### The Solution: MCP-Powered Agent

One of the developers at PermitNow has an idea that they can replace the lengthy questionnaire with an agent.

Instead of the standard questionnaire interface, the agent will offer a chat interface to ask users relevant questions and choose the correct path based on the user's answers.

##### Architecture

Each step of the process can be converted into an API call, and each API call can be converted to an MCP Server. For example, an MCP server can be created for each of the steps along the process:

**1. Permit Database MCP Server**

Includes tools for:

- Querying permit requirements by location
- Querying by project type
- Querying by property details

**2. Document Generation MCP Server**

Includes tools for:

- Creating permit applications
- Generating required forms
- Assembling submission packages

**3. Municipal API MCP Server**

Includes tools for:

- Interfacing with city and county permit systems
- Checking application status
- Retrieving fee schedules

##### How It Works

This architecture allows the agent to dynamically gather information through natural conversation while making real-time API calls to:

- Validate requirements
- Check constraints
- Guide users towards the correct permit path

Instead of forcing users through a rigid form, the agent can ask contextual follow-up questions like:

*"I see you're planning a deck addition. Will this be attached to your existing structure?"*

The agent can immediately:

- Validate zoning compliance
- Suggest alternative approaches based on the responses

##### Benefits

Each MCP server operates independently, making the system modular and allowing different teams to maintain their respective services while the agent orchestrates the entire permit discovery process.

#### Summary

MCP is being used in the world across many domains:

- **Database operations** (Supabase)
- **Code management** (GitHub)
- **Business productivity** (Slack, Notion, Google Drive)
- **Agentic workflows** (PermitNow and many others)

The common thread is that MCP provides a standardized way to connect AI applications to external capabilities, making development faster and more reliable.

---

### Your First MCP Interaction: Use Case Walkthrough

The best way to understand the power of MCP is to see it in action.

If you have access to an Indeed (opens in a new tab) account and Claude Desktop (opens in a new tab), and you want to try this use case for yourself, instructions are below.

#### Video Transcript

The best way to understand the power of MCP is to see it in action. Let's say you're in the job market for an ML Engineer position in Denver, Colorado. Your typical process is to search for positions on Indeed, scan the job descriptions, and if one checks off all your requirements, add it to a list and then go back later and apply for each job. Of course, you could manually go to Indeed and perform this search, but it would take a while to find all the postings, read through each one, check the posting against your criteria, and then apply.

Instead, you want to use Claude Desktop as a job search assistant. Since Claude Desktop is an MCP-compatible AI application, you can leverage MCP servers within the application. When combined with the LLM — Claude Sonnet 4.5, for example — you have a very powerful and easy-to-use assistant.

There are two MCP servers that will help us here: the Indeed MCP server and the Gmail MCP server. These servers have already been created and standardized for reliability and comply with the Model Context Protocol. All we have to do is enable them on Claude Desktop, the host, and the client will initiate connections to the servers when the LLM determines a tool should be called. Let's see this in action.

Hey, everyone, let's go through this actual example that we just discussed. The first step is opening up Claude Desktop. Claude Desktop can be installed online and it is pretty easy to get going and create an account. Once you have an account created, you'll see this screen. This is the main chat screen that you're probably all very familiar with at this point.

What we're going to do is look at some of the features here. Specifically, this icon right here that says "Search and tools." If I click this, I'm going to see a list of all of the MCP servers that I've set up, and you have the ability to toggle these servers on or off.

Now, let's say I want to create a new server, or as Claude Desktop calls it, a new connector. If you remember the setup of the problem, I want to establish two new external connectors that are going to help us build this job search assistant. The first connector is Indeed, and the second connector is Gmail. You can see all the connectors here. They look like an app store, and instead of apps, it's MCP servers, and you can enable any of these connectors. Once enabled, you'll be able to see all the tools that that particular connector will give you access to, as well as resources and prompts if they're available.

Let's scroll down here until we find Indeed. Let's just click on it for a second. You'll see a brief description of the purpose for this connector, what the tools are, and who the developers are. Notice that this is developed directly from Indeed. It's a production-ready server. Some of them are produced by individuals, and you'll want to just make sure that there's nothing nefarious in there, or that it's going to work as intended.

What I'm going to do is connect this connector. It's going to ask me if I want to grant access to Indeed. In another window, it's going to confirm that Claude Desktop can access my Indeed account. You'll need an Indeed account in order to go through this exercise. On another screen, I'm just going to grant Indeed access through this OAuth page, and now you'll see on Claude Desktop, I'm officially connected.

When I click this icon again, you'll see that this Indeed connector has now showed up. I can toggle this on or off, and if it's on, then it tells Claude that when I'm interacting with the chat, it may use any tools that are available from any connector that's been enabled. If I click the arrow here, I'll see the two tools that are enabled by the MCP server, or the connector. Notice, I don't have to know anything about these tools. They're pretty self-explanatory, I think, in this case. I don't have to know anything about the implementation of how these tools are built. I just want to enable them, and by default, they're both enabled.

Now let's go back to our example here. We want to create this job search assistant. We said we want to enable two connectors. The first one was Indeed, and the second one was Gmail. Of course, Gmail is going to require an authorization. This is important, that the user authorizes access to Gmail. I'm going to hit continue. Again, in another screen, it's going to say, "Do you want to authorize Gmail?", and I'm going to hit continue. I'm going to have to log in on my email. This is again happening on another screen. I'm going to grant Claude access.

Once that's done, you'll see that Claude Desktop reloaded. If I open this up again, you'll see that the Gmail search has been enabled. Now we have a bunch of tools, but I'm only interested in Indeed and Gmail. Let's just disable the other ones that are not relevant for this exercise.

Notice, these connectors all have icons next to them. There are basically two connectors. If I hit "Add connector" again, you can see that some are available through the web. Usually these connectors will require authorization. Then there's another connector, or extension, and these actually operate on your laptop or your machine directly. For example, the file system extension — that allows Claude to access your file system. If you want to ask Claude about files on your laptop, this will enable you to do that.

Let's close this out, and now that we've set up both the connectors, let's actually go through the exercise that we want to show. The first thing I want to do is pass in this prompt, and I have the prompt ready. I'm going to paste it in here. I say, "Can you search Indeed" — I'm going to specify that I want Claude to use this connector — "for ML Engineer jobs in Denver, Colorado," which is where I'm based, "that have the word MCP in the job description," and then I want Claude Desktop to help us compose a draft email to myself with the job URLs.

You'll see in a minute or two, this particular Gmail connector doesn't actually have the ability to send emails, for a good reason. It actually is more for searching your emails that you've already received. But for this purpose, all I want it to do is recognize who I am and what my email address is. Then it's going to give us a draft email.

Let's go ahead and click this. I'm going to use the default model, which is Sonnet 4.5. Let's see how this goes.

Immediately, Claude indicates to us that in order to answer the question, it thinks it should use the job search tool from the Indeed MCP server, or the Indeed connector. You can see what the request parameters are. It's going to search for this keyword, search, location, and country code. Then most importantly, it's going to confirm that I actually want this to happen, and the user can click "Allow always" or "Allow once." Otherwise, it will not be able to execute that command. Let's hit "Allow once."

Interestingly, the first time we searched "ML Engineer," there was an error. I'm not sure why that error happened, but thankfully, Claude retried the query, and it was able to find relevant jobs. Inside this box, I can see what jobs were returned when we queried Indeed with those search parameters in this dictionary above. The formatting isn't great, but I can see here there's a job title called Senior AI ML Engineer at a company called ARCA Group. There's another one here at a company, Deloitte, for a job title, Physical AI and Robotics Specialist. It looks like there's a third job here, which is at a company called MUTUAL GROUP, and the job title is Senior AI Engineer. Overall, it returned three different jobs.

Now, the second step is Claude is asking us if we are going to grant access to actually check each job's description for MCP. These are not guaranteed to have that search term that we requested, MCP. All it did was query Indeed job listings for jobs that follow these parameters. The next step is going to actually read the job descriptions and check for the presence of that keyword. We're going to say "Allow once" again. It's going job by job, and the second tool that Indeed has available is this get_job_details, which references a job ID. Let's just put "Allow always" just for the sake of this exercise.

It searched the ARCA Group, and then it searched another job, which is from Prologis. It says that it found one job that mentions MCP. "Let me continue checking the others." It's automatically checking the jobs because I allowed it to check without my explicit approval. It's going through a few more jobs. You'll notice it's checking a lot of jobs here. We're probably on the ninth or tenth job. We probably should have indicated a maximum number of jobs we wanted to check for. Just because we want to demonstrate this process and see the result, let's just stop it here.

We can say, "Thanks for retrieving jobs for me. Can you work on the draft email now with the relevant job postings?" What we see here is that Claude was able to read the job descriptions, find the ones that mention MCP, and then format a nice email that we can send to ourselves. Remember, it's not going to actually send that email, but it's an email that we can send to ourselves, and it has the relevant information about the jobs and it has the link to actually apply to that job.

In this example, we saw that Claude did not originally have the context that it needed. When it was trained, it does not have up-to-date information. For example, this job was posted on October 3rd, which was nine days ago. In order to provide us with an up-to-date, relevant answer, it actually had to go through the process of calling these MCP tools, bringing in the external world into the present context, and then use that in order to answer my question.

The email — knowing that it can't actually send emails, let's see what it does just the same. "Can you send an email to myself with that information?" It says, "I can't send this email on your behalf." We knew that already. But let's just see it actually pinging the Gmail MCP server so that we can know that it's actually leveraging that connector. It says, "Would you like to retrieve your email address from your Gmail profile, so you have it handy? Or if you'd prefer, I can format the email content differently." Let's say yes, retrieve the email address from my Gmail profile.

Now you can see that it actually read the profile, and your email address is gordon@..., which is correct, and that's because I authenticated with Gmail to Claude Desktop, and it actually has some statistics about my inbox. Apparently I have 96,000 total messages and 82,000 total threads, which is a lot.

That's it. We've seen how MCP can be utilized to bring in context to the LLM. We saw how easy it was to distill many job postings into the relevant ones and then get to the point where we can have the draft email. The last step is now draft an email to this email address. This is something that we can just copy and paste over to Gmail and send it directly. You can see it's the same information from before. It's just to Gordon from Gordon, and now I can copy this entire email and paste it into Gmail. That's it for this demo. Thanks for watching.

#### The Scenario: Job Search Assistant

Let's say you're in the job market for an ML Engineer position in Denver, Colorado.

Your typical process is to:

1. Search for positions on Indeed
2. Scan the job descriptions
3. If one checks off all your requirements, add it to a list
4. Go back later and apply for each job

Of course, you could manually go to Indeed and perform this search, but it would take a while to find all the postings, read through each one, check the posting against your criteria, and then apply.

#### Using Claude Desktop as a Job Search Assistant

Instead, you want to use Claude Desktop as a job search assistant. Since Claude Desktop is an MCP-compatible AI application, you can leverage MCP servers within the application.

When combined with the LLM (Claude Sonnet 4.5, for example), you have a very powerful and easy-to-use assistant.

#### The MCP Servers We'll Use

There are two MCP servers that will help us here:

1. **Indeed MCP Server** - For searching and retrieving job listings
2. **Gmail MCP Server** - For email operations

These servers have already been created and standardized for reliability and comply with the Model Context Protocol. All we have to do is enable them on Claude Desktop (the host), and the client will initiate connections to the servers when the LLM determines a tool should be called.

Let's see this in action.

#### Step-by-Step Walkthrough

##### Step 1: Open Claude Desktop

Claude Desktop can be installed online and it is pretty easy to get going and create an account. Once you have an account created, you'll see this screen. This is the main chat screen that you're probably all very familiar with at this point.

What we're going to do is look at some of the features here. Specifically, this icon right here that says Search and tools. If I click this, I'm going to see a list of all of the MCP servers that I've set up, and you have the ability to toggle these servers on or off.

##### Step 2: Add New MCP Connectors

Now, let's say I want to create a new server, or as Claude Desktop calls it, a new connector.

If you remember the setup of the problem, I want to establish two new external connectors that are going to help us build this job search assistant:

- Indeed connector
- Gmail connector

You can see all the connectors here. They look like an app store, and instead of apps, it's MCP servers. You can enable any of these connectors, and once enabled, you'll be able to see all the tools that that particular connector will give you access to, as well as resources and prompts if they're available.

##### Step 3: Connect to Indeed

Let's scroll down here until we find Indeed. Let's just click on it for a second.

You'll see:

- A brief description of the purpose for this connector
- What the tools are
- Who the developers are

**Note:** This is developed directly from Indeed. It's a production-ready server. Some of them are produced by individuals, and you'll want to just make sure that there's nothing nefarious in there or it's going to work as intended.

What I'm going to do is connect this connector. It's going to ask me if I want to grant access to Indeed. In another window, it's going to confirm that Claude Desktop can access my Indeed account.

**Important:** You'll need an Indeed account in order to go through this exercise.

On another screen, I'm just going to grant Indeed access through this OAuth page, and now you'll see on Claude Desktop, I'm officially connected.

When I click this icon again, you'll see that this Indeed connector has now showed up. I can toggle this on or off, and if it's on, then it tells Claude that when I'm interacting with the chat, it may use any tools that are available from any connector that's been enabled.

If I click the arrow here, I'll see the two tools that are enabled by the MCP server or the connector:

- `job_search`
- `get_job_details`

Notice, I don't have to know anything about these tools. They're pretty self-explanatory, I think, in this case. I don't have to know anything about the implementation of how these tools are built. I just want to enable them, and by default, they're both enabled.

##### Step 4: Connect to Gmail

Now let's go back to our example here. We want to create this job search assistant. We said we want to enable two connectors:

- ✅ Indeed (completed)
- Gmail (in progress)

Of course, Gmail is going to require an authorization. This is important that the user authorizes access to Gmail.

I'm going to hit continue. Again, in another screen, it's going to say, "Do you want to authorize Gmail?" and I'm going to hit continue. I'm going to have to log in with my email. This is again happening on another screen. I'm going to grant Claude access.

Once that's done, you'll see that Claude Desktop reloaded. If I open this up again, you'll see that the Gmail search has been enabled.

Now we have a bunch of tools, but I'm only interested in Indeed and Gmail. Let's just disable the other ones that are not relevant for this exercise.

##### Understanding Connector Types

Notice, these connectors all have icons next to them. There are basically two types of connectors:

**1. Web Connectors**

- Available through the web
- Usually these connectors will require authorization

**2. Local Extensions**

- These actually operate on your laptop or your machine directly
- For example, the file system extension allows Claude to access your file system
- If you want to ask Claude about files on your laptop, this will enable you to do that

Let's close this out and now that we've set up both the connectors, let's actually go through the exercise that we want to show.

##### Step 5: Submit the Query

The first thing I want to do is pass in this prompt, and I have the prompt ready. I'm going to paste it in here:

*"Can you search Indeed for ML Engineer jobs in Denver, Colorado, that have the word MCP in the job description, and then help us compose a draft email to myself with the job URLs?"*

**Note:** You'll see in a minute or two, this particular Gmail connector doesn't actually have the ability to send emails (for a good reason). It actually is more for searching your emails that you've already received. But for this purpose, all I want it to do is recognize who I am and what is my email address. Then it's going to give us a draft email.

Let's go ahead and click this. I'm going to use the default model, which is Sonnet 4.5. Let's see how this goes.

##### Step 6: Tool Execution with User Approval

Immediately, Claude indicates to us that in order to answer the question, it thinks it should use the Job search tool from the Indeed MCP server (or the Indeed connector).

You can see what the request parameters are:

- keyword: ML Engineer
- location: Denver, Colorado
- country code: US

Then most importantly, it's going to confirm that I actually want this to happen, and the user can click:

- Allow always
- Allow once

Otherwise, it will not be able to execute that command. Let's hit allow once.

Interestingly, the first time we searched "ML Engineer", there was an error. I'm not sure why that error happened, but thankfully, Claude retried the query, and it was able to find relevant jobs.

Inside this box, I can see what jobs were returned when we queried Indeed with those search parameters. The formatting isn't great, but I can see here:

1. **Senior AI ML Engineer** at ARCA Group
2. **Physical AI and Robotics Specialist** at Deloitte
3. **Senior AI Engineer** at MUTUAL GROUP

Overall, it returned three different jobs.

##### Step 7: Detailed Job Analysis

Now, the second step is Claude is asking us if we are going to grant access to actually check each job's description for "MCP". These are not guaranteed to have that search term that we requested. All it did was query Indeed job listings for jobs that follow these parameters.

The next step is going to actually read the job descriptions and check for the presence of that keyword.

We're going to say allow once again. It's going job by job, and the second tool that Indeed has available is this get_job_details, which references a job ID.

Let's just put allow always just for the sake of this exercise.

It searched the ARCA Group job, and then it searched another job, which is from Prologis. It says that it found one job that mentions MCP. Let me continue checking the others.

It's automatically checking the jobs because I allowed it to check without my explicit approval. It's going through a few more jobs. You'll notice it's checking a lot of jobs here. We're probably on the ninth or tenth job.

**Tip:** We probably should have indicated a maximum number of jobs we wanted to check for.

Just because we want to demonstrate this process and see the result, let's just stop it here.

##### Step 8: Composing the Draft Email

We can say:

*"Thanks for retrieving jobs for me. Can you work on the draft email now with the relevant job postings?"*

What we see here is that Claude was able to:

1. Read the job descriptions
2. Find the ones that mention MCP
3. Format a nice email that we can send to ourselves

**Remember:** It's not going to actually send that email, but it's an email that we can send to ourselves, and it has:

- The relevant information about the jobs
- The link to actually apply to that job

##### Step 9: Understanding the Context

In this example, we saw that Claude did not originally have the context that it needed. When it was trained, it does not have up-to-date information. For example, this job was posted on October 3rd, which was nine days ago.

In order to provide us with an up-to-date, relevant answer, it actually had to go through the process of:

1. Calling these MCP tools
2. Bringing in the external world into the present context
3. Using that information to answer my question

##### Step 10: Attempting to Send (Demonstration)

The email looks good. Knowing that it can't actually send emails, let's see what it does just the same:

*"Can you send an email to myself with that information?"*

It says:

*"I can't send this email on your behalf."*

We knew that already. But let's just see it actually pinging the Gmail MCP server so that we can know that it's actually leveraging that connector.

It says:

*"Would you like to retrieve your email address from your Gmail profile, so you have it handy? Or if you'd prefer, I can format the email content differently."*

Let's say:

*"Yes, retrieve the email address from my Gmail profile."*

Now you can see that it actually read the profile, and your email address is gordon@..., which is correct. That's because I authenticated with Gmail to Claude Desktop, and it actually has some statistics about my inbox:

- 96,000 total messages
- 82,000 total threads

Which is a lot!

##### Final Step: Getting the Draft

The last step is now:

*"Draft an email to this email address"*

This is something that we can just copy and paste over to Gmail and send it directly. You can see it's the same information from before:

- To: Gordon
- From: Gordon

Now I can copy this entire email and paste it into Gmail.

#### Summary

That's it for this demo. We've seen how MCP can be utilized to:

- ✅ Bring in context to the LLM
- ✅ Distill many job postings into the relevant ones
- ✅ Generate a draft email with all the information we need

Thanks for watching!

---

## LESSON 3: MCP Architecture and Roles

### The Host, The Client, and The Server: Uderstanding MCP Roles

We're going to strip away each of the three components of the protocol and look at them individually, and then we'll see how they all communicate to make up an MCP workflow. Each component has a well defined set of roles and responsibilities.

Before we explore each component individually, it's helpful to understand the overall architecture that MCP uses.

#### Video Transcript

Now that you've seen a walkthrough of MCP in action, you're beginning to have some intuition for the various components of the protocol. We're going to strip away each of the three components of the protocol and look at them individually, and then we'll see how they all communicate to make up an MCP workflow. Each component has a well-defined set of roles and responsibilities, which enables the seamless workflow we just saw in the walkthrough.

Before we explore each component individually, it's helpful to understand the overall architecture that MCP uses. MCP's architecture is known as a client-server architecture, which is a popular model for distributed applications. In this architecture, the server provides a function or a service to one or many clients, which initiate requests for such services. The most famous client-server architecture is the internet. When you visit a website, your browser — the client — sends a request across the internet to a web server, which processes this request, retrieves the appropriate web page files, and then sends them back to your browser, which displays the page.

In the case of MCP, the architecture works in the very same way. The MCP servers provide functions, like querying a database or fetching data from a website, and the client, facilitated by the host, submits requests for these functions when they're needed. This architecture enables structured and secure communication between AI applications and the external world.

It is important to realize that the host can access multiple MCP servers simultaneously. But for each server, a unique client is created, which maintains a one-to-one connection between the client and the server. For example, if Claude Desktop is using three MCP servers, as we saw before — Atlassian, AWS, and GitHub — it needs to instantiate three separate clients for each of the servers.

The reason MCP appears so seamless is because each component has a well-defined set of roles, and therefore a separation of concerns is maintained. Let's look at each of these roles individually.

As we briefly mentioned before, the host is the AI application, like Visual Studio Code or Claude Desktop, that users directly interact with. The host's main responsibility is to coordinate all the processes and ensure everything remains compliant. More specifically, the host has the following responsibilities.

First, the host is responsible for creating and managing multiple client instances. For example, if a developer using Visual Studio Code wants to connect to Figma's MCP server, the host will create a specific client instance for this connection. If the developer also wants to connect to their local file system MCP server, the host will create another client instance for this connection.

Second, for each client connection, the host controls permissions and the life cycle of the connection. It also enforces security policies and consent requirements, like asking the user if they consent to connecting to Gmail's MCP server before the connection is established.

Lastly, the host coordinates LLM integration between the user and the application. This means that the host is responsible for delivering the LLM capabilities to the user through a chat interface or developer environment. Remember, the user is interacting with an AI application that's powered by an LLM that decides when to call an external capability.

The next component in the architecture we will look at is the client. As we mentioned before, the client operates behind the scenes, but it is still a critical part of ensuring a seamless workflow. The client can be considered the intermediary between the host and the server, and is responsible for the exchange of information between the two components. Each client is created by the host and maintains an isolated connection to the server it is receiving context from and sending back to the host.

The client has the following responsibilities. First, it is responsible for routing protocol messages bidirectionally from the server and back to the host. During this exchange, the client is also responsible for protocol negotiation and capability exchange, which we will cover through an example in a little bit.

Second, the client manages subscriptions and notifications between the server and the host. An MCP client can subscribe to various events that occur on the server side, such as resource changes. For example, an MCP client working with an MCP file system server can subscribe to project folder changes. The server will notify the client when files are added, modified, or deleted from the folder, and the client can update the host with this information.

Lastly, since the client has a separate session for each server, it is able to maintain security boundaries between each server. This is extremely important because many servers require user authentication to establish the connection. For example, the Gmail MCP server requires users to sign into their Gmail account. If security boundaries were not maintained, these credentials could potentially leak to another MCP server.

The last of the three components, and perhaps the most interesting one, is the server. Servers provide specialized capabilities that AI applications can use to connect the LLM to the external world. You will see that an MCP server is just a very lightweight wrapper around existing functionality you already have in your programs, like functions and prompts. They can either run locally on the same system as the host or remotely over a network. These options — local or remote — are called transport mechanisms, and we will look at them more in a little bit.

The server has a few main responsibilities. First, the server's main responsibility is to expose its capabilities to the client. The server's capabilities can take the form of tools, prompts, or resources. These are known as MCP primitives, and we will go over each in detail later on.

Second, the server facilitates stateful sessions with the client by remembering information about the client and their previous interactions, as opposed to a stateless connection where each interaction would be memoryless. The MCP server typically stores things like session context, conversation history, resource states, and authentication status.

Lastly, MCP servers must operate independently and have extremely focused capabilities. The creators of the Model Context Protocol have put forward five important design principles when creating servers. We'll go over a couple here. Firstly, servers should be extremely easy to build. They should only focus on their specific, well-defined capabilities and not worry about any orchestration, as this is the responsibility of the host. Secondly, servers should maintain clear boundaries. They should not be able to see into other servers or read the whole conversation occurring within the host. It is common for an application to leverage a multi-server setup, but only the host should control the cross-server interactions. We will put the link to all the design principles in the class resources.

Now that we have looked at each component individually, let's see how they all work together in an end-to-end workflow. We will revisit the example we saw in the walkthrough, where we use Claude Desktop as a job search assistant.

The first step begins when we interact with the host, Claude Desktop, by posing a query: "can you search Indeed for ML engineer jobs in Denver?" The host, Claude Desktop, processes this query and uses its LLM, Claude Sonnet 4.5, to understand the request and determine which external capabilities are needed to respond to the query.

Next, Claude Desktop directs its client component to connect to the Indeed server. The client then queries the Indeed server to discover what capabilities — functions, in this case — the server offers, such as job_search and get_job_details.

Based on the query and the LLM's determination, Claude Desktop instructs the client to invoke specific capabilities from the server. The client will first invoke the job_search function with our desired search term. Then it will invoke the get_job_details function to search for the keyword we requested.

The Indeed server executes the requested functionality and returns the result to the client. Lastly, the client relays the result back to Claude Desktop, which incorporates it into the context for the LLM, and responds directly back to the user: "I found the following job in Denver that matches your requirements."

The mechanics of how each component communicates with each other will be discussed in the next few sessions. But at this point, you should understand what role each component plays in the workflow and the chronology of events in an end-to-end application.

#### Client-Server Architecture

MCP's architecture is known as a client-server architecture, which is a popular model for distributed applications.

In this architecture, the server provides a function or a service to one or many clients, which initiate requests for such services. The most famous client-server architecture is the Internet. When you visit a website, your browser (the client) sends a request across the Internet to a web server, which processes this request, retrieves the appropriate web page files, and then sends them back to your browser, which displays the page.

In the case of MCP, the architecture works in the very same way. The MCP servers provide functions, like querying a database or fetching data from a website, and the client, facilitated by the host, submits requests for these functions when they're needed.

This architecture enables structured and secure communication between AI applications and the external world.

#### One-to-One Connection

It is important to realize that the host can access multiple MCP servers simultaneously. But for each server, a unique client is created, which maintains a one-to-one connection between the client and the server.

For example, if Claude Desktop is using three MCP servers (Atlassian, AWS, and GitHub), it needs to instantiate three separate clients for each of the servers.

The reason MCP appears so seamless is because each component has a well defined set of roles, and therefore, a separation of concerns is maintained.

#### The Three Components and Their Roles

Let's look at each of these roles individually.

##### 1. The Host

As we briefly mentioned before, the host is the AI application, like Visual Studio Code or Claude Desktop, that users directly interact with.

The host's main responsibility is to coordinate all the processes and ensure everything remains compliant. More specifically, the host has the following responsibilities:

**Host Responsibilities**

**1. Creating and managing multiple client instances**

For example, if a developer using Visual Studio Code wants to connect to Figma's MCP server, the host will create a specific client instance for this connection. If the developer also wants to connect to their local file system MCP server, the host will create another client instance for this connection.

**2. Controlling permissions and lifecycle**

For each client connection, the host controls permissions and the lifecycle of the connection. It also enforces security policies and consent requirements, like asking the user if they consent to connecting to Gmail's MCP server before the connection is established.

**3. Coordinating LLM integration**

The host coordinates LLM integration between the user and the application. This means that the host is responsible for delivering the LLM capabilities to the user through a chat interface or developer environment. Remember, the user is interacting with an AI application that's powered by an LLM that decides when to call an external capability.

##### 2. The Client

The next component in the architecture we will look at is the client.

As we mentioned before, the client operates behind the scenes, but it is still a critical part of ensuring a seamless workflow. The client can be considered the intermediary between the host and the server and is responsible for the exchange of information between the two components.

Each client is created by the host and maintains an isolated connection to the server it is receiving context from and sending back to the host.

**Client Responsibilities**

**1. Routing protocol messages**

It is responsible for routing protocol messages bidirectionally from the server and back to the host. During this exchange, the client is also responsible for protocol negotiation and capability exchange, which we will cover through an example in a little bit.

**2. Managing subscriptions and notifications**

The client manages subscriptions and notifications between the server and the host. An MCP client can subscribe to various events that occur on the server side, such as resource changes.

For example, an MCP client working with an MCP file system server can subscribe to project folder changes. The server will notify the client when files are added, modified, or deleted from the folder, and the client can update the host with this information.

**3. Maintaining security boundaries**

Since the client has a separate session for each server, it is able to maintain security boundaries between each server. This is extremely important because many servers require user authentication to establish the connection.

For example, the Gmail MCP server requires users to sign into their Gmail account. If security boundaries were not maintained, these credentials could potentially leak to another MCP server.

##### 3. The Server

The last of the three components, and perhaps the most interesting one, is the server.

Servers provide specialized capabilities that AI applications can use to connect the LLM to the external world. You will see that an MCP server is just a very lightweight wrapper around existing functionality you already have in your programs, like functions and prompts.

They can either run:

- Locally on the same system as the host
- Remotely over a network

These options (local or remote) are called transport mechanisms, and we will look at them more in a little bit.

**Server Responsibilities**

**1. Exposing capabilities to the client**

The server's main responsibility is to expose its capabilities to the client. The server's capabilities can take the form of:

- **Tools** - Executable functions
- **Prompts** - Predefined templates
- **Resources** - Read-only data sources

These are known as MCP primitives, and we will go over each in detail later on.

**2. Facilitating stateful sessions**

The server facilitates stateful sessions with the client by remembering information about the client and their previous interactions, as opposed to a stateless connection where each interaction would be memoryless.

The MCP server typically stores things like:

- Session context
- Conversation history
- Resource states
- Authentication status

**3. Operating independently with focused capabilities**

MCP servers must operate independently and have extremely focused capabilities. The creators of the Model Context Protocol have put forward five important design principles when creating servers. We'll go over a couple here:

- **Servers should be extremely easy to build** - They should only focus on their specific, well-defined capabilities and not worry about any orchestration, as this is the responsibility of the host
- **Servers should maintain clear boundaries** - They should not be able to see into other servers or read the whole conversation occurring within the host

It is common for an application to leverage a multi-server setup, but only the host should control the cross-server interactions. You can read the full set of MCP server design principles in the official MCP documentation.

#### End-to-End Workflow Example

Now that we have looked at each component individually, let's see how they all work together in an end-to-end workflow. We will revisit the example we saw in the walkthrough, where we use Claude Desktop as a job search assistant.

##### Step 1: User Interacts with the Host

The process begins when we interact with the host (Claude Desktop) by posing a query:

*"Can you search Indeed for ML engineer jobs in Denver?"*

The host, Claude Desktop, processes this query and uses its LLM (Claude Sonnet 4.5) to understand the request and determine which external capabilities are needed to respond to the query.

##### Step 2: Client Connects to the Server

Next, Claude Desktop directs its client component to connect to the Indeed server. The client then queries the Indeed server to discover what capabilities (functions, in this case) the server offers, such as job_search and get_job_details.

##### Step 3: Client Invokes Server Capabilities

Based on the query and the LLM's determination, Claude Desktop instructs the client to invoke specific capabilities from the server.

The client will:

1. First invoke the job_search function with our desired search term
2. Then invoke the get_job_details function to search for the keyword we requested

##### Step 4: Server Executes and Returns Results

The Indeed server executes the requested functionality and returns the result to the client.

##### Step 5: Response Back to User

Lastly, the client relays the result back to Claude Desktop, which incorporates it into the context for the LLM, and responds directly back to the user:

*"I found the following job in Denver that matches your requirements..."*

---

### The Language of MCP: JSON-RPC

We've talked at a fairly high level about how the Model Context Protocol works. Let's pull back the curtain and look at some lower level features.

We'll start by examining the protocol MCP uses to structure communication between the various components. The protocol used by MCP is called JSON-RPC 2.0, which, as we'll see, is widely used.

Let's dig in.

#### Video Transcript

Up until this point, we've talked at a fairly high level about how the Model Context Protocol works. However, in the next few sessions, we'll pull back the curtain and look at some lower-level features. We'll start by examining the protocol MCP uses to structure communication between the various components. The protocol used by MCP is called JSON-RPC 2.0, which, as we'll see, is widely used and quite easy to understand. Let's dig in.

You might be wondering why we need a communication protocol at all. Well, in order for the components to exchange messages in a consistent and predictable way, they need to conform to a standard format. Additionally, all MCP server developers in the open source community need to know how the clients expect to receive messages. This enables an integrated ecosystem, so different developers can develop different components and rest assured their components will be able to communicate with each other.

Let's break down JSON-RPC 2.0 into its different parts. First, let's talk about RPC, which stands for remote procedure call. Since the client and server can be operating in different networks — a local MCP client calling a remote MCP server — or in the same network — a local MCP client calling a local MCP server — we need a way for application developers to write their programs once, with the same function calls working whether they're calling local or remote services. This is where the remote procedure call comes in. It handles the network communication and data formatting for that function. If we're trying to call a remote MCP server, RPC will package the request and send it over the network, where it's remotely executed, and then return to the calling program as if the function ran locally. The specific RPC method used in MCP is the JSON-RPC format.

Let's understand the JSON component next. For your reference, other RPCs include XML-RPC, gRPC, and SOAP. The JSON part of the protocol is set apart from other RPCs because its protocol is encoded in JSON format. You've likely encountered JSON format. But if on the off chance you haven't, it's a lightweight text format based on a collection of name-value pairs. These values can be strings, arrays, etc. JSON is a convenient format to structure messages in the RPC because it's both easy to read by humans and easy to parse by machines. JSON is also language agnostic, which allows MCP developers to work across many different programming languages, and it's well established in the developer community.

The last component specifies the version of the protocol being used. MCP currently uses version 2.0 of the JSON-RPC protocol, which has slight differences from version 1.0. You don't really need to worry too much about this, but know that the version of the protocol is very important for behind-the-scenes exchanges. When a client and server are about to establish a connection, they both communicate what version of the protocol they're using. In order for that connection to be made, both the server and the client must be using the same version. This is known as the negotiation phase of the MCP workflow, and we'll see more of this later.

The JSON-RPC 2.0 protocol defines three types of messages, which should seem intuitive to you based on your knowledge of the client-server architecture. First, the request message is sent from the client to the server to initiate an operation. This request message must include a unique identifier, the method name to invoke, and the parameters for the method, if any. Next, the response message is sent from the server back to the client in reply to the request message. This response message must include the same identifier given by the client in the request and either a result for success or an error for failure. The last message is known as a notification, because it's a one-way message. The receiver must not send a response back. For example, the server can send a notification to the client that the request is still processing.

#### Why We Need a Communication Protocol

You might be wondering why we need a communication protocol at all.

Well, in order for the components to exchange messages in a consistent and predictable way, they need to conform to a standard format. Additionally, all MCP server developers in the open source community need to know how the clients expect to receive messages.

This enables an integrated ecosystem, so different developers can develop different components and rest assured, their components will be able to communicate with each other.

#### Breaking Down JSON-RPC 2.0

Let's break down JSON-RPC 2.0 into its different parts.

##### The RPC Component: Remote Procedure Call

First, let's talk about RPC, which stands for Remote Procedure Call.

Since the client and server can be operating in different networks (a local MCP client calling a remote MCP server) or in the same network (a local MCP client calling a local MCP server), we need a way for application developers to write their programs once with the same function calls working, whether they're calling local or remote services.

This is where the remote procedure call comes in. It handles the network communication and data formatting for that function.

If we're trying to call a remote MCP server, RPC will package the request and send it over the network, where it's remotely executed, and then return to the calling program as if the function ran locally. The specific RPC method used in MCP is the JSON-RPC format.

For your reference, other RPCs include:

- XML-RPC
- gRPC
- SOAP

##### The JSON Component

Let's understand the JSON component next.

The JSON part of the protocol is set apart from other RPCs because its protocol is encoded in JSON format. You've likely encountered JSON format. But if the off chance you haven't, it's a lightweight text format based on a collection of name-value pairs. These values can be strings, arrays, etc.

JSON is a convenient format to structure messages in the RPC because:

- It's easy to read by humans
- It's easy to parse by machines
- It's language agnostic, which allows MCP developers to work across many different programming languages
- It's well established in the developer community

##### The Version: 2.0

The last component specifies the version of the protocol being used.

MCP currently uses version 2.0 of the JSON-RPC protocol, which has slight differences from Version 1.0. You don't really need to worry too much about this, but know that the version of the protocol is very important for behind the scenes exchanges.

When a client and server are about to establish a connection, they both communicate what version of the protocol they're using. In order for that connection to be made, both the server and the client must be using the same version.

This is known as the negotiation phase of the MCP workflow, and we'll see more of this later.

#### Three Types of Messages

The JSON-RPC 2.0 protocol defines three types of messages, which should seem intuitive to you based on your knowledge of the client-server architecture.

##### 1. Request Message

The request message is sent from the client to the server to initiate an operation.

This request message must include:

- A unique identifier
- The method name to invoke
- The parameters for the method (if any)

##### 2. Response Message

The response message is sent from the server back to the client in reply to the request message.

This response message must include:

- The same identifier given by the client in the request
- Either a result (for success) or an error (for failure)

##### 3. Notification Message

The last message is known as a notification because it's a one-way message. The receiver must not send a response back.

For example, the server can send a notification to the client that the request is still processing.

#### Resources

- MCP Protocol Basics

---

### Transport Mechanisms: stdio and Streamable HTTP

If you've made it this far, great job! We've covered a lot—from the data format of the protocol to the core primitives and the client features.

This topic discusses how the messages are transported between clients and servers.

Remember that in each of the previous sections, the server and the client were constantly communicating back and forth with each other to ask for things like:

- "Hey, what kind of tools do you have?"
- "Can you elicit a response from the user?"
- "Can I access this file directory?"

The Model Context Protocol specifies the mechanism of how these messages are transported. Let's see what this entails.

#### Video Transcript

If you've made it this far, great job. We've covered a lot, from the data format of the protocol to the core primitives and the client features. We just need to go over one last topic before we can see how everything fits together. The last topic discusses how the messages are transported between clients and servers.

Remember that in each of the previous sections, the server and the client were constantly communicating back and forth with each other to ask for things like, "hey, what kind of tools do you have?" or "can you elicit a response from the user?", or "can I access this file directory?" The Model Context Protocol specifies the mechanism of how these messages are transported. Let's see what this entails.

The first transport mechanism is called standard IO, and it stands for standard input and output. If you've ever written a program where you added logging or print statements for debugging purposes, these messages are all sent to the terminal or screen where your program is running. This is known as standard output. You typically read from this standard output to see what is happening in your program. Moreover, if you've ever written a program where you requested input from the user through the terminal, your terminal is reading from the default input stream, known as standard input.

Since this is a simple transport mechanism that runs entirely locally on your machine, it offers a great option for MCP communication between the server and the client. If the client — and by extension, the host — and the server are running on the same machine, standard IO is a great choice for the MCP transport mechanism. For example, if you write an MCP server as a local program and then expose it to a client you also have running on your machine, there's no network configuration required for the client and the server to pass messages back and forth. They can simply communicate over standard IO.

When standard IO is chosen as the transport mechanism, the following process is initiated. The client launches the MCP server as a subprocess. The client submits a request message to the server's standard in, such as "list all your tools." The server reads this request as a JSON-RPC message from its standard input and sends a response message to its standard output. The client reads the message from standard output and proceeds accordingly. When the client is finished, it closes the connection and terminates the subprocess.

However, what if the MCP client and the server are on different machines? Let's say you're interacting with an MCP client through Claude Desktop running on your machine, and you want to access the Jira MCP server. Of course, the Jira MCP server and its corresponding program do not live on your local machine. You need a way to communicate remotely to access this server. This is where the second transport mechanism comes into play.

This transport mechanism is called streamable HTTP, and we will understand why shortly. Note, if you see HTTP plus SSE transport, this is simply an older version of streamable HTTP and was updated in protocol version 2024-11-05.

To understand this transport mechanism, it's helpful to think about how APIs work. When you interact with an API, you're either submitting a POST or a GET request over an HTTP connection. Each API has an endpoint that you call directly, and typically looks something like name-of-the-endpoint/route. In the same way, each MCP server that is compatible with this kind of remote transport mechanism must provide clients with a single HTTP endpoint path.

The client can send messages to this endpoint path by submitting either an HTTP POST request or an HTTP GET request. The first request the client sends to the server is a POST request to initialize the connection. At this point, the session is assigned an ID, which will organize all interactions between the client and the server.

The slight difference between MCP servers and APIs is that MCP servers may use server-sent events to send messages back to the client. These types of messages are streamed to the client while the connection is open. In the previous version of the protocol, the MCP server only sent messages through a dedicated SSE endpoint. However, with the new streamable HTTP mechanism, servers can dynamically choose to submit their response as a simple HTTP response or as a server-sent event.

#### Transport Mechanism #1: Standard IO

The first transport mechanism is called Standard IO, and it stands for standard input and output.

##### Understanding Standard IO

If you've ever written a program where you added logging or print statements for debugging purposes, these messages are all sent to the terminal or screen where your program is running. This is known as standard output. You typically read from this standard output to see what is happening in your program.

Moreover, if you've ever written a program where you requested input from the user through the terminal, your terminal is reading from the default input stream, known as standard input.

##### When to Use Standard IO

Since this is a simple transport mechanism that runs entirely locally on your machine, it offers a great option for MCP communication between the server and the client.

If the client (and by extension, the host) and the server are running on the same machine, standard IO is a great choice for the MCP transport mechanism.

For example, if you write an MCP server as a local program and then expose it to a client you also have running on your machine, there's no network configuration required for the client and the server to pass messages back and forth. They can simply communicate over standard IO.

##### How Standard IO Works

When standard IO is chosen as the transport mechanism, the following process is initiated:

1. The client launches the MCP server as a subprocess
2. The client submits a request message to the server's standard in, such as "list all your tools"
3. The server reads this request as a JSON-RPC message from its standard input and sends a response message to its standard output
4. The client reads the message from standard output and proceeds accordingly
5. When the client is finished, it closes the connection and terminates the subprocess

#### Transport Mechanism #2: Streamable HTTP

However, what if the MCP client and the server are on different machines?

Let's say you're interacting with an MCP client through Claude Desktop running on your machine, and you want to access the Jira MCP server. Of course, the Jira MCP server and its corresponding program do not live on your local machine. You need a way to communicate remotely to access this server.

This is where the second transport mechanism comes into play.

##### What is Streamable HTTP?

This transport mechanism is called Streamable HTTP, and we will understand why shortly.

**Note:** If you see "HTTP + SSE transport," that is the older transport from protocol version 2024-11-05. Streamable HTTP replaced it in version 2025-03-26.

##### Understanding HTTP Endpoints

To understand this transport mechanism, it's helpful to think about how APIs work. When you interact with an API, you're either submitting a POST or a GET request over an HTTP connection.

Each API has an endpoint that you call directly, and typically looks something like:

```
https://api.example.com/endpoint/route
```

In the same way, each MCP server that is compatible with this kind of remote transport mechanism must provide clients with a single HTTP endpoint path.

##### How Streamable HTTP Works

The client can send messages to this endpoint path by submitting either:

- An HTTP POST request
- An HTTP GET request

The workflow:

1. The first request the client sends to the server is a POST request to initialize the connection
2. At this point, the session is assigned an ID, which will organize all interactions between the client and the server
3. The server may use server-sent events (SSE) to send messages back to the client. These types of messages are streamed to the client while the connection is open

##### Evolution from SSE to Streamable HTTP

In the previous version of the protocol, the MCP server only sent messages through a dedicated SSE endpoint.

However, with the new streamable HTTP mechanism, servers can dynamically choose to submit their response as:

- A simple HTTP response, or
- A server-sent event

#### Summary

The two transport mechanisms are:

| Transport | Use Case | Connection Type |
|-----------|----------|-----------------|
| Standard IO | Client and server on same machine | Local subprocess communication |
| Streamable HTTP | Client and server on different machines | Remote HTTP connections with optional SSE streaming |

---

### Lifecycle Management

Now that we've explored the inner workings of the transport mechanism, we've covered all the major concepts of the Model Context Protocol.

The next step is to go through a step-by-step walkthrough of a typical MCP client-server interaction.

Let's check it out.

#### Video Transcript

Now that we've explored the inner workings of the transport mechanism, we've officially covered all the major concepts of the Model Context Protocol. The next step before looking at some code is to go through a step-by-step walkthrough of a typical MCP client-server interaction. Let's check it out.

The first step in the MCP workflow is an initialization exchange. The purpose of this process is for the client and the server to get to know each other. The most important characteristic they're vetting each other for is what protocol version each is using. It's important for both the client and the server to be using compatible protocol versions to prevent communication errors.

Next, they determine what capabilities the other has to offer. The client may declare it has a capability to elicit messages from the user, known as elicitation, as we saw before. The server may declare it has the ability to provide tools and resources. This is known as capability negotiation. The whole process of initialization sounds like a first date.

The second step is simply known as the operation phase, as it includes all the steps after the initialization and before shutdown. In a typical MCP workflow, the client sends a request to the server for the server to list all the tools it can provide. It is important for the client to know what tools it has access to and how to call each tool. When the time comes for a client to execute a tool, it sends a request to the server to call a specific tool. The server will execute the requested tool and send the output in its response back to the client. The same process applies to prompts and resources.

Other than using the server's core primitives — prompts, resources, and tools — the client can also subscribe to notifications from the server. If a server's tool list changes, it can send a notification to the client, so it can update its knowledge of the available capabilities.

The final step of the MCP workflow is known as shutdown. Typically, the client is responsible for shutting down the connection with the server. The way in which the client shuts down the connection depends on the transport mechanism used by the client and the server. In the case of standard IO, the client closes the input stream to the child process and waits for a graceful exit. In the case of streamable HTTP, the HTTP connections are closed. Note, the server can also initiate shutdown by closing its output stream to the client and exiting. Typically, you won't have to worry about proper shutdown unless you're writing your own custom clients.

#### The MCP Workflow: Three Main Phases

##### Phase 1: Initialization

The first step in the MCP workflow is an initialization exchange. The purpose of this process is for the client and the server to get to know each other.

The most important characteristic they're vetting each other for is what protocol version each is using. It's important for both the client and the server to be using compatible protocol versions to prevent communication errors.

**Capability Negotiation**

Next, they determine what capabilities the other has to offer.

- The client may declare it has a capability to elicit messages from the user, known as elicitation, as we saw before
- The server may declare it has the ability to provide tools and resources

This is known as capability negotiation. The whole process of initialization sounds like a first date!

##### Phase 2: Operation Phase

The second step is simply known as the operation phase, as it includes all the steps after the initialization and before shutdown.

In a typical MCP workflow, here's what happens:

**1. Discovering Available Tools**

The client sends a request to the server for the server to list all the tools it can provide. It is important for the client to know:

- What tools it has access to
- How to call each tool

**2. Executing Tools**

When the time comes for a client to execute a tool, it sends a request to the server to call a specific tool. The server will execute the requested tool and send the output in its response back to the client.

The same process applies to prompts and resources.

**3. Subscribing to Notifications**

Other than using the server's core primitives (prompts, resources, and tools), the client can also subscribe to notifications from the server.

For example, if a server's tool list changes, it can send a notification to the client, so it can update its knowledge of the available capabilities.

##### Phase 3: Shutdown

The final step of the MCP workflow is known as shutdown.

Typically, the client is responsible for shutting down the connection with the server. The way in which the client shuts down the connection depends on the transport mechanism used by the client and the server:

- **In the case of standard IO:** The client closes the input stream to the child process and waits for a graceful exit
- **In the case of streamable HTTP:** The HTTP connections are closed

**Note:** The server can also initiate shutdown by closing its output stream to the client and exiting.

Typically, you won't have to worry about proper shutdown unless you're writing your own custom clients.

#### Summary

The MCP lifecycle consists of three phases:

1. **Initialization** - Version checking and capability negotiation
2. **Operation** - Tool discovery, execution, and notifications
3. **Shutdown** - Graceful connection termination

---

## LESSON 4: MCP Server Features

### Server Features: Tools, Prompts and Resources

It's finally time to talk in depth about the specialized capabilities of an MCP server.

These specialized capabilities are used to connect the LLM to the external world, so they're extremely important. There are three main capabilities or features of an MCP server, and they're also known as the core primitives of MCP, underscoring their importance to the overall system.

#### Video Transcript

It's finally time to talk in depth about the specialized capabilities of an MCP server that I've been mentioning since the earliest slides. Recall that these specialized capabilities are used to connect the LLM to the external world, so they're extremely important. There are three main capabilities or features of an MCP server, and they're also known as the core primitives of MCP, underscoring their importance to the overall system. Let's look at them one by one.

The first primitive is known as tools. If you've used LLMs before to perform function calling, this term will be no surprise to you. Tools are simply functions that the MCP server exposes to the client that can be used to take action or run a piece of code. As the user is interacting through the host with the LLM, the LLM may determine that in order to respond to the user it needs to query your database, make calculations, or fetch information from the internet. These actions — querying a database, performing a calculation, or fetching from the internet — are known as tools. The tools are either executed on a remote MCP server or on the same machine as the host. Since tools allow the LLM to take action, it is extremely important to have explicit user approval before any tool is executed.

Similar to an API, a tool definition includes certain required and optional fields. Let's see a list of these fields and go through them one by one. First, there is name, which is a unique identifier for the tool. Next, there is title, which is an optional human-readable name of the tool for display purposes. Then we have description, a description of the functionality. Next, we have the input schema, which is a JSON schema defining the expected parameters. Then we have output schema, which is an optional JSON schema defining expected output structure. Lastly, we have annotations, which are optional properties describing tool behavior. Tools can return either structured or unstructured content.

Let's now look at how these tools are used in action. In the initial discovery stage of the MCP lifecycle — more on this later — the client will send a request to the server to ask what tools are available for invocation. The server will send a response back in JSON format with a list of available tools, like job_search and get_job_details. Now that the client knows what tools are available, it can send this information to the host, and together with the LLM, they can decide which tool to call and when. When it's time for a tool to be invoked, the client will send another request to the server to call a particular tool with the appropriate inputs, and the function will be executed locally or remotely. The server will send a response back with the output of the tool call. This information will be used by the LLM to process the user's request.

The next core primitive of MCP we will discuss is resources. Resources provide the user with read-only access to data sources, such as file contents or database records. The purpose of these resources is to provide the LLM with external context it may find helpful when responding to a user's query. If an AI application is working with a database MCP server, like PostgreSQL through Supabase, it may be helpful to have a file that outlines the schemas and the relational model of the various tables in the database. The AI application will decide when it needs to reference this additional context before responding to a user.

Resources are very flexible, as they can provide direct paths to a file or a parameterized URL for accessing many different files. In the same way the client and the server communicate back and forth about what tools are available and when to call the tools, the client and the server communicate about what resources are available and what the contents of the resources are. Clients can also subscribe to servers for updates on resources, for example if the schema of the database changes. If a change occurs, the server can send an update to the client, and the client will request to read the updated contents. The updated resource is now available again to the AI application to use in the exchange with the user.

The last primitive is prompts. You could think of prompts as predefined templates the server has already set up for common tasks. The templates will have a body of text with some variables left empty as placeholders, meant for the user to fill in. Prompts can be actual LLM prompt templates that take away the need to do prompt engineering, but they can also be simpler templates for interacting with the server's tools. Instead of the user giving an unstructured input into the AI application, the user can simply fill in the placeholders of the predefined template, and the filled-out template will be sent to the server.

Since the server developer knows the server's tools and resources the best, they are the best person to provide guidance on how to best use the resources and tools. For example, if the job search assistant was made more generic so it could assist with any job title and any keywords, we could add a prompt called "Search for a Job," and we could add placeholders for job title, keyword 1, keyword 2, city, and salary. This would prevent the user from having to submit an unstructured request to the AI application that may miss a key ingredient for the job search assistant, like the city in which they're searching for a job. This also reduces the need for the LLM to ask follow-up, clarifying questions, or worse, a hallucinated response when it is unknown.

It should go without saying at this point, but prompts operate the same way as resources and tools, in that the client requests the server to list their prompts, and when needed, the client requests the server to get a prompt. These three primitives — tools, resources, and prompts — make up the main features of the server. Now we'll see the main features that make up the client.

#### 1. Tools

The first primitive is known as Tools.

If you've used LLMs before to perform function calling, this term will be no surprise to you.

Tools are simply functions that the MCP server exposes to the client that can be used to take action or run a piece of code. As the user is interacting through the host with the LLM, the LLM may determine that in order to respond to the user it needs to:

- Query your database
- Make calculations
- Fetch information from the Internet

These actions—querying a database, performing a calculation, or fetching from the Internet—are known as tools. The tools are either executed on a remote MCP server or on the same machine as the host.

Since tools allow the LLM to take action, it's extremely important to have explicit user approval before any tool is executed.

##### Tool Definition Fields

Similar to an API, a tool definition includes certain required and optional fields. Let's see a list of these fields and go through them one by one:

- **name** - A unique identifier for the tool (required)
- **title** - An optional human readable name of the tool for display purposes
- **description** - Description of the functionality (required)
- **input schema** - A JSON schema defining the expected parameters (required)
- **output schema** - An optional JSON schema defining expected output structure
- **annotations** - Optional properties describing tool behavior

Tools can return either structured or unstructured content.

##### How Tools Are Used in Action

Let's now look at how these tools are used in action.

In the initial discovery stage of the MCP life cycle (more on this later), the client will send a request to the server to ask what tools are available for invocation. The server will send a response back in JSON format with a list of available tools, like job_search and get_job_details.

Now that the client knows what tools are available, it can send this information to the host, and together with the LLM, they can decide which tool to call and when.

When it's time for a tool to be invoked, the client will send another request to the server to call a particular tool with the appropriate inputs, and the function will be executed locally or remotely. The server will send a response back with the output of the tool call. This information will be used by the LLM to process the user's request.

#### Server Features: Resources

*A list of application-controlled resources, including request types: resources/list, resources/templates/list, resources/read, and resources/subscribe.*

#### 2. Resources

The next core primitive of MCP we will discuss is Resources.

Resources provide the user with read-only access to data sources, such as:

- File contents
- Database records
- Configuration files
- Documentation

The purpose of these resources is to provide the LLM with external context it may find helpful when responding to a user's query.

For example, if an AI application is working with a database MCP server, like PostgreSQL through Supabase, it may be helpful to have a file that outlines the schemas and the relational model of the various tables in the database. The AI application will decide when it needs to reference this additional context before responding to a user.

##### Resource Flexibility

Resources are very flexible as they can provide:

- Direct paths to a file
- Parameterized URLs for accessing many different files

##### Resource Communication

In the same way the client and the server communicate back and forth about what tools are available and when to call the tools, the client and the server communicate about what resources are available and what the contents of the resources are.

Clients can also subscribe to servers for updates on resources. For example, if the schema of the database changes. If a change occurs, the server can send an update to the client, and the client will request to read the updated contents. The updated resource is now available again to the AI application to use in the exchange with the user.

#### Server Features: Prompts

*A code snippet titled 'Job Search' that defines a function 'search_for_job' with parameters for job title, primary keyword, and city. The function aims to create a structured prompt for searching jobs based on specific criteria.*

#### 3. Prompts

The last primitive is Prompts.

You could think of prompts as predefined templates the server has already set up for common tasks. The templates will have a body of text with some variables left empty as placeholders meant for the user to fill in.

Prompts can be:

- Actual LLM prompt templates that take away the need to do prompt engineering
- Simpler templates for interacting with the server's tools

Instead of the user giving an unstructured input into the AI application, the user can simply fill in the placeholders of the predefined template, and the filled out template will be sent to the server.

##### Why Prompts Are Useful

Since the server developer knows the server's tools and resources the best, they are the best person to provide guidance on how to best use the resources and tools.

For example, if the job search assistant was made more generic, so it could assist with any job title and any keywords, we could add a prompt called "Search for a Job" with placeholders for:

- Job title
- Keyword 1
- Keyword 2
- City
- Salary

This would prevent the user from having to submit an unstructured request to the AI application that may miss a key ingredient for the job search assistant, like the city in which they're searching for a job. This also reduces the need for the LLM to ask follow-up clarifying questions or worse, provide a hallucinated response when information is unknown.

##### How Prompts Work

It should go without saying at this point, but prompts operate the same way as resources and tools in that:

1. The client requests the server to list their prompts
2. When needed, the client requests the server to get a specific prompt

#### Summary

These three primitives—tools, resources, and prompts—make up the main features of the server.

---

## LESSON 5: MCP Client Features

### Client Features: Roots, Sampling and Elicitation

Let's focus on MCP clients. We'll cover three important client features that enable safe and powerful MCP workflows.

#### Video Transcript

Let's switch our focus to clients. The first feature of clients we'll cover is called roots — not to be confused with the house band on Late Night with Jimmy Fallon. Since we saw that some servers operate on the user's file system to read files, move files, delete files, etc., it's important to provide guidance on how the server should interact with the file system. Most importantly, restrictions on what directories the server is allowed to operate in. Roots are therefore a mechanism for the client to provide this guidance and restriction for safe operations by the server.

In our job search assistant, a user may have a directory of previous job applications the assistant can pull from. But the client will restrict other directories that don't pertain to the job search. The directory containing previous job applications will be provided as a root directory from the client to the server.

The next feature of clients is the ability to call LLMs on behalf of the server. In the world of MCP, when a server decides it needs to submit a query to an LLM, it will submit a sampling request to the client. The request will include pertinent information for calling the LLM, such as the model preference, maximum tokens, and prompts. Since the client already has access to the LLM, it can fulfill this request, and after receiving approval from the user, send the response back to the server. This enables the server to indirectly access the LLM through the secure boundaries of the client.

Here is an example of how sampling could work in the job search assistant. After the AI application finds relevant jobs, we want the jobs to be filtered down and ranked based on relevance or likelihood of success. The server can send a sampling request with all the job search results and the previous applications I submitted. The client will receive this request, and after user approval, send it to the LLM with a prompt like, "here are five job descriptions and 20 past applications. First, read through each job application to understand what jobs, companies, and industries the user is interested in. Then read through the five job descriptions and rank them in order of relevance and applicability to the user's skills based on what you see in the other applications." The client will send this request to the LLM and first pass the response back to the user for review. If the user approves the response, the LLM message is then sent to the server, which uses the information to continue its processing. The user would eventually get the final result through the host.

The last feature of MCP clients is called elicitation, and it's pretty self-explanatory. Elicitation is the process of a server eliciting information from the user in order to proceed in the workflow. It's difficult for all the information to be elicited from the user up front, and much more realistic for the server to require information along the way. When the server decides it needs input from the user, it will submit an elicitation request to the client. The client can display the request to the user on behalf of the server, and the user can decide whether they want to accept and provide the information requested from the server, decline and not provide the information, or cancel the request altogether. The elicitation request can be either a simple text request or a more structured data request.

There are obvious security risks with this exchange. What if the server submits an elicitation request to the client requesting sensitive information from the user? Based on the published specification of MCP, servers should not do this, and clients can even add a protective layer to prevent it.

In our job search assistant example, the server may not have the user-specific job preferences that it needs to rank the job openings. For example, the server may send an elicitation request to the client to ask the user to submit their preferences for working remotely or in person. Additionally, if the job search assistant was also responsible for submitting applications on behalf of the user, the server may send another elicitation request for the user to confirm all the application information is correct before submitting the application.

#### 1. Roots

The first feature of clients we'll cover is called roots (not to be confused with the house band on late night with Jimmy Fallon!).

Since we saw that some servers operate on the user's file system to read files, move files, delete files, etc., it's important to provide guidance on how the server should interact with the file system. Most importantly, restrictions on what directories the server is allowed to operate in.

Roots are therefore a mechanism for the client to provide this guidance and restriction for safe operations by the server.

##### Example: Job Search Assistant

In our job search assistant, a user may have a directory of previous job applications the assistant can pull from. But the client will restrict other directories that don't pertain to the job search.

The directory containing previous job applications will be provided as a root directory from the client to the server.

#### Client Features: Sampling

*A flowchart illustrating the process of sampling and creating a message. It begins with the server initiating sampling and includes interactions between the server, client, user, and a large language model (LLM). Key steps include human-in-the-loop review for request approval, model interaction for forwarding requests and generating responses, and response review for final approval before completing the request.*

#### 2. Sampling

The next feature of clients is the ability to call LLMs on behalf of the server.

In the world of MCP, when a server decides it needs to submit a query to an LLM, it will submit a sampling request to the client. The request will include pertinent information for calling the LLM, such as:

- Model preference
- Maximum tokens
- Prompts

Since the client already has access to the LLM, it can fulfill this request, and after receiving approval from the user, send the response back to the server. This enables the server to indirectly access the LLM through the secure boundaries of the client.

##### Example: Ranking Job Search Results

Here is an example of how sampling could work in the job search assistant.

After the AI application finds relevant jobs, we want the jobs to be filtered down and ranked based on relevance or likelihood of success. The server can send a sampling request with:

- All the job search results
- The previous applications I submitted

The client will receive this request, and after user approval, send it to the LLM with a prompt like:

*"Here are five job descriptions and 20 past applications. First, read through each job application to understand what jobs, companies and industries the user is interested in. Then read through the five job descriptions and rank them in order of relevance and applicability to the user's skills based on what you see in the other applications."*

The client will send this request to the LLM and first pass the response back to the user for review. If the user approves the response, the LLM message is then sent to the server, which uses the information to continue its processing. The user would eventually get the final result through the host.

#### Client Features: Elicitation

*A flowchart illustrating the process of 'elicitation/create' in a system involving a User, Client, and Server. The chart highlights key interactions: the Server initiates the elicitation, the Client presents the elicitation UI for user interaction, and the User provides requested information. It concludes with the Client completing the request by returning the user response and the Server continuing processing with the new information.*

#### 3. Elicitation

The last feature of MCP clients is called elicitation, and it's pretty self-explanatory.

Elicitation is the process of a server eliciting information from the user in order to proceed in the workflow.

It's difficult for all the information to be elicited from the user up front, and much more realistic for the server to require information along the way.

##### How Elicitation Works

When the server decides it needs input from the user, it will submit an elicitation request — the JSON-RPC method `elicitation/create` — to the client. The client can display the request to the user on behalf of the server, and the user can decide whether they want to:

- **Accept** and provide the information requested from the server
- **Decline** and not provide the information
- **Cancel** the request altogether

The elicitation request can be either:

- A simple text request
- A more structured data request

##### Security Considerations

There are obvious security risks with this exchange. What if the server submits an elicitation request to the client requesting sensitive information from the user?

Based on the published specification of MCP, servers should not do this, and clients can even add a protective layer to prevent it.

##### Example: Job Preferences

In our job search assistant example, the server may not have the user-specific job preferences that it needs to rank the job openings.

For example, the server may send an elicitation request to the client to ask the user to submit their preferences for:

- Working remotely
- Working in person

Additionally, if the job search assistant was also responsible for submitting applications on behalf of the user, the server may send another elicitation request for the user to confirm all the application information is correct before submitting the application.

#### Summary

The three client features are:

1. **Roots** - Directory restrictions for safe file system operations
2. **Sampling** - Allowing servers to indirectly call LLMs through the client
3. **Elicitation** - Enabling servers to request information from users during workflow

---

## LESSON 6: Building MCP Servers

### Calculator Server Exercise

#### Exercise Code Repository

All of the code for the course can be found in the workspaces throughout the course, as well as this GitHub repository: https://github.com/udacity/cd14712-exercises (opens in a new tab)

In this exercise, you're building a calculator as a service that any AI application can use. Think about that for a second. When you're done, your custom chatbot or any MCP client will be able to:

- Ask "What's 15% of 230?" and get the answer
- Request "Show me the value of pi" and access your resource
- Say "Help me solve this word problem" and get a structured prompt

**Write the logic once, use it anywhere.** You write the calculator logic once, and any MCP-enabled application can use it. No REST APIs to design, no GraphQL schemas to write, no authentication layers to build. Just clean, simple tools exposed through a standardized protocol.

#### What You're Building

##### Part 1: Basic Math Tools

You'll start with the fundamentals:

- Addition, subtraction, multiplication, division
- Error handling (can't divide by zero!)
- Clear, user-friendly responses

But these aren't just Python functions anymore. Each one becomes an MCP tool that:

- Has a standardized interface defined by its schema
- Can be discovered by any MCP client
- Includes documentation that LLMs can read
- Handles errors gracefully

##### Part 2: Advanced Capabilities

Then you'll add sophistication:

- Power and square root calculations
- Percentage operations
- Input validation

This is where you'll see the value of MCP's type system. The protocol handles passing the right types of arguments, so you can focus on the math.

##### Part 3: Resources - Math Constants

You'll expose mathematical constants as MCP resources:

- `constants://math` - All constants in one place
- `constants://pi` - Just π
- `constants://e` - Just Euler's number

Think about what this means. Any AI application working on a math problem can simply access `constants://pi` and get the accurate value. No hardcoding, no approximations, just direct access to your authoritative resource.

##### Part 4: Prompts - Calculation Assistance

Finally, you'll create prompts that help users interact with your calculator:

- A "solve equation" prompt for word problems
- A "calculation help" prompt for learning

You're not just providing calculation capabilities—you're providing guidance on how to use them. An LLM can grab your prompt, fill it with context, and help users solve problems using your simple tools.

---

### Exercise: Calculator Server

**Note:** Please refer to the instructions available at `Exercises-Calculator-Server/exercises/exercise_3a/instructions.md` for this lesson.

#### Build a Calculator MCP Server Steps

##### 1. Set Up Project Structure and Dependencies

- Create a new uv project directory called `calculator-mcp`
- Install FastMCP: `uv add mcp`
- Create the main server file: `calculator_server.py`

##### 2. Implement Core Calculator Functions

- Create basic math functions: add, subtract, multiply, divide
- Create advanced functions: power, square root, percentage
- Add helper functions for validation and error handling

##### 3. Convert Functions to MCP Tools

- Use `@mcp.tool()` decorator to expose each function
- Define clear docstrings with argument descriptions
- Add input validation and error handling

##### 4. Add Resources

- Create a resource for math constants (pi, e, golden ratio)
- Add a calculation history resource

##### 5. Implement Prompts

- Create "solve equation" prompt for word problems
- Add "calculation help" prompt for math assistance

#### Common Mistakes to Avoid

Let me save you some debugging time by highlighting what trips up students:

##### Mistake 1: Forgetting the Docstring

```python
@mcp.tool()
def add(a: float, b: float) -> str:
    # No docstring? The LLM won't know what this tool does!
    return f"{a + b}"
```

The docstring isn't optional—it's how AI models understand your tool. Think of it as your tool's user manual for AI.

##### Mistake 2: Wrong Return Types

```python
@mcp.tool()
def add(a: float, b: float) -> float:  # Returns float
    return a + b  # But LLMs work better with strings!
```

MCP tools can return any type, but returning formatted strings makes the results easier for LLMs to interpret and users to read.

##### Mistake 3: No Error Handling

```python
@mcp.tool()
def divide(a: float, b: float) -> str:
    return f"{a / b}"  # Boom! Division by zero crashes
```

Always validate inputs. Division by zero, negative square roots—handle these gracefully.

##### Mistake 4: Vague Resource URIs

```python
@mcp.resource("pi")  # Too generic
def get_pi():
    return "3.14159"
```

Use clear, namespaced URIs like `constants://pi`. It makes your resources discoverable and avoids naming conflicts.

---

### Solution: Calculator Server

**Note:** Please refer to the code available at `Exercises-Calculator-Server/exercises/exercise_3a/solution/calculator-mcp` for this lesson. This code will help you better understand the concepts covered and follow along with the lesson step by step.

Let's walk through the calculator solution and highlight the key patterns you'll use in every MCP server you build.

This solution highlights all three MCP primitives working together:

- **7 Tools** for mathematical operations
- **4 Resources** exposing mathematical constants
- **2 Prompts** guiding users in calculations

But more importantly, it shows you the FastMCP pattern that makes MCP server development so straightforward.

#### Setup: Three Lines That Matter

```python
import math
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("calculator")
```

That's it. You import FastMCP, create an instance with a name, and you're ready to build. Everything else is just decorating functions.

**Key Insight:** The server name ("calculator") is how clients will identify your server. Make it descriptive.

#### Pattern 1: Tools Are Just Functions

Look at the add tool (lines 17-26):

```python
@mcp.tool()
def add(a: float, b: float) -> str:
    """Add two numbers together.

    Args:
        a: First number
        b: Second number
    """
    result = a + b
    return f"{a} + {b} = {result}"
```

Three things make this a great MCP tool:

1. **Clear type hints** - `a: float, b: float` tells MCP what inputs to expect
2. **Descriptive docstring** - The LLM reads this to understand what the tool does
3. **Formatted output** - Returning a readable string instead of just the number

Notice we return `"2 + 3 = 5"` not just `5`. Why? Because when an LLM shows this to a user, the context matters.

#### Pattern 2: Error Handling Is Required

Look at the divide tool (lines 50-61):

```python
@mcp.tool()
def divide(a: float, b: float) -> str:
    """Divide first number by second number."""
    if b == 0:
        return "Error: Cannot divide by zero"
    result = a / b
    return f"{a} ÷ {b} = {result}"
```

**Critical detail:** We check for division by zero BEFORE attempting the calculation.

Same pattern in square_root (line 81-82) checking for negative numbers. This isn't optional—your tools must handle edge cases gracefully because they'll be called by AI agents that might not validate inputs.

#### Pattern 3: Resources Use URI Schemes

Check out the resources (lines 103-124):

```python
@mcp.resource("constants://math")
def get_math_constants() -> str:
    """Access common mathematical constants."""
    # Returns all constants

@mcp.resource("constants://pi")
def get_pi() -> str:
    """Get the value of pi (π)."""
    return f"π = {MATH_CONSTANTS['pi']}"
```

**Key pattern:** Resources use URI-style naming with schemes:

- `constants://math` - Returns collection of all constants
- `constants://pi` - Returns just π
- `constants://e` - Returns just e

This creates a logical hierarchy. Think of it like a file system:

- `constants://` is the "directory"
- `math`, `pi`, `e` are the "files"

**Pro tip:** Notice how `get_math_constants()` loops through the MATH_CONSTANTS dictionary (lines 6-11). We define constants once at the top, then reference them in resources. Keep data separate from access methods.

#### Pattern 4: Prompts Are Templates

Look at solve_equation (lines 130-141):

```python
@mcp.prompt()
def solve_equation(equation: str) -> str:
    """Help solve a mathematical equation or word problem."""
    return f"""Please help me solve this mathematical problem:

{equation}

Break down the solution step by step and use the calculator tools
available to perform the calculations. Show your work clearly."""
```

**What's happening here:**

1. The prompt takes user input (equation)
2. Returns a formatted instruction for the LLM
3. Explicitly tells the LLM to use the calculator tools

This is what makes prompts useful. You're not just passing data—you're providing context and instructions that help the LLM use your tools effectively.

#### The Subtle Details That Matter

##### Detail 1: Consistent Return Format

Every tool returns a formatted string:

- `"2 + 3 = 5"`
- `"√16 = 4.0"`
- `"25 is 50.0% of 50"`

This consistency makes it easy for LLMs to parse and present results.

##### Detail 2: Clear Arg Documentation

Look at the percentage tool (lines 87-97):

```python
def percentage(value: float, total: float) -> str:
    """Calculate what percentage one number is of another.

    Args:
        value: The value to calculate percentage for
        total: The total amount (100%)
    """
```

The Args section isn't just good documentation—FastMCP uses this to create the tool schema. The LLM reads these descriptions to understand what each parameter means.

##### Detail 3: Transport Configuration

The last line (line 159):

```python
if __name__ == "__main__":
    mcp.run(transport="streamable-http")
```

This makes your server accessible over HTTP. For local development, you could use stdio. The transport choice depends on your deployment:

- **stdio** for local, always-running processes
- **streamable-http** for network-accessible services

#### Common Questions About This Solution

**Q: Why use `math.sqrt()` instead of `** 0.5`?**
A: Clarity. `math.sqrt(n)` is more readable and handles edge cases better than `n ** 0.5`.

**Q: Why return strings instead of floats?**
A: User experience. When an LLM shows "2 + 3 = 5" it's immediately clear. If it just shows 5, the user loses context about what calculation was performed.

**Q: Why separate constants into their own resources?**
A: Flexibility. Sometimes you want all constants, sometimes just π. By providing both `constants://math` and `constants://pi`, you let clients choose the appropriate granularity.

**Q: Could I combine all tools into one "calculate" tool?**
A: Technically yes, but don't. Separate tools mean:

- Better discovery (LLM sees "add" and "subtract" as distinct operations)
- Clearer error handling (each tool validates its specific inputs)
- Simpler testing (test one operation at a time)

#### The Pattern You'll Reuse

Here's the template you've just learned:

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("your-server-name")

# Define your data
DATA = {...}

# Create tools
@mcp.tool()
def your_tool(arg: type) -> str:
    """Clear description."""
    # Validate inputs
    # Perform operation
    # Return formatted result

# Expose resources
@mcp.resource("scheme://identifier")
def your_resource() -> str:
    """What this resource provides."""
    return formatted_data

# Provide prompts
@mcp.prompt()
def your_prompt(context: str) -> str:
    """Guidance for using your tools."""
    return f"Instructions with {context}"

if __name__ == "__main__":
    mcp.run(transport="your-choice")
```

This exact pattern works for:

- **Database servers** (tools = queries, resources = schemas)
- **File servers** (tools = operations, resources = directories)
- **API servers** (tools = endpoints, resources = data)

#### What Makes This Solution "Good"

Five things make this a quality MCP server:

1. **Clear naming** - add, subtract, divide are unambiguous
2. **Error handling** - Division by zero, negative roots handled gracefully
3. **Consistent returns** - All tools return formatted strings
4. **Good documentation** - Every function has a docstring
5. **Logical organization** - Tools, resources, and prompts clearly separated

#### Testing This Solution

Want to see it in action? Run:

```bash
uv run server calculator_server.py
```

Then open MCP Inspector and you'll see:

- 7 tools in the tools panel
- 4 resources in the resources panel
- 2 prompts in the prompts panel

Try calling `add(2, 3)`. You'll get back "2 + 3 = 5". That's your MCP server responding through the protocol!

---

## LESSON 7: Integrating MCP Servers

### Introduction to Integrating MCP Servers

You are now ready to expand your agent's abilities far beyond conversation. In this module, you will learn how to connect your agents to the outside world, giving them the power to perform real-world tasks.

#### The Need for External Tools

An agent, by itself, is limited. It can reason and generate text, but it cannot read a file from your computer, check the status of a service, or analyze code in a repository. To become truly useful for complex jobs, an agent needs access to specialized tools and external data.

#### Connecting Agents and Tools

How do you connect an agent to all the different tools you might want to use? Building a custom integration for every single service is complicated and inefficient.

This is where a standardized approach comes in. You will explore the Model-Context Protocol (MCP), which provides a powerful and consistent way for agents and tools to communicate. Think of it as a universal adapter, allowing your agent to plug into services like GitHub or code analysis tools without needing a different connection for each one.

For example, imagine an agent that can:

- Automatically review a new piece of code for errors using a professional linting tool.
- Write a detailed quality report based on the tool's findings.
- Access a project's documentation on GitHub to answer specific questions for a new developer.

#### What You Will Learn

This is precisely what you will build. You will first see how to integrate an agent with a GitHub server to fetch and summarize files. Then, you will put your skills to the test by building your own automated code reviewer—an agent that uses an external tool to analyze code and provide actionable feedback.

By the end of this module, you will be able to build agents that don't just think—they do. You'll be equipped to extend their capabilities to solve practical problems by connecting them to the tools they need to get the job done.

#### Key Terms

- MCP (Model-Context Protocol)
- ESLint
- stdio
- Zod
- Async generator

---

### Demo: Integrating MCP servers with agents

Integrating external services into agents using Model-Context Protocol (MCP) creates a standard way for models to communicate with and use external tools. This demonstration shows how to build an agent that connects to a GitHub MCP server to fetch and summarize files from a repository.

The goal is to create a function that, given a repository owner, name, and file path, can fetch the file's content and provide a structured summary. This process shows how MCP standardizes access to external tools, allowing an agent to use services like GitHub without needing a custom API integration for each one.

#### Video Transcript

Welcome back. Up to now, our agents have been self-contained. They could reason, generate some text, but they can't reach out and interact with external services. We'll try to change that in this lesson.

Enter MCP, Model Context Protocol. MCP is an open standard that lets AI agents connect to external tools and services through a unified interface. You can plug in your GitHub server, like we're doing here, an ESLint server, a database server, whatever you like, as long as there is an MCP server for it. There are about 10,000 of them built already, or more. Your agent will get new capabilities without writing custom integration code.

In the demo, we will look at a GitHub file summarizer — an agent that connects to the GitHub MCP server, fetches a file from any public repository (we'll use the Anthropic one), and then returns a structured analysis. Let's look at the code here. The main thing we will deliver is a summarizeGitHubFile function using the Claude Agent SDK.

Let me walk you through the code. If I go to my index file, you can see I have my main function with a summarizePublicRepoFile. But before that, I want to show you a super bare-bones basic example. I'll comment that out, and I'm going to walk you through the code of this basic example.

Here, we have our bare-bones agent that we've been using throughout this course. We have a simple prompt, some options, and allowed tools, and then we just console.log the result. The interesting part here is that we're learning a new thing that you can put inside the options object: mcpServers. mcpServers takes a record of the name of the server and an McpServerConfig object. That's the type that you want to pass in. This type, if we explore it a bit further, can be any one of these four, and you can go through them at your own time. For now, I will focus on this stdio and the HttpMcpServerConfig. For stdio, I have the type, the command, the args, and the env. For the HTTP, I have the type as HTTP, the URL of the MCP server, and some headers. We will discover both of these in this lesson.

Close those out. So now that we add our mcpServers, just give it a name, claude-code-docs, because this is the documentation for Claude Code. They are nice enough to provide the MCP server so that our agents can read the Claude Code docs without ever leaving your agent logic. Here we provide the URL. We're using the HTTP type that we saw. There are no headers here, no authentication or anything like that.

That's the first thing we need to add to support the MCP servers in our agent. The second one is we need to allow all MCP tools, or whatever MCP tools we want, from the server to be used by our agent. Again, we're using allowedTools for that. The convention is you need to have `mcp__`, then the name of the server — in this case, it's claude-code-docs — and then `__`, and then the name of your tool. Here, we're just allowing all tools in the server.

We're asking Claude to use the docs MCP server provided to explain what hooks are in Claude Code. Here, we're just console-logging the response. We're checking for a successful result. To run this, again, it's npm run start.

Now, what we expect our agent to do here is it will look at the prompt, use the docs MCP server to explain what hooks are in Claude Code. It will not rely on its internal trained knowledge. It will go and look for an external source — in this case, the Claude Code docs — so we get accurate information. As you can see here, "based on the Claude Code documentation, here is what hooks are." What are hooks, you have key characteristics, you have common use cases, types of hooks, and things like that. This is all being pulled from live, up-to-date documentation, provided the server is kept up to date. That's a very basic use case for MCP.

Now we understand the syntax, how to add MCP servers to our agent. I want to walk you through the actual example that we're looking at in this demo. It's the summarizePublicRepoFile. Here in this function, I'm using a GitHub summarizer agent. I'm giving it the name of the owner, the name of the repo, and what file I want it to summarize. If I go into the code for this one, it has an owner, a repo, and a path, and it returns a GitHubFileSummary. That is just a Zod schema that we saw earlier. That's just to get structured output from our agent.

Now let's look at the agent code itself. We have our prompt, we'll look at in a second. We have our options, our model, allowedTools, outputFormat. This is just for structured output. The model is what model we're using. allowedTools allows any tool from the `mcp__github__*`. This star here means any tool in this server can be allowed. Now, here in our options, we added our mcpServers, we gave it a name, and the object, the McpServerConfig object. In this case, we're using a stdio with a command and some arguments, and we're giving it an environment variable here, because we want to use the GitHub one; I'm using GITHUB_TOKEN.

Now here I have a couple of interesting things. Another message type we're introducing in this demo is system. Message type system, and subtype init — it means what happens when the agent initializes. Now, when the agent initializes, we have a property on the message object called mcp_servers. We want to see what all our available MCP tools or MCP servers are, and whether or not they are connected. That's what this piece here does.

Then we're listening for assistant messages. Again, console-logging tool use, because I want you to see that we're actually invoking GitHub MCP server tools. Scroll down a bit. Then we're checking for our structured output as always, and we're returning the parsed output against the GitHubFileSummary schema.

Let's run this now and see how that's different. We will see a bunch of console.logs, but I think they are helpful to help you understand what's happening under the hood: npm run start.

Now I'm actually running the GitHub file summarizer. Summarizing the file from GitHub, as you can see, it identified the owner, the repo, and the path, and this is our system init. Available MCP tools — we have, this should say available MCP servers. This is the name of the server and the status. If it is not connected for whatever reason, if your token is not correct, it will say disabled or disconnected.

Now, these are all our messages. "I'll fetch and analyze the README file from the repo we provided." Then here we have our tool use, the name of the tool. This is pretty important. It identified that within the GitHub server, it has a tool called get_file_contents, and it's invoking that now, using the convention `mcp__` server name `__` tool name. We're giving it this input here. You don't have to write any code for this. The agent intelligently figures out what the tool is, what the input to the tool should be, and it passes that.

Here, we're invoking the tool. It successfully fetched the README.md file. Now we're using another tool. We're using structured output to get structured output from our agent. If you scroll all the way down to the bottom, this is a natural language summary of everything we figured out. This is the repository, that's the file, and now the purpose of the file, key sections, patterns, and a summary. This is what we asked our agent to do when summarizing files in our prompt.

I scrolled up to our prompt here. "Fetch and summarize the file from this repository." We have the information here, and then these are the steps. "Use the appropriate MCP tool." This is pretty important. If you do it explicitly, it limits how much the agent can drift, and it ensures to high confidence that we can actually use the tools provided to us. We analyze content and then return this structured data, which is exactly what our agent did here.

That's MCP with the Claude Agent SDK. Just to recap a little, the only thing you need to add is mcpServers inside options of your query object. You pass in your MCP servers here and make sure you're allowing the tools that you need from that MCP server.

#### Access the workspace

Access the workspace from the Cloud Resources tab and navigate to the lesson-09-mcp-integration/demo folder to find the demo code. If you want to run the code locally, you can also find it on GitHub here (opens in a new tab).

#### Project Setup

Before running the agent, the project environment needs to be set up.

**Install dependencies:** From the root directory of the repository, run the following command to install the necessary packages.

```bash
npm install
```

**Configure environment variables:** The agent needs an API key for the Anthropic model and a token for GitHub.

1. Copy the example environment file to a new .env file.

```bash
cp .env.example .env
```

2. Open the new .env file. The ANTHROPIC_MODEL is already set.
3. Provide a GitHub personal access token for the GITHUB_TOKEN variable. This is required to interact with the GitHub API.

**Note:** In the provided lab environment, the Anthropic credentials (ANTHROPIC_API_KEY and ANTHROPIC_BASE_URL) are already configured. For local development, these would need to be added to the .env file.

#### Troubleshooting common issues

- **Error: ANTHROPIC_MODEL is not set**: This error occurs if the .env file was not created. Make sure the `cp .env.example .env` command was run.
- **Error: API key not found**: In the lab environment, this should not occur. If running the project locally, ensure ANTHROPIC_API_KEY and ANTHROPIC_BASE_URL are set in the .env file.
- **GitHub API errors**: These usually indicate an issue with the GITHUB_TOKEN. Verify that it is a valid personal access token with the necessary permissions.

#### Running the Demo

To execute the agent, run the start command from the demo directory for this module.

```bash
npm start
```

The agent will connect to the GitHub MCP server, fetch the README.md file from the anthropics/claude-cookbooks repository, and print a structured summary to the console.

#### Code Explanation

The agent's logic is primarily in the src/github-summarizer.ts file. It demonstrates how to configure an MCP server, define a structured output, and process the results.

##### Defining the output structure

To ensure the agent returns data in a consistent format, a Zod schema is used. The GitHubFileSummarySchema defines the exact fields and types the agent should return, such as the repository name, file path, purpose, and summary.

```typescript
export const GitHubFileSummarySchema = z.object({
  repo: z.string().describe("Repository in format owner/repo"),
  path: z.string().describe("File path within the repository"),
  purpose: z.string().describe("The main purpose of this file"),
  keySections: z.array(z.string()).describe("Key sections or functions"),
  patterns: z.array(z.string()).describe("Notable patterns or techniques"),
  summary: z.string().describe("Brief overall summary"),
});
```

This schema is then converted to a JSON Schema format that the query function understands.

##### Configuring the MCP server in the query

The core of the integration happens inside the query function call. The mcpServers option is used to declare and configure the connection to the GitHub server.

- The key (github) is a local name assigned to the server.
- The command and args properties tell the SDK how to start the local MCP server process. The `npx -y` command automatically installs and runs the GitHub MCP server package without requiring manual confirmation.
- The env property passes necessary environment variables, like the GitHub token, to the server process.

The allowedTools option specifies which tools the agent can use. The pattern `mcp__github__*` grants the agent access to all tools provided by the github server. Tool names follow the format `mcp__<server-name>__<tool-name>`.

```typescript
for await (const message of query({
  prompt: generateMessages(userMessage),
  options: {
    mcpServers: {
      github: {
        command: 'npx',
        args: ['-y', '@modelcontextprotocol/server-github'],
        env: {
          GITHUB_PERSONAL_ACCESS_TOKEN: process.env.GITHUB_TOKEN || ''
        }
      }
    },
    model,
    allowedTools: ["mcp__github__*"],
    outputFormat: {
      type: "json_schema",
      schema: GitHubFileSummaryJSONSchema,
    },
  },
}))
```

##### Handling the structured output

The agent processes messages from the model in a loop. When a message of type result is received, it contains the final structured output. This output is then validated against the GitHubFileSummarySchema using parse() to ensure it matches the expected format before being returned.

```typescript
if (message.type === "result") {
  if (message.subtype === "success" && message.structured_output) {
    console.log("Structured output received, validating against schema...");
    return GitHubFileSummarySchema.parse(message.structured_output);
  }
}
```

#### Summary

This demonstration illustrated how to integrate an agent with an external service using an MCP server. The GitHub MCP server was configured within the query function's mcpServers option. By combining this with the allowedTools option and a Zod schema for outputFormat, a powerful agent was created that can interact with GitHub and return type-safe, structured data. This pattern provides a standardized and reliable way to extend an agent's capabilities.

#### Key Terms

- **Model-Context Protocol (MCP)**: A standard for how models communicate with and use external tools and services.
- **mcpServers**: An option in the query function used to declare and configure connections to MCP servers.
- **allowedTools**: An option in the query function that specifies which tools, including those from MCP servers, the agent is permitted to use. Tool names follow the format `mcp__<server-name>__<tool-name>`.

---

### Exercise: Building a Code Quality Reviewer

In this exercise, you will build a code quality reviewer agent. This agent will use a Model-Context Protocol (MCP) server to connect to an external tool, ESLint, to analyze JavaScript files. You will configure the agent to handle streaming data, check server connections, and return a structured quality report.

#### Goal

The goal is to complete the src/code-reviewer.ts file to implement the reviewCodeFile() function. This function will use an ESLint MCP server to lint JavaScript files and return a structured code quality report using a Zod schema.

#### Project structure

Access the workspace from the Cloud Resources tab and navigate to the lesson-09-mcp-integration/exercise/starter folder to find your starter code. If you want to run the code locally, you can also find it on GitHub here (opens in a new tab).

Your work will be focused on the src/code-reviewer.ts file. The project includes several other files to support the exercise:

- **src/config/mcp.config.ts**: Contains the configuration for the ESLint MCP server. You will need to complete this file.
- **src/sample-code/**: Contains three JavaScript files (clean.js, issues.js, errors.js) for your agent to analyze.
- **src/index.ts**: The test runner for the exercise. You do not need to modify this file. It will call your reviewCodeFile function and print the results.

#### Requirements

To complete this exercise, you will need:

- Node.js and npm installed.
- Your environment configured with an Anthropic API key.

#### Setup instructions

First, you need to install the necessary project dependencies.

1. From the root directory of the repository, run the installation command:

```bash
npm install
```

2. Next, set up your environment variables. Copy the example .env file to create a new .env file in the exercise's starter directory.

```bash
cp .env.example .env
```

3. Open the .env file and provide the required ANTHROPIC_MODEL. If you are working in a provided lab environment, the API key and base URL are already configured. For local development, you must also provide your ANTHROPIC_API_KEY and ANTHROPIC_BASE_URL.

#### Troubleshooting

- If you encounter an `Error: ANTHROPIC_MODEL is not set`, ensure you have created the .env file from the example.
- If you see an `Error: API key not found`, verify that your ANTHROPIC_API_KEY and ANTHROPIC_BASE_URL are correctly set in the .env file for your local environment.

#### Your tasks

Your task is to implement the missing logic in src/code-reviewer.ts. The file contains TODO comments to guide you.

##### 1. Implement the async generator

MCP servers require a streaming input. You must implement the generateMessages() async generator function. This function yields a single message object that contains the user's request. This pattern is necessary for handling streaming communication with tools.

- The generator should yield one object.
- This object should have a type of "user".
- The message property should contain the role and content for the user's prompt.

##### 2. Call the query function with MCP configuration

Next, you will call the query() function. You must configure it to use the ESLint MCP server.

- Pass the generateMessages(userMessage) generator to the prompt property.
- In the options object, use the imported mcpServersConfig for the mcpServers property.
- Set allowedTools to include the ESLint tool (mcp__eslint__lint) and the built-in Read tool.
- Use the provided CodeQualityReportJSONSchema for the outputFormat to ensure the agent returns structured JSON data.

##### 3. Handle the message stream

The query() function returns an async iterable. You need to loop through the messages and handle different message types to manage the agent's execution flow.

- **Check for init messages**: The first message from the stream will be of type init. You should inspect it to confirm the MCP server connected successfully. If the status is "failed", you should throw an error.
- **Log tool use**: When the agent uses a tool, it emits an assistant message. You can log the tool_use blocks from these messages to observe the agent's reasoning process.
- **Return the final result**: When the agent has finished its work, it will yield a result message with a subtype of "success". Parse the structured_output from this message using the CodeQualityReportSchema and return the validated data.

#### Run the exercise

Once you have completed the TODOs, you can test your implementation by running the start script from the exercise directory.

```bash
npm start
```

#### Success criteria

You will know you have successfully completed the exercise when:

- The script analyzes all three sample files (clean.js, issues.js, errors.js).
- The report for clean.js shows a high quality score (80 or higher).
- The reports for issues.js and errors.js correctly identify issues with the appropriate severity.
- Each report is structured correctly with all required fields: filename, qualityScore, issues, summary, categories, and recommendations.
- Your code verifies that the MCP server connection was successful before proceeding with the analysis.

---

### Exercise Solution: Building a Code Quality Reviewer

This solution demonstrates how to build an automated code quality reviewer. An agent will be created that integrates with an ESLint Model-Context Protocol (MCP) server to analyze JavaScript files, identify issues, and generate a comprehensive, structured report.

#### Video Transcript

Welcome back. In the exercise, you were asked to complete a code quality reviewer. The deliverable for this was a reviewCodeFile function. This should create an agent using the Claude Agent SDK that uses the ESLint MCP server to lint and analyze some code quality issues in some given sample code.

First, let's look at the sample code. Come here — I have a clean file, I have a file with errors, and I have a file with a lot of issues. Here it's unused vars, there's unused, there are some global variables and things like that. There is a use of eval. We need our agent to analyze all of these issues in this file.

Let me walk you through the code for the solution. Here, we have our agent, we have our function, and here we have our prompt: "a code quality reviewer with access to ESLint via MCP." That is pretty important, because then it limits the drift of our agent. It knows what tools it needs to use. "Analyze the JavaScript file and provide a comprehensive quality report," and we pass in a file, one of these three. Here, I have a bunch of things I want the agent to do. Calculate the quality score is one of them — start at 100 and subtract 10 for each error, each warning, for each info, and things like that.

Here is my main agent code. I have my prompt, which we just saw, and in options, the most important part is that we have mcpServers here. Then we have a configuration object for our MCP server. I look at my config folder. I have an mcp.config.ts just to not clutter the code in one file. I have my eslint server; it's of type stdio, uses a command npx, and then some arguments here to run the ESLint MCP server. The tools we want to allow are `mcp__eslint__lint`. These are the tools from the server that we want to allow our agent to use, which is what we specify here under allowedTools. We also want to Read, because we want to read these files before we lint them. Then we have some output format just to get a consistent JSON from the agent.

The rest of the code just checks for whether, in the initialization stage of the agent, all mcpServers are running and connected. If there is any that have failed — in this case, we just have one — but if it has failed, we will show that it has failed to connect. Then I'm console-logging some tool use blocks here just so you can see that we're actually invoking the correct tool, and then I'm handling some errors here. At the end, I return structured output like we saw earlier.

Then in my index file, that's where I actually run the code. I have a main function that runs reviewCodeWithIssues. Here at the top, we're analyzing the code with issues, which is this file here in my sample code, the one we checked, the issues.js. Here, it just says "I'm reviewing the file in the path," and then we invoke our reviewCodeFile function. Then I have a helper function here to print the report, basically just making sure that the console logs we get are nice and tidy.

Let's run this and see what happens. First let me clear this out. Then we navigate to our lesson-09-mcp-integration/exercise/solution, then npm run start. Here, we're analyzing some JavaScript files — specifically the code with issues. It says the path to the file, it's correctly invoking the `mcp__eslint__lint` file, reading the file, then linting again. Then it should spit out a comprehensive structured report.

Here, we're preparing our structured output, and that's our full linting report. That's the file name, the quality score is 60 out of 100. We have a summary here, the total number of issues, how many errors, warnings, and info. This all comes from the actual running of the lint command on this file. If you were to run the lint command on the file, you would get a similar report. But then Claude is summarizing everything in natural language. As you can see here, all the issues it found, and all the recommendations.

Here I have some eval, like a very minor eval here, just with the expected issues we need to find. We need to find no-unused-vars. It correctly found it. We need to find no-var, use const instead. Here it is, and then we don't need eval. It should find no-eval here, line 5, and then no-console here, the warning in issue number 4. It correctly identified all of my expected issues and a little more than that, and also came up with recommendations. That's how you solve that problem.

#### Access the workspace

Access the workspace from the Cloud Resources tab and navigate to the lesson-09-mcp-integration/exercise/solution folder to find the solution code. If you want to run the code locally, you can also find it on GitHub here (opens in a new tab).

#### Step-by-step walkthrough

This walkthrough breaks down the core logic in the src/code-reviewer.ts file, which is the main deliverable for the exercise.

##### Step 1: define the output structure with zod

Before building the agent, the exact shape of the data to be received must be defined. Zod schemas are used to create a detailed CodeQualityReport structure. This ensures the final output is predictable and type-safe. The LintIssueSchema includes a fix field, which contains a suggested code snippet or a description of how to resolve the issue.

The main schema, CodeQualityReportSchema, combines several smaller schemas for issues, a summary, and categories. It is defined as follows:

```typescript
export const CodeQualityReportSchema = z.object({
  filename: z.string(),
  qualityScore: z.number().min(0).max(100),
  issues: z.array(LintIssueSchema),
  summary: IssueSummarySchema,
  categories: IssueCategoriesSchema,
  recommendations: z.array(z.string()),
});
```

This Zod schema is then converted into a JSON schema format that the agent can understand using the zod-to-json-schema library.

##### Step 2: configure the MCP server

The agent needs to know how to start and communicate with the ESLint tool. The configuration in src/config/mcp.config.ts tells the SDK to launch the ESLint MCP server using a standard npx command.

This configuration is shown here:

```typescript
export const mcpServersConfig: Record<string, McpServerConfig> = {
  eslint: {
    type: "stdio",
    command: "npx",
    args: ["-y", "@eslint/mcp@latest"],
    env: {},
  },
};
```

This configuration allows the agent to treat ESLint as a tool it can call directly.

##### Step 3: create the main agent function

The reviewCodeFile function contains the main logic. It starts by creating a detailed prompt that guides the agent. This prompt is critical, as it tells the agent:

- Its role (a code quality reviewer).
- Which tools to use (mcp__eslint__lint and Read).
- The specific analysis steps to perform (identify issues, categorize them, calculate a score).
- The requirement to return the final analysis in the structured JSON format.

The beginning of the function and its prompt are structured like this:

```typescript
export async function reviewCodeFile(filePath: string): Promise<CodeQualityReport> {

  const userMessage = `You are a code quality reviewer with access to ESLint via MCP.

Analyze the JavaScript file and provide a comprehensive quality report.

File path: ${filePath}

ANALYSIS REQUIREMENTS:
// ... (detailed instructions from the code) ...
Return the complete quality report in the structured JSON format.`;

// ... function continues
}
```

##### Step 4: invoke the agent with query

The query function is called with the prompt and a set of options. These options are essential for integrating with the MCP server and getting structured output.

- **mcpServers**: Links to the server configuration from Step 2.
- **allowedTools**: Grants permission for the agent to use the ESLint MCP tool and the built-in Read tool.
- **outputFormat**: Provides the JSON schema generated in Step 1, forcing the final output to match the desired structure.

The call to the agent looks like this:

```typescript
for await (const message of query({
  prompt: generateMessages(userMessage),
  options: {
    mcpServers: mcpServersConfig,
    model,
    allowedTools: [...eslintTools, 'Read'],
    // Structured output configuration
    outputFormat: {
      type: "json_schema",
      schema: CodeQualityReportJSONSchema,
    },
  },
})) {
  // ... message processing
}
```

##### Step 5: process the result and validate the output

The code iterates through messages from the agent. It includes logic to check the MCP server connection status in the init message.

The most important part is handling the result message. When a successful result with structured_output is received, the function uses the Zod schema (CodeQualityReportSchema.parse) to validate and parse the JSON. This converts the raw JSON into a typed JavaScript object, which is then returned.

This final processing step is handled with the following logic:

```typescript
} else if (message.type === "result" && message.subtype === "success" && message.structured_output) {
  return CodeQualityReportSchema.parse(message.structured_output);
}
```

If the agent fails to produce a valid report, the function throws an error.

#### Common mistakes to avoid

- **Forgetting to list tools in allowedTools**: If an MCP server is defined but its tools (e.g., mcp__eslint__lint) are not included in the allowedTools array, the agent will not have permission to use them and the request will fail.
- **Mismatch between prompt and schema**: The instructions in the prompt should align with the fields in the outputFormat schema. If the agent is asked to produce data that does not fit the schema, it may struggle to generate a valid response.
- **Not handling MCP server errors**: The solution code includes a check for the MCP server status in the init message. In a production application, it is important to handle cases where the server fails to start, as this will prevent the agent from using its tools.

#### Takeaways

This exercise demonstrates how to integrate external, specialized tools with a Claude agent using MCP. By combining a powerful local tool like ESLint with the reasoning capabilities of a large language model, sophisticated automated workflows can be built. Using structured output with Zod schemas ensures that the data received is reliable, valid, and easy to work with in application code.

---

### Module Summary

This module covered building agents that connect to external tools using the Model-Context Protocol (MCP), a significant step in creating more powerful and specialized AI assistants.

The progression was from understanding the theory of MCP to hands-on application, culminating in an agent that connects to a GitHub MCP server to fetch and summarize files from a repository. This process required careful configuration, a clear understanding of structured data, and the ability to manage communication between the agent and an external service.

#### Practical applications

Agents can be created to leverage specialized tools to perform complex tasks. For example, an assistant can be built to interact directly with a code repository for automated quality checks, or one that pulls data from a live service to generate summaries. This ability to integrate with external systems is a foundational skill for building practical, real-world automations.

#### Further practice

To continue practicing, consider connecting an agent to a different external tool. A simple agent could use an MCP server to connect to a project management tool's API. The agent could then fetch and summarize open tasks for the day, creating a practical workflow.

The exercises in this module demonstrated how to extend an agent's functionality in a standardized and reliable way, a key step in building more intelligent and useful agents.

#### Key Terms

- **MCP (Model-Context Protocol)**: A protocol that allows Claude agents to communicate with and control external tools or servers running in your environment.
- **ESLint**: A popular static code analysis tool used to find and fix problems in JavaScript code.
- **stdio**: Standard input/output. In the context of MCP, it refers to a transport mechanism where the agent communicates with a tool's process through its standard input and output streams.
- **Zod**: A TypeScript-first schema declaration library used to define data structures and validate that the agent's output conforms to them.
- **Async generator**: A special type of function that can be paused and resumed, allowing it to produce a sequence of values over time. It is used for streaming data to the query function.

---

## LESSON 8: Build an Inventory Agent with MCP Tools

### Introduction to Tool Design and MCP Integration

#### Your Job

Picture yourself as the platform engineer at a retail chain that just decided to put an AI agent in front of its store-operations team. The agent can check stock, change prices, authorize returns, and flag suspected theft across dozens of warehouses. On a good day it saves hours. On a bad day it calls the wrong tool, or pushes a price change nobody approved, on real merchandise in a real store.

Here is the part that surprises people: the thing that decides whether that agent is safe to ship is not the model. It is the layer you build around the model. The tool descriptions, the error contract, the selection policy. That layer is your job, and it is the difference between an agent demo and an agent a business will actually let near its pricing system.

In this lesson you build that layer for a multi-location retail chain. The shape of the work transfers far beyond retail: the same patterns hold for any agent that touches money, inventory, or customer records, where a wrong call does real damage downstream.

In this lesson, you'll learn how to:

- Return structured tool results that tag every failure with a category an agent can act on
- Write differentiated tool descriptions that keep an agent from confusing tools that share an input
- Split a monolithic tool into focused, single-purpose tools
- Distribute a small, reliable tool set across an agent and set tool_choice per workflow
- Select the correct built-in or custom tool for a given task

By the end of this lesson, you'll be able to design the tool layer that makes an agent safe enough to ship, and carry the same patterns into any domain where a wrong tool call does real damage: payments, account changes, scheduling, anything that writes to a system of record.

#### See the Finished Project

The short video below walks through the finished agent handling two real requests back to back, so you can see the payoff before you build it. In the first, a user asks how many units of SKU-1001 are on hand in the WH-EAST warehouse, the warehouse API times out, and the agent recovers on its own. In the second, a clerk without approval asks to change a price, and the agent refuses to make the change and escalates instead. That contrast is the whole point: an agent that recovers from a flaky call without help, and stops cold on an action that needs a human.

#### What You'll Build

A Python MCP tool server for a multi-location retail chain. It exposes four single-purpose tools, returns one structured result envelope from every tool, scopes the agent to a small reliable tool set with a tool_choice policy per workflow, and includes a framework for choosing the right tool for a task. A runnable command-line demo replays a real captured agent session offline, so you can show it without live API access.

#### How the Lesson Unfolds

You assemble the tool server across four exercises. Each one picks up where the previous left off, and each leaves the project runnable with its tests passing.

| Part | What you add |
|------|--------------|
| 1. Structured Tool Results | The shared structured-error contract every tool returns, with the four failure categories an agent can act on. |
| 2. Differentiated Tool Descriptions | Four single-purpose tool descriptions that keep the agent from confusing tools that share an input. |
| 3. Tool Distribution and Choice | The tool-distribution and tool_choice policy that scopes a small, reliable tool set per workflow. |
| 4. Built-in vs. Custom Selection | The framework for picking the right built-in or custom tool for each task. |

By the end of Part 4, the whole server runs end-to-end with a green test suite you can show as a portfolio example.

#### Resources

- Starter code: 01-structured-tool-results/starter/
- Anthropic Messages API tool use (opens in a new tab)
- Model Context Protocol tool specification

---

### Designing Tool Results an Agent Can Act On

#### Developing Your Intuition About Structured Tool Results

Let's start with a small story that contains the whole idea. Your inventory agent calls a tool, and the tool fails. The handler raises an exception, or returns the string "error: something went wrong." Now picture the agent on the other side of that result, trying to decide what to do next. Should it try again? Give up? Ask a human? It cannot tell. The failure arrived with no information about its own nature, so the agent is left to guess.

Here is the lesson buried in that: a failure that does not say what kind of failure it is forces the agent to guess, and a guessing agent is exactly the agent you cannot ship. Put two failures from the same tool side by side. A warehouse API times out. A clerk tries to change a price without approval. Both are failures, but the right reaction could not be more different. The timeout is worth retrying in a second. The unapproved price change must never be retried as-is: it needs a human to approve it first. The only way the agent can tell them apart is if the result itself carries a category that says which kind of failure this was.

That is the whole idea behind a structured tool result. One envelope from every tool. On success it carries the data. On failure it carries a category the agent can act on. In the demo below, watch the four categories come to life through the agent loop, and hold one question the whole time: when does a result that looks like nothing actually mean success?

#### Key Steps

1. **One envelope for everything.** `ToolResult.ok(data)` for success, `ToolResult.fail(category, message)` for failure. Every handler returns this and never raises across its boundary.
2. **The category does the work.** transient, validation, business, and permission each imply a different agent reaction. Only transient is retryable, so retryability is derived from the category, never set by hand at each call site.
3. **Zero is a real answer.** A SKU with zero units returns `isError: false` with `quantity: 0`. That keeps an empty-but-valid result distinct from a warehouse that could not be reached.
4. **Block before you mutate.** The unapproved price change returns a permission failure before any value is written, so a blocked request leaves no trace.

#### Why It Works

The category is the contract between the tool and the agent. Here is the part worth holding onto: the decision of what to do about each category lives in the harness loop around the model, not in the model itself. The harness retries transient failures and halts on permission failures. Because that recovery logic is deterministic, the agent behaves the same way no matter which model is driving it. Good error design moves the recovery decision out of the model's hands and into code you can test.

#### Code Reference

The envelope built in the demo, with retryability derived from the category in one place:

```python
_RETRYABLE = {ErrorCategory.TRANSIENT}

@classmethod
def ok(cls, data: dict) -> "ToolResult":
    return cls(is_error=False, data=data)

@classmethod
def fail(cls, category: ErrorCategory, message: str) -> "ToolResult":
    return cls(is_error=True, error_category=category,
               is_retryable=category in _RETRYABLE, message=message)
```

The inventory project applies this one envelope across all four tools (check_stock, update_price, process_return, flag_shrinkage). You'll write it in the exercise.

#### Related Resources

- MCP tool result isError convention (opens in a new tab)
- Anthropic Messages API tool use

---

### Exercise: Returning Structured Tool Results

Picking up from the demo: you saw how a result envelope and its error category let an agent decide whether to retry, stop, or escalate. The starter scaffold hands you the packaged project, the dataset, the tests, the MCP server, and the agent loop. In this exercise you write the error contract those pieces depend on.

#### The Core Idea

You are building the structured result that every tool in this project returns. The mental model is one envelope, two shapes. A success carries data and nothing else. A failure carries a category, a human-readable message, and a retryability flag derived from the category. The four categories are transient, validation, business, and permission, and the category is what an agent reacts to.

Keep one thing in mind as you write the handlers. The recovery decision is not yours to make inside the tool. Your job is to label the failure correctly. The harness loop decides what to do with that label, and it can only be as smart as your labels are accurate. A mislabeled failure is worse than no label at all, because the agent will trust it.

#### Now Apply It to the Inventory Tools

You are the retail operations engineer building the inventory agent. Before any tool can be described or wired into the agent, every handler needs to speak the same result language. You will implement that contract and the four tool handlers that return it.

#### What You'll Build

The ToolResult envelope and the four inventory handlers (check_stock, update_price, process_return, flag_shrinkage), each returning a ToolResult and never raising, plus the escalation payload used when an action is blocked.

#### Requirements

- A success result has `isError: false` and carries only its data payload, no error fields.
- A failure result has `isError: true`, an errorCategory, a message, and an isRetryable flag derived from the category. Only transient is retryable.
- A malformed or unknown SKU is a validation failure; an unreachable warehouse is transient; a return past its window is business; a price change without approval is permission.
- A stock lookup for a SKU with zero units is a success with quantity 0, not an error.
- An unapproved price change is blocked before any value is mutated.
- No handler raises an exception across its boundary.

#### What This Proves

Mapping each real inventory failure to the correct category, and keeping zero-stock on the success path, is exactly the skill of returning structured tool results an agent can act on. Get the labels right here, and every later exercise can trust them.

#### Resources

- Starter code: 01-structured-tool-results/starter/
- MCP tool result isError convention (opens in a new tab)
- Anthropic Messages API tool_result field (opens in a new tab)

#### Verify

```bash
.venv/bin/pytest tests/test_structured_errors.py
```

#### Troubleshooting

- **A success result still shows errorCategory or message keys.** Your to_wire is not dropping None fields. Serialize with the by-alias, exclude-none options so a success carries only isError and data.
- **isRetryable is True for a validation or business failure.** You are setting retryability by hand instead of deriving it. Only membership in _RETRYABLE (just transient) should make a result retryable.
- **A price actually changed even though approval was missing.** The permission check is running after the mutation. Move the approval check above the line that writes the new price.

#### Going further (optional)

- Add a fifth category for rate-limiting and decide whether it should be retryable.
- Add a structured retry_after hint to transient failures and have the demo loop respect it.

---

### Solution: Returning Structured Tool Results

#### Key Takeaways

- **One envelope, two shapes.** A success carries data; a failure carries a category an agent can act on. Every handler returns this and never raises across its boundary.
- **Derive retryability, never set it by hand.** Looking up the category in _RETRYABLE keeps the rule in one place, so no caller can mislabel a validation error as retryable.
- **An empty-but-valid result is a success.** Zero stock returns `isError: false` with `quantity 0`. Modeling it as an error teaches the agent to retry or escalate something that is already correct.

#### Step-by-Step Solution

##### Step 1: The envelope (errors.py)

`ok` builds a success; `fail` records the category and message and looks up retryability, so the result, not the caller, owns the recovery signal.

```python
_RETRYABLE = {ErrorCategory.TRANSIENT}

@classmethod
def fail(cls, category: ErrorCategory, message: str) -> "ToolResult":
    return cls(is_error=True, error_category=category,
               is_retryable=category in _RETRYABLE, message=message)
```

##### Step 2: The category decisions (service.py)

Each handler validates first, then encodes its one domain rule. The price handler blocks before it writes, which is the whole point of a permission category.

```python
if not manager_approved:
    return ToolResult.fail(
        ErrorCategory.PERMISSION,
        f"Price change for {sku} requires manager approval; no change was made.",
    )
# ...only past this line is the price mutated
```

Validation, transient, business, and permission each come from a specific condition: a malformed SKU, an unreachable warehouse, a return past its window, a missing approval.

##### Step 3: Zero is success

check_stock returns `ToolResult.ok({... "quantity": quantity})` even when quantity is 0. That keeps a valid empty answer distinct from an unreachable warehouse, which is the edge case the skill is really about.

#### What You Just Proved

You took four failures that look alike from the outside and gave each one a category that an agent can act on, while keeping a valid zero result on the success path. That is the core of structured tool results: the tool reports what kind of thing happened, and the agent's recovery logic reads that label instead of guessing. At work this is what lets an agent retry a flaky call on its own and stop cold on one that needs a human.

#### Solution Code

Compare your work to the full solution in 01-structured-tool-results/solution/.

#### Common Mistakes to Avoid (Optional)

- **Treating an empty result as an error.** It is tempting to flag zero stock as a failure so the agent "knows" there is nothing there. In practice that pushes the agent to retry or escalate a correct answer. Return it as a success with quantity 0.
- **Setting isRetryable by hand at each call site.** Sooner or later someone marks a validation error retryable and the agent loops on bad input. Derive it from the category in one place.
- **Validating after acting.** If the permission or validation check runs after the mutation, a blocked request can still leave a side effect. Check first, act second.

---

### Writing Descriptions That Stop Misrouting

#### Developing Your Intuition About Tool Descriptions

Let me start with a moment from the inventory project that gave the whole idea away. I had two tools, check_stock and process_return, and both of them took a product id. A customer typed "I want to send this back," and the agent called check_stock. It read the on-hand quantity, reported it cheerfully, and never started the return. The handler was fine. The schema was fine. The thing that failed was the description.

Here is what I had to absorb: a tool description is not documentation for a human reader. It is the main text the model reads when it decides which tool to call. When two tools both fit the request, the description is the tiebreaker. So a vague description is not a cosmetic issue. It is a routing bug waiting for the right sentence to trigger it.

The fix is small and almost boring: a boundary clause. Each description says, in plain words, what the tool is not for, and it names the neighbor. "Do not use this to process a return. For that, use process_return." That one sentence is what turns two look-alike tools into two distinct ones the agent can tell apart.

There is a second instinct I want you to catch early too. When you have several related operations, it feels tidy to expose one big tool with a mode or action parameter. In the demo below I'll show you why that backfires, and I'll split it into four. As you watch, keep one question in mind: for each request, what tells the model this tool and not its neighbor?

#### Key Steps

1. **Give every description the same skeleton.** Purpose, inputs, outputs, an explicit "do not use for" boundary, an example query, and an edge case. A fixed shape forces you to state the boundary every time, even when you think the tool is obvious.
2. **Name the neighbor.** Because check_stock and process_return share an input, each one's boundary names the other. That is what prevents misrouting between look-alikes.
3. **Split the monolith.** Replace one `manage_inventory(action=...)` tool with four single-purpose tools. Each gets a typed schema and a precise description. No catch-all mode parameter remains.
4. **Keep steering out of the system prompt.** The descriptions do the routing. Hard-coding "if the user says price, call update_price" in the system prompt overrides good descriptions and brings back the coupling you just removed.

#### Why It Works

The model routes on descriptions, so the description is where reliability is won or lost. A fixed skeleton makes precision a habit instead of an afterthought, and an explicit boundary turns two ambiguous tools into two distinct ones. Splitting the monolith matters for the same reason: a tool that does one thing can be described in one precise paragraph, and a precise paragraph is exactly what the model needs to choose well.

#### Code Reference

The shared-input boundary that fixes the misrouting:

```python
"check_stock": ToolContract(
    purpose="Read-only lookup of on-hand quantity for one SKU at one warehouse.",
    inputs="sku: str, warehouse_id: str",
    outputs="on_hand: int",
    boundaries="Do not use this to process a return; for that, use process_return. "
               "A zero result means in stock = 0, not an error.",
    example_query="How many of SKU-1001 are on hand in the east warehouse?",
    edge_case="Unknown SKU returns a not-found result, not a zero.",
)
```

Each look-alike tool names its neighbor in the boundary, and the monolithic `manage_inventory(action=...)` tool becomes four single-purpose tools. You will write all four contracts in the exercise.

#### Related Resources

- Anthropic tool use overview (opens in a new tab)
- Anthropic cookbook: tool use

---

### Exercise: Designing Differentiated Tool Descriptions

Picking up from the previous exercise: every handler now returns a structured ToolResult. The handlers work. What they cannot do yet is help the agent decide which one to call. In this exercise you write the descriptions the agent reads to make that choice.

#### The Core Idea

Here is the skill in one line: you are writing the descriptions that drive tool selection, and splitting one would-be monolithic tool into four single-purpose ones. The mental model from the demo is the thing to keep in front of you. The description is the model's decision input, and a boundary clause is how you keep two similar tools apart.

Two of your tools, check_stock and process_return, share a product-id input. That shared shape is exactly what makes them easy to confuse, so each of their descriptions must name the other in a "do not use for" clause.

**Heads up:** a mode parameter is a signal, not a feature. The moment a tool needs a mode or action parameter to decide what it does, it should have been more than one tool. Keep each tool focused on one job, and the descriptions stay precise.

#### Now Apply It to the Inventory Tools

You are the engineer on the inventory agent, and your handlers work, but the agent still cannot reliably choose between them. Two of them take the same product id, and right now nothing in their descriptions tells them apart. You will write the four tool contracts and the intent router that encodes their boundaries.

#### What You'll Build

The four ToolContract descriptions in contracts.py (purpose, inputs, outputs, boundary, example, edge case for each), and the priority-ordered keyword lists in router.py that resolve a natural-language intent to exactly one tool.

#### Requirements

- The server registers exactly four tools and no catch-all: check_stock, update_price, process_return, flag_shrinkage.
- Each description states purpose, inputs, outputs, an explicit boundary, an example query, and an edge case.
- check_stock and process_return each name the other in their boundary clause.
- The router resolves each representative intent to the correct single tool, with more specific intents checked before general stock-availability phrasing.
- No tool exposes an action, mode, operation, or command selector parameter.

#### What This Proves

Writing boundaries that separate two tools sharing an input, across four single-purpose tools, is the skill of designing descriptions an agent can route on.

#### Resources

- Starter code: 02-differentiated-tool-descriptions/starter/
- docs/monolithic_antipattern.md in the project for the split rationale.
- Anthropic tool use overview (opens in a new tab)

#### Verify

```bash
.venv/bin/pytest tests/test_tool_definitions.py
```

You are done when the tests pass.

#### Troubleshooting

- **The agent keeps calling check_stock for a return (or vice versa).** Your boundary clauses are missing or do not name the other tool. Each shared-input description has to say what it is not for and point at its neighbor.
- **A tool's input schema shows the parameters nested under an args key.** That happens when a tool takes a single Pydantic-model parameter. Use flat, typed function parameters (for example, `sku: str, warehouse_id: str`) so the fields appear at the top level of the schema where the model expects them.
- **The router sends "return this item" to check_stock.** Your keyword order is too general first. Check the specific intents (shrinkage, return, price) before the broad availability keywords so the first match is the right one.

#### Going further (optional)

- Add a fifth inventory operation and write its contract so it does not overlap the existing four.
- Write a short test that fails if any future description drops its boundary clause.

---

### Solution: Designing Differentiated Tool Descriptions

#### Key Takeaways

- **The description is the model's routing input.** Boundaries are what keep look-alike tools apart, so write them deliberately for any two tools that share an input shape.
- **A fixed skeleton makes precision a habit.** Purpose, inputs, outputs, boundary, example, edge case. The same six fields every time means you never forget the boundary.
- **Four single-purpose tools beat one mode-driven tool.** Each one can be described precisely, and a precise description is what the model needs to choose well.

#### Step-by-Step Solution

##### Step 1: The shared-input boundary (contracts.py)

check_stock and process_return both take a product id, so each names the other in its boundary. That mutual pointing is the part of the skill that prevents misrouting between tools that share an input shape.

```python
"check_stock": ToolContract(
    purpose="Read-only lookup of on-hand inventory quantity for one SKU at one warehouse.",
    boundaries="Do not use this to process a return or any write. It only reads "
               "availability; to take back merchandise use process_return. "
               "A zero result means in stock = 0, not an error.",
    # ...inputs, outputs, example_query, edge_case
)
```

##### Step 2: The router encodes the same boundaries (router.py)

Specific intents are checked before general ones, so the first match is the correct one.

```python
_INTENT_KEYWORDS = [
    ("flag_shrinkage", ("shrinkage", "loss", "missing", "theft", "stolen")),
    ("process_return", ("return", "refund", "rma")),
    ("update_price",   ("price", "markdown", "reprice", "discount")),
    ("check_stock",    ("in stock", "on hand", "how many", "available")),
]
```

Ordering expresses the same boundary logic as the descriptions, as priority.

##### Step 3: Exactly four tools, no catch-all

The server registers the four named tools and nothing else. This is the decomposition that replaced the monolithic `manage_inventory(action=...)` tool: one job per tool, one precise description per job.

#### What You Just Proved

You gave two tools that share a product-id input descriptions that point at each other, and you kept every tool single-purpose instead of hiding four behaviors behind one mode parameter. That is tool design used as a reliability lever: the agent now routes correctly because the descriptions make each tool's job, and its limits, unambiguous. This is the work that separates an agent that occasionally calls the wrong tool from one a business can rely on.

#### Solution Code

Compare your work to the full solution in 02-differentiated-tool-descriptions/solution/.

#### Common Mistakes to Avoid (Optional)

- **Descriptions that read like marketing.** "Powerful tool for all your stock needs" tells the model nothing. State purpose, inputs, outputs, and what the tool is not for.
- **Steering in the system prompt.** Adding "if they mention price, use update_price" overrides the descriptions and recreates the coupling you removed. Let the descriptions route.
- **A mode parameter creeping back in.** The first time a tool needs `action="..."` to decide what it does, split it. One tool, one job.

---

### Choosing How an Agent Picks Its Tools

#### Developing Your Intuition About Tool Distribution and Choice

Let me start with the moment on the inventory project where this clicked. I had four tools that worked, with descriptions sharp enough to tell apart. And the agent still misbehaved. A customer asked to send an item back, the agent processed the return, and it never checked stock first. The handlers were fine. The descriptions were fine. What was missing was a decision I had not made yet: how the agent was allowed to choose.

Here is what I had to absorb. Two questions govern an agent's tools, and they are separate. The first is which tools the agent even sees. The second is how it is allowed to choose among them. Good descriptions answer neither. They make each tool legible, but they do not decide the shape of the list, and they do not decide whether the model may answer in plain text or must call something.

Distribution comes first. It feels generous to hand an agent every tool you own. The opposite is true: selection gets worse as the list grows. A focused set of four or five scoped tools is easy to choose from. Eighteen tools, and the model starts guessing. So part of the design is restraint, and part is making sure no out-of-scope tool quietly leaks into the list.

Then the choosing. The Messages API gives you three tool_choice modes, and the right one depends on the workflow. In the demo below, watch for one thing: for each workflow, what governs the agent, the list it sees or the way it is told to choose?

#### Key Steps

1. **Scope the list.** anthropic_tool_schemas returns exactly the four registered tools as {name, description, input_schema}. Nothing out of scope is added.
2. **Stay within the guideline.** Four tools sits inside the four-to-five-per-agent range that keeps selection reliable. The longer the list, the more the model guesses.
3. **Match the mode to the workflow.** Force a single tool when sequence matters, use any when a structured call is required, use auto when the model should decide.
4. **Guard the sequence.** A small application-layer guard refuses process_return until a check_stock has been recorded, backing up the forced-first-turn choice.

#### Why It Works

The tool list and the choice mode are the two levers that turn good descriptions into reliable behavior. A short, scoped list keeps the model's decision easy. The right tool_choice per workflow makes the agent decisive where it should be and free where it should be. And remembering that forced selection is per-turn keeps a sequencing rule from turning into an infinite loop.

#### Code Reference

One mode per workflow, the choice lever applied to concrete retail workflows:

```python
def tool_choice_for(workflow: Workflow) -> dict[str, str]:
    if workflow is Workflow.VERIFY_BEFORE_RETURN:
        return {"type": "tool", "name": "check_stock"}   # force the first turn
    if workflow is Workflow.GUARANTEED_TOOL:
        return {"type": "any"}
    return {"type": "auto"}
```

The forced branch steers only the first turn; later turns use auto so the conversation can move on. You will write this mapping, the scoped schema list, and the return guard in the exercise.

#### Related Resources

- Anthropic tool use overview (opens in a new tab)
- Anthropic Messages API: tool_choice

---

### Exercise: Distributing Tools and Setting tool_choice

Picking up from the previous exercise: four well-described tools are registered with the server. The descriptions tell the agent what each tool is for. What they do not decide is which tools the agent sees and how it is allowed to choose among them. In this exercise you set both policies.

#### The Core Idea

Here is the skill in one line: you are setting two policies, tool distribution and tool_choice, on top of tools that already work. The mental model from the demo is the thing to keep in front of you. Keep the tool list short and scoped so selection stays reliable, then match the choice mode to the workflow. Force a single tool when sequence matters, use any when a structured call is required, use auto when the model should decide.

Two of your tools encode an ordering rule: a return must be preceded by a stock check. That rule lives in two places, the forced first turn and an application-layer guard, so the agent never processes a return it has not verified.

**Heads up:** forcing a tool is a per-turn decision, not a setting for the whole conversation. If you force the same tool on every turn, the agent is compelled to call it again as soon as it returns, and the loop never ends. Steer the first turn, then move to auto.

#### Now Apply It to the Inventory Agent

You are the engineer on the inventory agent. The four tools exist and are described, but nothing yet decides which of them the model receives or how it chooses. You will assemble the schema list the model sees, write the policy that governs its choice, and enforce the rule that a return must follow a stock check.

#### What You'll Build

The anthropic_tool_schemas conversion in bridge.py, and in policy.py the tool_choice_for mapping, the build_messages_request assembler, and the ReturnWorkflowGuard that enforces check_stock before process_return.

#### Requirements

- anthropic_tool_schemas returns exactly the four scoped tools as {name, description, input_schema}, with no out-of-scope tool present.
- The agent's tool count stays within the four-to-five-per-agent guideline.
- Each workflow maps to the correct tool_choice payload: forced single tool, any, or auto.
- build_messages_request produces a well-formed request carrying the tools and the workflow's tool_choice.
- ReturnWorkflowGuard blocks process_return until a check_stock has been recorded, and leaves unrelated tools unaffected.

#### What This Proves

Scoping the tool list, selecting the choice mode per workflow, and enforcing a required sequence is exactly the distribution-and-choice skill: turning tools that work into an agent that uses them reliably.

#### Resources

- Starter code: 03-tool-distribution-and-choice/starter/
- Anthropic Messages API: tool_choice (opens in a new tab)
- Anthropic tool use overview (opens in a new tab)

#### Verify

```bash
.venv/bin/pytest tests/test_tool_distribution.py
```

You are done when the tests pass.

#### Troubleshooting

- **RuntimeError: asyncio.run() cannot be called from a running event loop.** The server's list_tools() is async, and anthropic_tool_schemas wraps it with asyncio.run. That is fine from ordinary synchronous code, but it raises if you call it from inside an already-running event loop. Call it from sync code, or await list_tools() directly when you are already in async land.
- **The agent calls the forced tool over and over.** You are forcing tool_choice on every turn. Force the first turn only, then build the next request with auto.
- **An out-of-scope tool shows up in the schema list.** You are adding tools from somewhere other than the server's registered set. Build the list only from server.list_tools().

#### Going further (optional)

- Add a workflow that forces a different tool first and write the guard rule it implies.
- Make MAX_TOOLS_PER_AGENT enforced at request-build time, raising if the list grows too large.

---

### Solution: Distributing Tools and Setting tool_choice

#### Key Takeaways

- **Selection reliability comes from a short, scoped list.** Build the list only from the server's registered tools, and keep it inside the four-to-five-per-agent guideline. Giving the agent everything makes it guess.
- **The right tool_choice mode depends on the workflow.** Force a single tool when sequence matters, use any when a structured call is required, use auto when the model should decide.
- **Forced selection is per-turn.** Steer the first turn, then switch to auto, or the agent loops on the forced tool forever.

#### Step-by-Step Solution

##### Step 1: The scoped schema list (bridge.py)

The list the model sees is built only from the server's registered tools, so nothing out of scope can leak in.

```python
def anthropic_tool_schemas(server: FastMCP) -> list[dict[str, Any]]:
    tools = asyncio.run(server.list_tools())
    return [{"name": t.name, "description": t.description, "input_schema": t.inputSchema}
            for t in tools]
```

This is the distribution lever: four tools in, four tools out, nothing leaked.

##### Step 2: One mode per workflow (policy.py)

Each branch is the choice skill applied to a concrete retail workflow.

```python
def tool_choice_for(workflow: Workflow) -> dict[str, str]:
    if workflow is Workflow.VERIFY_BEFORE_RETURN:
        return {"type": "tool", "name": "check_stock"}   # force the first turn
    if workflow is Workflow.GUARANTEED_TOOL:
        return {"type": "any"}
    return {"type": "auto"}
```

The forced branch steers the first turn only; later turns use auto.

##### Step 3: The sequence guard

ReturnWorkflowGuard records when check_stock runs and refuses process_return until then, backing the forced-first-turn choice with an application-layer rule. In the agent loop, the first turn is forced and later turns use auto, which is what keeps a forced choice from looping.

#### What You Just Proved

You kept the agent's tool list short and scoped, then matched each workflow to the choice mode that fits it, and enforced a required ordering with a guard. That is the difference between an agent that has good tools and one that uses them reliably. At work this is how you make an agent decisive where a wrong answer is costly and flexible where it should explore.

#### Solution Code

Compare your work to the full solution in 03-tool-distribution-and-choice/solution/.

#### Common Mistakes to Avoid (Optional)

- **Over-provisioning tools.** Adding every available tool "just in case" degrades selection. Scope to what this agent actually needs.
- **Forcing a tool every turn.** It feels safe and it deadlocks the loop. Steer once, then let the model decide.
- **Skipping the sequence guard.** Relying on the forced first turn alone is fragile; the application-layer guard makes the ordering rule explicit and testable.

---

### Matching Each Task to the Right Tool

#### Developing Your Intuition About Tool Selection

Let me tell you about a bug that taught me this skill. I was building the inventory agent, and I asked it to find every place a function got called. It reached for Bash and ran a shell grep. It worked. The next day it ran again, the shell quoting tripped on a special character, and the search came back empty. The agent reported "no callers found" and moved on. The tool was not broken. I had simply handed a content search to the wrong kind of tool.

Here is the idea hiding in that story. There is a difference between choosing which tool an agent calls and choosing what type of tool to reach for in the first place. A capable agent has built-in tools for files and code, and it has custom tools for the business domain. Every task has a narrowest correct tool, and picking the wrong type is a quiet reliability failure. Content search is Grep. Finding files by name pattern is Glob. Reading a known file is Read. Reaching for the general tool when a specific one exists works often enough to fool you, then fails in ways that are hard to debug.

The domain line matters even more. Checking stock or changing a price must go through the custom inventory tools, never a built-in. A Grep over the raw data file cannot enforce the typed schema, the approval intercept, or the structured errors those operations require. Use it and you bypass everything the earlier exercises built.

In the demo below, you will watch a task description get routed to the narrowest correct tool, the domain work sent to the custom tools, and one tricky fallback in action. Keep one question in mind as you watch: when the obvious tool cannot do the job cleanly, what is the reliable thing to do instead?

#### Key Steps

1. **Match the task type to the tool.** Content search is Grep, name-pattern search is Glob, reading is Read, full writes are Write, surgical edits are Edit, execution is Bash.
2. **Send domain work to custom tools.** Stock, price, returns, and shrinkage go to the inventory tools, never a built-in.
3. **Use priority order.** The selection rules are checked most-specific first, so the first match is the right one.
4. **Fall back when Edit cannot anchor.** No unique anchor means Read + Write, not a forced Edit.

#### Why It Works

Each tool has a job it does best, and a task has a narrowest correct tool. Matching them avoids the quiet failures that come from using a general tool for a specific job, or a built-in where a domain tool's guarantees are required. The Edit fallback follows the same principle: when the surgical tool cannot work safely, the reliable path is the broader one.

#### Code Reference

The selection rules, checked most-specific first:

```python
_RULES = [
    (CUSTOM_INVENTORY, ("stock", "inventory level", "price", "return", "refund", "shrinkage")),
    ("Read+Write",     ("not unique", "no unique", "ambiguous anchor")),  # Edit-fails fallback
    ("Glob",           ("matching", "by name pattern", "extension", "glob", "*.")),
    ("Grep",           ("search", "callers", "find all", "occurrences", "where is")),
    # ...Bash, Write, Edit, Read
]
```

The first matching rule wins, so the domain boundary and the Edit fallback sit above the general file tools. You will build this table in the exercise.

#### Related Resources

- Claude Code built-in tools (opens in a new tab)
- Anthropic guide: tool use

---

### Exercise: Selecting Built-in vs Custom Tools

Picking up from the last exercise: the agent has a scoped tool set and a tool_choice policy. The last piece is a framework that decides, per task, which tool is the right one to reach for.

#### The Core Idea

You are building a decision framework for choosing the type of tool a task needs. The mental model is simple: every task has a narrowest correct tool. Built-in tools handle files and code. The custom inventory tools handle domain operations, and a built-in must never stand in for them. When a surgical Edit cannot find a unique anchor, the reliable fallback is Read + Write. The rules are checked in priority order, so you order them most-specific first.

#### Now Apply It

Your agent can already select among its domain tools and choose how to call them. Now you give it a framework for the broader question of which kind of tool fits a given task, so it does not reach for Bash when Grep is right, or a built-in when a domain operation is required.

#### What You'll Build

The _RULES priority table and the default return in select_tool (selection.py), mapping a task description to the correct built-in tool, the custom inventory tool, or the Read + Write fallback.

#### Requirements

- Domain operations (stock, price, return, refund, shrinkage) route to the custom inventory tool.
- Content search routes to Grep; name or path-pattern search to Glob; reading to Read; full writes to Write; surgical edits to Edit; execution to Bash.
- A task describing an Edit with no unique anchor routes to the Read + Write fallback.
- Rules are evaluated most-specific first, so the first match is the right tool.
- An unmatched task falls back to a safe, read-only default.

#### What This Proves

Mapping representative tasks to the narrowest correct tool, including the domain boundary and the Edit fallback, is the selection skill itself.

#### Resources

- Starter code: 04-built-in-vs-custom-selection/starter/
- docs/tool_selection_guide.md in the project for the decision table.

#### Verify

```bash
.venv/bin/pytest tests/test_tool_selection.py
# then the whole project:
.venv/bin/pytest
```

#### Troubleshooting

- **A domain task routes to Grep or Read.** Your custom-inventory rule is below the file-tool rules. Put the domain keywords first so they win.
- **An "edit the import line" task returns Read + Write instead of Edit.** Your fallback keywords are too broad and catch normal edits. The fallback should match only the no-unique-anchor case, with phrases like "not unique" or "ambiguous anchor".
- **An unmatched task raises instead of returning.** Give select_tool a safe default return, the most read-only option, for tasks no rule matches.

#### Going further (optional)

- Add a rule for a new task type, for example formatting a file, and place it correctly in the priority order.
- Return a short rationale string alongside the tool so a caller can log why each choice was made.

---

### Solution: Selecting Built-in vs Custom Tools

#### Key Takeaways

- Every task has a narrowest correct tool; selecting it avoids the quiet failures of using a general tool for a specific job.
- Domain operations must use the custom tools, which carry the schemas, approvals, and structured errors a built-in cannot.
- When Edit has no unique anchor, the reliable fallback is Read + Write.

#### Step-by-Step Solution

**1. Priority-ordered rules (selection.py).** The first matching rule wins, so domain operations and the Edit fallback come before the general file tools:

```python
_RULES = [
    (CUSTOM_INVENTORY, ("stock", "inventory level", "price", "return", "refund", "shrinkage")),
    ("Read+Write",     ("not unique", "no unique", "ambiguous anchor")),  # Edit-fails fallback
    ("Glob",           ("matching", "by name pattern", "extension", "glob", "*.")),
    ("Grep",           ("search", "callers", "find all", "occurrences", "where is")),
    # ...Bash, Write, Edit, Read
]
```

Ordering is the skill here: specific cases are checked before general ones.

**2. The safe default.** When nothing matches, select_tool returns Read, the most read-only, least destructive option.

**3. The whole project runs.** With selection in place, the full suite passes, including the end-to-end agent run that recovers from a transient timeout and halts-with-escalation on a permission error.

#### What You Just Proved

You built the framework that matches a task to the narrowest correct tool, kept domain operations on the custom tools, and handled the Edit-fails case with a fallback. That completes the picture this module has been building: well-structured results, differentiated descriptions, a scoped tool set with the right choice mode, and now a principled answer to "which tool for this task." Together they are what make an agent reliable enough to trust with real retail operations.

#### Solution Code

Compare your work to the full solution in 04-built-in-vs-custom-selection/solution/. This is the complete project: the four exercises together are the finished inventory agent.

#### Common Mistakes to Avoid (Optional)

- **Reaching for Bash to grep.** When you need content search, the built-in Grep is the right tool; shelling out is harder to reason about and to debug.
- **Editing raw data for a domain change.** It looks faster and it skips every guarantee the domain tool provides. Route domain operations to the custom tools.
- **Forcing an Edit with no unique anchor.** If the target text is not unique, the Edit is unreliable. Read the file, change it in memory, and Write it back.

---

### Tool Design Review

#### What You Built and Proved

You assembled a working inventory agent one layer at a time, and each layer was a real tool-design skill:

- **Structured tool results.** You returned one envelope from every tool and tagged each failure with a category an agent can act on, while keeping a zero result on the success path. You can now design results that let an agent retry, stop, or escalate on its own.
- **Differentiated descriptions.** You wrote descriptions that route reliably, with boundary clauses that keep two tools sharing an input apart, and you split a monolith into four single-purpose tools. You can now design tool interfaces an agent selects from correctly.
- **Distribution and tool_choice.** You scoped the agent to a small, reliable tool set and matched each workflow to the right choice mode, forced, any, or auto, with a guard for required ordering. You can now control how decisively an agent uses its tools.
- **Built-in vs custom selection.** You built a framework that maps a task to the narrowest correct tool, kept domain work on the custom tools, and handled the Edit-fails fallback. You can now pick the right type of tool for a job.

Put together, these are tool design as a reliability lever: the work that turns an agent demo into an agent a business will trust near its inventory and pricing.

---

## LESSON 9: Introduction to Custom Tools in Claude Agent SDK

### Introduction to Custom Tools in Claude Agent SDK

AI agents can reason and use pre-built tools to solve problems. Now, it is time to give agents superpowers by connecting them to a unique business world.

#### Why build custom tools?

A general-purpose agent is powerful, but it does not know about a company's private databases, internal APIs, or specific business rules. This is where its usefulness can hit a wall. Imagine trying to ask an agent about a customer's recent order when it has no access to an order management system. It simply cannot help.

Custom tools are the bridge between an agent's reasoning capabilities and specific systems. They transform a generalist agent into a specialized expert that can take meaningful action in a particular environment.

Consider what this makes possible:

- An e-commerce agent that can check real-time inventory by calling a warehouse API.
- A customer support agent that can look up a user's order history from a private database.
- An internal productivity agent that can create a Jira ticket or send a Slack message.

#### What you will learn

In this module, you will learn how to design and build these custom tools from the ground up. This involves moving from telling a program what to do to giving the agent a set of tools and letting it decide their usage by itself.

Specifically, you will learn:

- How to design and build custom tools that connect to unique business systems.
- Techniques for writing effective tool descriptions that guide the agent's reasoning.
- How an agent performs the tool selection process to decide which capability to use.
- Common use cases for custom tools in e-commerce, customer support, and internal productivity.

By the end of this module, you will be able to build agents that are no longer just knowledgeable, but are truly helpful and integrated into daily workflows.

#### Key Terms

- Custom tool
- Handler
- Interleaved thinking
- Semantic match

---

### Custom Tools in Claude Agent SDK

To interact with a unique business environment, agents require custom tools. These serve as the essential bridge, connecting an agent's reasoning abilities to private systems, internal APIs, or proprietary databases.

From the agent's perspective, there is no difference between a built-in tool and a custom tool. It views all available functions as a set of capabilities it can choose from to accomplish a task. This marks a shift from traditional programming, where a function call is explicitly determined. With an agent, a set of capabilities is provided, and the agent intelligently decides which one to use based on the user's request.

#### Video Transcript

Built-in tools are powerful. But what happens when your agent needs to call your company's API or query your private database? This is where you'll build custom tools to extend the agent's capabilities into your world.

You see, an agent has vast general knowledge, but it's completely cut off from your specific systems. It doesn't know your product inventory or your user data. There's a real capability gap you need to solve. To do anything useful in your environment, your agent needs a bridge. Custom tools are that bridge. You define a capability, and the agent can use it to take action on your terms, connecting its world to yours.

Before we go further, let's be clear about what's already built in versus what you'll build yourself. The SDK ships with built-in tools like Read, Edit, Bash, Glob, Grep, and WebSearch. Custom tools are the ones you create for your specific domain. Here's the key insight: Claude sees both exactly the same way. A built-in tool and your custom tool are just tools to the agent.

This introduces a big shift in how you think about code. In traditional programming, you decide exactly when to call a function. With agents, you provide capabilities, and the agent intelligently decides which one to use. Here's a helpful way to think about it. Tools are like apps on your phone. The SDK gives you powerful pre-installed apps. Custom tools are the specialized apps you build for your agent's specific needs.

What's inside a custom tool? Every tool you build has four core parts. The agent needs a unique name, the input parameters it requires, a clear description of what it does, and finally, the handler — the function that actually runs when the agent invokes your tool.

First step is the name. This is the unique identifier the agent uses to call your function. You want it to be clear and concise, like calculate_tax or get_weather. A good name is easy to understand.

Next are the parameters, which define the input your tool needs. You'll define a schema that makes sure the agent provides data in the correct format. This helps you prevent errors and guides the agent's inputs.

The name and the parameters are the how, but the description is the why and when. Of all the parts, the description is the most important for your success. It's the instruction manual you write for the agent. The agent reads this description to understand what your tool does. A good description tells the agent exactly what problem your tool solves and when it should be used. You're writing this for the AI to read.

How does this work? When your agent gets a prompt, like "what's the weather in London?", it tries to understand your intent. Then it scans the descriptions of all available tools to find a match. The agent looks for a semantic match between your request and the tool descriptions. This is why a specific, accurate description is key. A vague one gets ignored; a misleading one causes problems. Once a tool is selected, the agent provides the needed parameters. Your handler code runs, and the result is sent back. The agent then uses that info to give you a natural language response. It completes the loop.

When should you build one? Let's look at four concrete scenarios where custom tools shine. Each one represents a real pattern you'll encounter.

First, external API integration. Imagine your agent needs to check product stock. You would build a tool like check_inventory that hits your inventory API, or a submit_order tool that places orders. These connect your agent to the outside world.

Second, domain-specific calculations. Language models are probabilistic, not calculators. For something like calculate_tax, you want deterministic code, not a guess. Your tax rules are exact. Your tools should be too.

Third, database queries. A tool like query_orders lets your agent answer specific questions like "what was this customer's last order?" by going directly to your systems of record — real data, not hallucinated data.

Fourth, system integrations. Tools like send_slack_message or create_jira_ticket let your agent take actions across your organization's tools. This is how an agent goes from answering questions to actually getting things done.

Here's a key design tip. A good tool does one thing well. Avoid creating a single massive tool for many tasks. Break them into smaller, focused tools so the agent can select them correctly.

Here's another tip that's easy to overlook. Make your tool returns informative. A tool that returns just "success" isn't nearly as useful as one that returns the result data Claude needs for the next step. If your submit_order tool returns the order ID, Claude can immediately reference it. If it just says "done," Claude is flying blind.

You're not in the dark about the agent's choices. You can configure it to show its work. This interleaved thinking provides transparency, showing you why the agent chose a tool, which helps you debug its behavior.

Here's a practice that will save you headaches. Separate your tools' business logic from the agent framework. Write unit tests that check your core logic directly. This is faster, cheaper, and makes your tools more robust.

Custom tools transform a conversational AI into a capable agent of action. They are the mechanism that applies the agent's reasoning to your specific real-world problems. This is how you turn potential into practical results.

#### The structure of a custom tool

Every custom tool consists of four core components that the agent uses to understand and execute it.

##### Name

The name is a unique identifier for the tool. It should be clear and descriptive, such as calculate_shipping_cost or get_customer_details. The agent uses this name to invoke the tool.

##### Parameters

The parameters define the inputs the tool requires to function. These are defined using a schema that ensures the agent provides the necessary data in the correct format. This structured approach helps prevent errors and guides the agent.

##### Description

The description is the most critical component for the agent's success. It is a natural language explanation of what the tool does, what problem it solves, and when it should be used. The agent does not execute code; instead, it reads these descriptions to make decisions. A clear, accurate, and specific description is essential for the agent to select the correct tool for a given task.

##### Handler

The handler is the actual function that contains the business logic. When the agent invokes a tool, the code within the handler is executed, and the result is returned to the agent.

#### The tool selection process

When an agent receives a prompt, it follows a logical process to respond.

1. **Intent analysis**: The agent analyzes the user's request to understand the underlying goal.
2. **Tool scanning**: It scans the descriptions of all available tools, both built-in and custom.
3. **Semantic matching**: The agent looks for a semantic match between the user's intent and the tool descriptions. It selects the tool whose description most closely aligns with the task.
4. **Execution**: Once a tool is selected, the agent provides the required parameters, and the tool's handler code is executed.
5. **Response generation**: The result from the tool is sent back to the agent, which then uses that information to formulate a natural language response for the user.

#### Common scenarios for custom tools

Custom tools are versatile and can be applied in numerous situations. Four common patterns include:

- **External API integration**: Create tools to connect the agent to external services. For example, a tool like `check_inventory(product_id)` could call an e-commerce platform's API.
- **Domain-specific calculations**: For tasks requiring precision, such as tax or financial calculations, a custom tool ensures deterministic and accurate results. A language model might approximate, but a tool like `calculate_tax(amount, jurisdiction)` executes exact logic.
- **Database queries**: Allow the agent to retrieve information from private databases. A `query_orders(customer_id)` tool can fetch real data from a system of record, preventing the model from hallucinating information.
- **System integrations**: Enable the agent to take action in other software systems. Tools like `send_slack_message(channel, text)` or `create_jira_ticket(title, description)` turn the agent into an active participant in organizational workflows.

#### Design principles for effective tools

Building robust and reliable custom tools involves following a few key design practices.

- **Do one thing well**: Avoid creating large, complex tools that perform multiple tasks. Smaller, focused tools are easier for the agent to understand and select correctly.
- **Provide informative returns**: A tool's return value should be useful. Instead of returning a simple "success" message, a tool like submit_order should return the new order ID so the agent can reference it in subsequent steps.
- **Separate logic for testing**: Keep the core business logic of a tool separate from the agent framework code. This allows for unit testing the logic directly, which is faster, more reliable, and less expensive than testing through the agent.
- **Sophisticated Reasoning**: The agent can be configured to show its reasoning process. This feature, known as interleaved thinking, enables Claude to think between tool calls and make more sophisticated reasoning after receiving tool results. It also provides visibility on the reasoning process.

#### Key Terms

- **Custom tool**: A function created to give an agent a specific capability, such as querying a private database or calling a company's API.
- **Handler**: The function within a custom tool that contains the executable code. It runs when the agent invokes the tool.
- **Interleaved thinking**: A feature that provides a transparent view of an agent's reasoning process, showing which tools were considered and selected.
- **Semantic match**: The process an agent uses to compare the meaning of a user's request with the descriptions of available tools to find the best fit.

---

### Module Summary

Congratulations on completing this module. We have learned how to create custom tools, transforming a general agent into a powerful assistant tailored to specific needs. This is a significant step in building sophisticated and genuinely useful agents that can interact with private systems, internal APIs, and proprietary databases.

#### Recap of Custom Tools

We are now equipped to design and implement our own functions, bridging the gap between a model's general reasoning and the specific actions required in an environment.

##### The structure of a custom tool

A custom tool is a function created to give an agent a new capability. Every custom tool consists of four core components that the agent uses to understand and execute it.

- **Name**: A unique, descriptive identifier that the agent uses to call the tool.
- **Parameters**: The inputs the tool requires, defined in a schema to ensure the agent provides the correct data.
- **Description**: A clear, natural language explanation of what the tool does and when to use it. This is the most critical component for successful tool selection.
- **Handler**: The function containing the business logic that executes when the tool is called.

##### Best practices for tool design

To build reliable and effective tools, remember these design principles:

- **Do one thing well**: Create focused tools that perform a single task. This makes them easier for the agent to understand and use correctly.
- **Provide informative returns**: A tool's return value should be useful. For example, instead of returning "Success," a tool that creates an order should return the new order ID.
- **Separate logic for testing**: Keep the core logic separate from the agent framework. This allows for direct testing of the function's logic.
- **Enable transparency**: Use features like interleaved thinking to see the agent's reasoning process, which is valuable for debugging and refinement.

We now have the fundamental building blocks to create agents that solve real-world problems. Keep experimenting with different tool designs and integrations to expand an agent's capabilities.

---

## LESSON 10: Implementing Custom Tools in Claude Agent SDK

### Introduction to Implementing Custom Tools in Claude Agent SDK

You are now ready to move beyond using pre-built tools and start teaching your agent brand-new skills. While standard tools are useful, the true power of an agent is unlocked when it is customized to solve specific, real-world problems. This is where custom tools come in.

#### Why this matters

Imagine an agent that can do more than just general tasks. What if it could perform actions unique to your business?

- Query your company's internal inventory database to check stock levels.
- Connect to a live weather service to give real-time forecasts.
- Automatically check if a critical company API is running correctly and meeting performance goals.

These are not just ideas; they are practical applications that can be built. By creating custom tools, an agent gains the ability to interact with any system, API, or data source. This transforms it from a general assistant into a specialized, powerful collaborator.

#### What you will learn

In this module, learn how to design and build your own tools from the ground up using the Claude Agent SDK. Learn how to bundle multiple tools together and connect them to external APIs to fetch live information. Best practices for structuring code to make tools reliable and easy to test will also be covered.

By the end of this module, it will be possible to extend an agent's capabilities to perform nearly any task imaginable, tailored perfectly to unique needs.

#### Key Terms

- Agent
- Claude Agent SDK
- Custom Tool
- createSdkMcpServer
- tool() helper
- Zod schema

---

### Demo: Custom Tools - Multiple Tools with External API Integration

Build powerful, custom tools for your agents using the Claude Agent SDK. A single tool server can house multiple tools, such as some for local calculations and another that integrates with an external API to fetch real-time data. This approach allows for a significant extension of an agent's capabilities.

#### Scenario

An application will be built where an agent needs to perform two distinct tasks:

1. Calculate tax amounts and tips with accurate decimal precision.
2. Fetch real-time weather data from an external API.

To achieve this, three custom tools (calculate_tax, calculate_tip, and get_weather) will be implemented within a single server.

#### Video Transcript

Welcome back. In previous lessons, we saw how you can give your agent tools. We saw the tool Read and the tool Write. Now, these are built-in tools, which means they come with the SDK. You don't have to do any extra logic or write any custom code for these to work. They just come bundled with the SDK when you npm install it. Now, there is Read, Write, Bash, and a couple of others that are already included in the SDK that you can read about.

Now, what if you want to define your own custom tools? What if you have your own proprietary server that you want to connect to, or what if you just want to write some custom logic or some custom code that runs when your agent calls a custom tool? This is what we will explore in this demo.

First, I want to introduce you to two helpers that come from the claude-agent-sdk: createSdkMcpServer and tool. Let's see how these work in action. Let's scroll all the way down to where I have my custom tool server.

The first thing you need to understand is a tool server. A tool server is a container that has a name, a version, and an array of tools. This is a container for your tools, if you will. You cannot, in the SDK, use tool in isolation. It has to be wrapped inside a createSdkMcpServer. That is what you provide to the agent, and not individual tool definitions.

First, in line 197, we will create a taxToolServer, which has two tools that we will explore in a bit. The first thing you need to do is createSdkMcpServer, call that helper function. It takes an object with a name, a version, and an array of tools.

The first tool I want to talk about, which we can define like so. You have a tool helper — that's just a function that takes four arguments. calculate_tax, that is the name. This is the name of the tool. Then we have a description of what the tool does. Then we have a schema of what input the tool expects. Then we have a handler, which is the actual code that runs when your agent calls this tool.

For this tool here, the name is calculate_tax. It calculates the tax amount and total, including tax. The description needs to be as comprehensive as you can make it. Then calculateTaxSchema is just a Zod schema. The SDK supports Zod v3 and v4. Here, we're using v4 in this project. It takes the amount, the taxRate, and a "round to the nearest cent," whether or not that's optional, but that is the Zod schema for the input for the calculate_tax tool.

If you scroll back down — now, the fourth one and most important is your actual handler. That's the actual code you want to run when the agent invokes this task. Now the agent runs and reads the description. The description is in the context window of the agent. Now, whenever the agent sees a task, it thinks, "do I need to perform any operation in this vein?" If the answer is yes, it looks at the list of tools that it has and sees if it has a tool that can perform that operation. It has one in this case, that's calculate_tax, and then once that decision is made, it returns some JSON that tells your runtime, or the SDK runtime, that "I need to run this code."

Now, what this code is, is simply a calculateTax function that I can go into. Here, it takes the amount, the taxRate, and whether or not we want to round to the nearest cent. There's some validation, some more validation, and then we calculate the tax amount and the total including the tax. Then we return the subtotal, the tax, the total, effectiveRate, and the currency is hard-coded to USD here.

Now, the question you're probably asking is, where does the amount, taxRate, and "round to the nearest cent" come from? This is where Claude shows its magic. When you ask it a question, like "calculate the tax for this amount," it will internally reason and think, "this is the amount that the user gave me, this is the taxRate, and whether or not the user wants to round to the nearest cent." It parses all of that from natural language and puts these as arguments to your calculateTax function. Runs that function and returns a content. This is a known ToolResult type. It must return a ToolResult type. Now, there is a ToolResult in the SDK, but I'm overriding it here, because all we deal with is text. There is one for videos, there's one for images, and things like that. For text, it only returns content that is an array of type text, and then the text is whatever the JSON that is returned from calculateTax is, stringified. I hope that makes sense. That is the calculate_tax tool.

Now we have another tool here that calculates the tip, that does exactly the same thing. We have the name, we have the description, and we have the schema — that is just the amount, the tipPercentage, and whether or not we want to round as well. Then we have our handler for calculate_tip. Now the handler calls the calculateTip function. calculateTip is, again, defined in isolation. The reason why these tools are defined as functions in isolation is because they can be unit-tested independently. Do not just bundle your tools inside the tool definition in handlers, because that makes it harder to test them or unit-test them independently, in isolation. For our calculateTip, it returns the subtotal, the tip amount, the total, and the tipPercentage, and the currency is hard-coded, again, to USD.

Now this is our tool server created with two tools. How do we call this? How do we add this to our agent? If I navigate to my index file, we can see that I have a bunch of testers here. The first one I want to focus on is testing a single tool.

Here, I have my agent definition. `for await`, because it's an async generator, `const message of query`. Then the query is the function that we saw earlier. It takes an object with two parameters, the first one being a prompt and the second one being options. The prompt is just "calculate the tax on a $150 purchase with 8.5% sales tax." Now, these are the inputs that Claude should deduce from the sentence.

Then in options, if you remember, we had allowedTools earlier that had Read and Write. In custom tools, we must do two things. The first one is include mcpServers as part of options, and that's just a record of a name of your MCP server and what the actual code definition of the server is. That's created with createSdkMcpServer. If we click on this one, you'll see that it takes us to createSdkMcpServer here that we defined in taxCalculator.ts in line 197.

If we navigate back, you can see that we chose the model, and we allow tools. The second thing that needs to happen is the tools that are in the allow list, in the allowedTools array, must be prefixed with `mcp__`, and then the name of the server, and then `__`, and then the name of the function. That is how Claude calls MCP tools. That's how Claude calls custom tools in your code. Even though the name of the tool is just calculate_tax, in order for Claude, the agent here, to understand it correctly, it must begin with `mcp__`, and then the name of the server that is created with createSdkMcpServer, and then two underscores again, and then the name of the tool.

Now, here, I want to introduce you to different types of messages. Earlier, we just saw a result. Now we have assistant. Now, Claude will decide whether it wants to call a tool. If the content is an array, and it includes a block of type tool_use, then we just console.log that it wants to call a tool, just to show you how these things actually happen under the hood. Then we check for a successful response, like we did earlier, and then we just show the result to the user in the end.

Let's run this and see how it works. I am in Lesson 6 demo. I'll do npm run start. Now here we're testing the tax calculator. This is the tool_use block. The type of the block is tool_use. It has the name of the tool that it wants to call. This is the convention that I spoke about: `mcp__`, and then financial-tools, the name of the server, and then `__`, and then the name of the tool. This is the input. Now, Claude intelligently deduced from just my natural language prompt — from just "calculate the tax on this" — that the amount is 150 and the tax rate is 8.5. Then we have caller type of direct, which isn't important here.

Now, the agent result is basically this. It's a subtotal, a tax amount, a total, and an effective tax rate. If you remember correctly, this is exactly what is returned from our tool. Now, it took the JSON that is returned from our tool, massaged it a little bit to make it natural-language understandable, and then it returns "the sales tax on your $150 is $12.75, making your total including the tax $162.75."

Now I hope that makes sense. Now, to recap: we define our tool server, which is a container for our tools, using the createSdkMcpServer helper. It takes an object, has a name, a version, and an array of tools. Then a tool helper that has four things: the name, the description, the schema — the schema of the input, that is the input schema — then the actual handler. The handler needs to be in a separate function as a best practice, for it to be unit-tested independently. Then in order to call that tool server, we add mcpServers in the options of our query function, we provide the name of our tool server and the code to it, and then allowedTools must follow the convention of `mcp__` the name of the server `__` the name of the tool. In order to check for the actual tool_use block, we follow this logic here.

Now, that is tool use for custom tools in the Claude Agent SDK.

#### Access the workspace

Access the workspace from the Cloud Resources tab and navigate to the lesson-06-custom-tools/demo folder to find the demo code. If you want to run the code locally, you can also find it on GitHub here (opens in a new tab).

#### Getting Started

Follow these steps to set up the project environment.

##### Step 1: install dependencies

From the root directory of the repository, run the following command to install the necessary packages from node_modules.

```bash
npm install
```

##### Step 2: configure authentication

An .env file must be set up for environment variables.

Copy the example file to create a personal configuration.

```bash
cp .env.example .env
```

- In the Vocareum workspace, ANTHROPIC_API_KEY and ANTHROPIC_BASE_URL are already configured. Only the ANTHROPIC_MODEL needs to be provided in the .env file.
- For local development, credentials for ANTHROPIC_API_KEY and ANTHROPIC_BASE_URL must also be provided in the .env file.

If an `Error: ANTHROPIC_MODEL is not set` is encountered, ensure the .env file has been created correctly.

##### Step 3: run the demo

Once the setup is complete, the integration tests can be run from the demo directory.

```bash
npm start
```

#### Building Custom Tool Servers

The Claude Agent SDK provides helpers like createSdkMcpServer and tool to streamline the creation of custom tools.

##### A server with multiple tools

Multiple related tools can be grouped into a single server by passing an array of tool definitions to the tools property. This is efficient for managing related functionalities. The following example shows a server with calculate and translate tools:

```typescript
const multiToolServer = createSdkMcpServer({
  name: "utilities",
  version: "1.0.0",
  tools: [
    tool(
      "calculate",
      "Perform calculations",
      { expression: z.string() },
      async (args) => { /* ... */ }
    ),
    tool(
      "translate",
      "Translate text",
      { text: z.string(), target_lang: z.string() },
      async (args) => { /* ... */ }
    ),
  ],
});
```

##### Integrating with external APIs

Tools can interact with external services to bring real-time data into an agent. The get_weather tool demonstrates this by calling the Open-Meteo weather API.

When integrating APIs, it is important to implement robust error handling.

- Use `fetch()` for making HTTP requests.
- Check `response.ok` to handle non-successful HTTP status codes.
- Validate the API response structure to ensure the data is in the expected format before use.
- Use a try-catch block to handle network failures, JSON parsing errors, and other exceptions gracefully.
- Return structured error messages to help with debugging.

The following code shows an example of a tool that calls an external API with error handling:

```typescript
tool(
  "get_weather",
  "Get current temperature for a location",
  { /* ...Zod schema... */ },
  async (args) => {
    try {
      const apiUrl = `https://api.open-meteo.com/v1/forecast?latitude=${args.latitude}&longitude=${args.longitude}&current=temperature_2m`;
      const response = await fetch(apiUrl);

      if (!response.ok) {
        // Handle HTTP errors
      }
      const data = await response.json();
      // ... process data
    } catch (error) {
      // Handle network errors or other exceptions
    }
  }
)
```

#### Using Your Custom Tools

To use the tools, the query function needs to be configured correctly.

##### Providing streaming input

Custom MCP tools require a streaming input mode. An async generator must be used for the prompt parameter. A simple string will not work.

For example, the prompt generator and query would be structured like this:

```typescript
// Create an async generator for the prompt
async function* generateMessages() {
  yield {
    type: "user" as const,
    message: { role: "user", content: "Your prompt here" },
    parent_tool_use_id: null,
    session_id: "demo-session"
  };
}

// Pass the generator to the query function
for await (const message of query({
  prompt: generateMessages(),
  options: { /* ... */ },
})) {
  // Handle response
}
```

##### Selectively allowing tools

When a server contains multiple tools, which ones the agent is permitted to use for a given task can be controlled with the allowedTools option. Tool names follow the format `mcp__<server_name>__<tool_name>`.

The agent will automatically choose the most appropriate tool from the allowed list based on the user's prompt. This is useful for security, cost management, and ensuring the agent's behavior is contextually appropriate.

Here is how to allow only the calculate and translate tools from a server named utilities:

```typescript
for await (const message of query({
  prompt: generateMessages(),
  options: {
    mcpServers: { "utilities": multiToolServer },
    // Only allow the calculate and translate tools
    allowedTools: [
      "mcp__utilities__calculate",
      "mcp__utilities__translate",
    ]
  },
})) { /* ... */ }
```

#### Testing Your Tools

A robust testing strategy is essential for building reliable tools.

##### Unit testing business logic

It is a best practice to unit test a tool's core logic separately from the agent integration. This allows for faster development cycles, costs nothing in API calls, and makes it easier to debug specific functions.

To make tools testable, extract the main business logic into separate, exported functions. The tool handler then becomes a thin wrapper that calls this logic.

**Hard-to-test approach:** Logic is embedded directly inside the tool handler.

```typescript
tool("calculate_tax", "...", schema, async (args) => {
  // All logic is here, making it difficult to test in isolation.
});
```

**Easy-to-test approach:** Logic is in a separate function.

```typescript
export function calculateTax(amount: number, rate: number): TaxResult {
  // Business logic is here and can be unit tested directly.
}

tool("calculate_tax", "...", schema, async (args) => {
  const result = calculateTax(args.amount, args.rate);
  // Return the result
});
```

Unit tests, which make no API calls, can be run with the following command:

```bash
npm run test:unit
```

##### Agent integration tests

After unit testing, integration tests can be run to verify that the tool works correctly within the agent environment.

```bash
npm run test
```

#### Combining Extended Thinking with Tools

Extended thinking can be enabled alongside tool use to gain insight into the model's reasoning process. When enabled, Claude provides its thought process before selecting a tool and after receiving the tool's result.

This creates an interleaved pattern in the response: thinking → tool_use → thinking → text.

##### Implementation

To enable this feature, set the thinking property in the API request. Here is how to set the thinking property in a messages.create call:

```typescript
const response = await client.messages.create({
  model: "claude-sonnet-4-5-20250929",
  thinking: {
    type: "enabled",
    budget_tokens: 10000,
  },
  tools: [/* ... */],
  messages: [/* ... */],
});
```

When a conversation is continued after a tool has been used, the thinking block from the previous turn must be included in the assistant's message history. This preserves the context of the model's reasoning.

This combination is useful for creating audit trails, debugging complex workflows, and ensuring compliance by documenting the AI's decision-making process.

#### Summary

This content showed how to build and use custom tools effectively.

- A server with multiple related tools can be created using the tools array in createSdkMcpServer.
- Tools are identified using the naming convention `mcp__<server_name>__<tool_name>`.
- Agent access to tools can be controlled with the allowedTools option.
- Agents automatically select the best tool from the ones allowed.
- Tools can call external APIs using fetch, but require careful error handling.
- Using custom MCP tools requires providing the prompt as an async generator.
- Extracting business logic into separate functions is a best practice for enabling fast and cost-effective unit testing.
- Combining extended thinking with tools provides transparency into the agent's reasoning before and after tool execution.

---

### Exercise: Custom Tools - API Validator

In this exercise, you will build a custom tool from scratch. This tool will act as an API validator, capable of checking an API endpoint for correctness, performance, and adherence to a defined schema. This is a common requirement for engineering teams that need to monitor services, detect breaking changes, and ensure service level agreements (SLAs) are met.

You will implement the core logic for making HTTP requests, parsing responses, and performing various checks. You will then wrap this logic in a custom tool server using the Claude Agent SDK, making it available for an agent to use.

Access the workspace from the Cloud Resources tab and navigate to the lesson-06-custom-tools/exercise/starter folder to find your starter code. If you want to run the code locally, you can also find it on GitHub here (opens in a new tab).

#### Exercise Goal

Your goal is to complete the api-validator.ts file to create a fully functional API validation tool. When finished, an agent will be able to use your tool to measure an API's latency, validate its response structure, and check for performance issues against a specified SLA.

#### Setup and Requirements

To complete this exercise, you will need the following:

- The starter files located in the `M12_Implement_Custom_Tools_in_Claude_Agent_SDK/exercise/starter/` directory.
- All necessary dependencies installed. From the repository root, run the command `npm install`.
- A properly configured .env file. Copy the example file by running `cp .env.example .env` in the starter directory.
- You must set the ANTHROPIC_MODEL in the .env file. Your API key and base URL are pre-configured in the workspace environment.

#### Your Task

Your primary task is to implement the logic and server definition in the src/api-validator.ts file. The file contains TODO comments to guide you through the process. The provided index.ts file contains a set of tests that will use your tool to validate your implementation. You should not modify index.ts.

##### Implement the validation logic

The core of the tool is the validateApiResponse async function. This function takes arguments like the API URL, expected fields, and a latency threshold, and it performs the validation. Your implementation should handle the following:

- **HTTP request creation**: Construct the necessary options for the fetch call, including the method, headers, and request body (if applicable).
- **Request execution and timing**: Send the request to the specified API endpoint. You must measure the time it takes to receive a response to calculate the request latency.
- **Response parsing and validation**:
  - Safely parse the JSON response body, handling any potential parsing errors.
  - Compare the fields in the response against the expectedFields. Identify and report any missing fields as breaking changes.
  - Identify any extra fields in the response that were not expected and report them as warnings.
- **Status and performance checks**:
  - Validate the HTTP status code to ensure it indicates success (2xx).
  - Compare the measured latency against the maxLatencyMs threshold to check for SLA violations.
- **Error handling**: Implement try/catch blocks to gracefully handle network errors that may occur if the fetch call fails.
- **Structured result**: Assemble and return a ValidationResult object containing all the findings from your checks.

##### Create the tool server

Once your validation logic is complete, you must expose it as a custom tool.

- Use the createSdkMcpServer function to initialize a new tool server named api-validator.
- Inside the server definition, use the tool() helper to define a tool named validate_api_response.
- Provide a clear description for the tool.
- Assign the provided validateApiSchema to define the tool's input parameters.
- The tool's handler should call your validateApiResponse function with the arguments provided by the agent. It must format the result as a JSON string and return it in the expected content block structure.

#### Running the Exercise

To test your implementation, run the pre-built tests from the exercise directory:

```bash
npm start
```

This command executes index.ts, which runs three tests against your tool:

1. A basic validation of a public API.
2. A test to detect an SLA violation using a very low latency threshold.
3. A test to detect breaking changes by checking for non-existent fields.

#### Success Criteria

You have successfully completed the exercise when your implementation meets these conditions:

- The apiValidatorServer is correctly exported from api-validator.ts.
- The tool successfully validates API responses, identifying both missing and extra fields.
- HTTP errors and network failures are handled correctly.
- SLA violations are detected when API latency exceeds the given threshold.
- All three automated tests pass without errors.

#### Exercise Summary

In this exercise, you built a practical, custom API validation tool using the Claude Agent SDK. You implemented the complete lifecycle of a tool's operation, from handling input and making external network requests to performing logic and returning a structured result.

##### Takeaways

- You can create custom tool servers using createSdkMcpServer to host one or more related tools.
- The tool() helper is used to define a tool's name, description, input schema, and handler function.
- Zod schemas are used to declare the expected inputs for a tool, providing robust type-checking and validation.
- Custom tools can perform complex tasks like making HTTP requests, processing data, and enforcing business logic.
- A tool's handler function must process the input arguments and return its results in a specific format that the agent can understand.
- The standard naming convention for custom tools is `mcp__<server_name>__<tool_name>`, which you use when specifying allowedTools.

---

### Exercise Solution: Custom Tools - API Validator

This exercise solution details a custom tool that validates API responses for schema compliance, performance, and Service Level Agreement (SLA) adherence. This walkthrough explains how the solution is structured and highlights best practices for creating robust, testable custom tools.

#### Video Transcript

In the exercise, you're tasked with creating a custom tool that validates an API response, measures the latency, checks for SLA compliance, and things like that. How would you implement this using createSdkMcpServer and the tool helpers from the Claude Agent SDK? Let's walk through the solution together.

Let me scroll all the way to the bottom, where I have my API validator server. That uses createSdkMcpServer, as we saw, takes an object of a name, a version, and an array of tools. Now, an array of tools is created using the tool helpers. In this case, we have a single tool helper here that takes a name — this is the name of the tool — a description of what the tool does. This helps Claude decide when to call it. And then the API schema; this is the input schema. The input to that tool handler would be following this schema here. Then, finally, we have our handler. The handler simply calls a validateApiResponse function that I have defined independently for ease of unit testing.

Let's inspect that. If I navigate to validateApiResponse, I can see that it takes an apiUrl, a method, an expectedFields array, maxLatency — that's an SLA threshold, if you will — headers, and a body. What it does is it makes a fetch request, or it makes a method request to the apiUrl, and then measures a few things. Here, we have some validations, and then the actual response is here. It makes a fetch request to that apiUrl using the fetch options above, and then checks the status code and measures the latency using Date.now minus when this whole thing started here in line 67. Then takes the responseData. If there are any errors, we return those as well. Checks for expected fields, checks for extra fields if any, checks the status code, and checks the performance, and then returns all of this in a big object: success, the statusCode, the latency, is the schema valid, any errors in the schema, performance issues, breaking changes, or warnings. That is what the function does.

Now, let's go and add it to our agent in index.ts. In index.ts, I have already opened it here. Now, all this does is it defines three tests. The first one is a basic validation test. The prompt for this is very straightforward: "Validate the JSONPlaceholder users API" — so https://jsonplaceholder.typicode.com/users/1, you're probably familiar with this API. "Check for fields: ID, name, email, and phone; the SLA threshold is 500 milliseconds."

Now in options, we provide the mcpServers: the name of our server, api-validator, and then the actual code to it here that we defined using createSdkMcpServer. Then we add the model, and we add the allowedTools following the convention: mcp, double underscore, the name of the MCP server, double underscore, and then the name of the actual tool. Then here, we check if there is an assistant message that has any blocks of type tool_use, and then we console.log the tool-used blocks just to show you how these things work under the hood. And then otherwise, we check for the result, and if there's subtype success, then we console.log the result to the console.

Now that's test number 1. Let's run this and then run some more basic tests. To run this, it's npm run start again.

Now, as you can see, a few things happened. First, Claude took our natural language prompt here, "Validate the JSONPlaceholder users API." It decided that it needs to call a tool in order to validate that API, because internally, or as a built-in capability, it doesn't have a feature that checks API validation. It could try that with natural language, but that is prone to error. We need a custom tool for that. It decided to use a tool called `mcp__api-validator__validate_api_response`. This is the tool we provided to it. Then, for the input, it intelligently parsed the API, jsonplaceholder.typicode.com/users/1. The method is GET, and then these are the expected fields, and the maxLatency as specified in the prompt.

Now, here, it called our tool, and this is the result. I'm just stringifying the JSON that is returned. In particular, pay attention to the latency and any missing fields. There are no missing fields in this case. But there are extra fields in the response. Let's see how that helps.

Now, the agent result: "The API validation is complete. Here's the summary." Great. We took our tool result JSON and converted it to natural language. Now we can see the API endpoint, the performance, the status passed, because the latency is 79, well within the 500 milliseconds, the threshold that we specified. Everything else passed, and it correctly identified that there are some extra fields, but these don't constitute errors for us.

Now, let's run it with an actual problematic call. Let me collapse this again and then scroll down to the SLA violation that I have here. In this test, the fetch request would exceed the SLA. If we look at this one, the SLA is 10 milliseconds. Then it should validate the jsonplaceholder.typicode.com/posts, which I expect to take longer than 10 milliseconds to complete. But the configuration is exactly the same. We have a tool_use block, we have a result block. Everything is exactly the same, but we expect a different response from the agent this time.

Let's run it again: npm run start. That is completed. Let's see what happens. Now, it correctly identified again that it needs an API validator tool to be used, then correctly identified the input as well. In particular, pay attention to this maxLatency that is passed as 10 milliseconds. Now this is the result from the tool. The latency is 78, again similar to the previous test, but this time it exceeds the SLA.

Let's see what happens with the result here. That's the endpoint. Validation failed because of SLA violation detected. The expected is under 10 milliseconds, the actual is 78 milliseconds. Claude identified that it exceeds by 68 milliseconds. Then returned a bunch more text and some recommendations and analysis. As you can see, Claude can be very helpful in navigating these sorts of issues and these sorts of problems, and custom tools are the way to write custom logic, to write custom code, to check these types of issues.

#### Access the workspace

Access the workspace from the Cloud Resources tab and navigate to the lesson-06-custom-tools/exercise/solution folder to find the solution code. If you want to run the code locally, you can also find it on GitHub here (opens in a new tab).

#### Solution walkthrough

The solution is broken into three main files: api-validator.ts for the tool itself, api-validator.test.ts for unit tests, and index.ts for agent integration tests. This separation is a key practice for tool development.

##### Defining the tool's schema and output

In api-validator.ts, the first step is to define the shape of the data your tool will work with.

**Output Interface:** The ValidationResult interface specifies the structure of the JSON object that the tool's logic will return. This ensures a consistent and predictable output.

```typescript
export interface ValidationResult {
  success: boolean;
  statusCode: number;
  latencyMs: number;
  schemaValid: boolean;
  // ... and other fields
}
```

**Input Schema:** The validateApiSchema object is a Zod schema that defines the inputs the tool expects from the agent. This includes the API URL, HTTP method, expected fields, and the maximum latency, along with optional fields like headers and body. Using a schema ensures that the agent provides valid and correctly typed arguments.

```typescript
const validateApiSchema = {
  apiUrl: z.url().describe("The API endpoint URL to validate"),
  method: z.enum(["GET", "POST", "PUT", "DELETE"]),
  expectedFields: z.array(z.string()),
  maxLatencyMs: z.number().positive(),
  // ... optional fields
};
```

##### Implementing the core validation logic

The core functionality of the tool is contained within the validateApiResponse function. This function is intentionally kept separate from the tool server definition. This separation makes the logic easy to test independently without needing to run a full agent.

The function performs several checks:

- It makes an HTTP request to the specified apiUrl.
- It measures the response time (latencyMs) and compares it against the maxLatencyMs to check for SLA violations.
- It verifies that all expectedFields are present in the response, flagging any missing fields as breaking changes.
- It warns about any extra, unexpected fields, which could indicate potential data leaks.
- It checks for non-2xx HTTP status codes.

##### Creating the custom tool server

Finally, the createSdkMcpServer and tool() helpers are used to wrap the core logic into an MCP-compatible tool that Claude can use.

- createSdkMcpServer initializes a server for your tool.
- The tool() function defines the validate_api_response tool, passing its name, description, and the Zod schema.
- The last argument to tool() is a handler function that receives the arguments from the agent, calls your validateApiResponse function, and formats the result into the structure the agent expects.

```typescript
export const apiValidatorServer = createSdkMcpServer({
    name: "api-validator",
    tools: [
    tool(
      "validate_api_response",
      "Validates API responses...",
      validateApiSchema,
      async (args) => {
        const result = await validateApiResponse(/*...args*/);
        return {
          content: [
            {
              type: "text",
              text: JSON.stringify(result, null, 2),
            },
          ],
        };
      }
    ),
    ],
});
```

#### Testing your custom tool

The solution includes two types of tests, demonstrating a comprehensive testing strategy.

##### Unit testing the business logic

The file api-validator.test.ts contains unit tests for the validateApiResponse function. These tests use a mock fetch to simulate various API responses (success, errors, slow responses) without making actual network calls. This allows for quick and reliable verification that the tool's logic works correctly in all scenarios.

##### Integrating the tool with an agent

The index.ts file shows how to use the apiValidatorServer with an agent. It registers the tool server in the mcpServers option of the query function. The prompts are designed to trigger the agent to use the validate_api_response tool to check different API endpoints and conditions.

```typescript
for await (const message of query({
    prompt: "Validate the API at ...",
    options: {
    mcpServers: {
      "api-validator": apiValidatorServer,
    },
    // ... other options
    },
})) { /* ... */ }
```

#### Common mistakes to avoid

- **Mixing business logic with the tool definition**: Avoid writing complex logic directly inside the tool() handler. Extract it into a separate, testable function as shown in the solution.
- **Neglecting unit tests**: Without unit tests, a full agent interaction is needed to test any change, which is slow and inefficient. Unit tests for the core logic provide fast feedback.
- **Forgetting to register the MCP server**: If a custom tool is created but not added to the mcpServers object in the query options, the agent will not be able to find or use it.

---

### Module Summary

You have successfully built and tested a custom tool from scratch. This involved using the Claude Agent SDK to connect an agent to an external API, enabling it to perform a complex, multi-step validation task.

#### Future applications

With this skill, your agents are no longer limited to their training data. You can now build tools that allow them to interact with live services and data sources, such as checking flight prices or monitoring server health. Consider automating a repetitive task to apply what you have learned and solve a tangible problem.

#### Key Terms

- **Agent**: An intelligent program capable of understanding and executing tasks, often by using tools.
- **Claude Agent SDK**: A toolkit for building intelligent agents, providing utilities for tool creation and agent interaction.
- **Custom Tool**: A user-defined function or service that extends an agent's capabilities, allowing it to interact with external systems or perform specialized tasks.
- **createSdkMcpServer**: A function from the Claude Agent SDK used to create a server that hosts one or more custom tools.
- **tool() helper**: A function that helps define the name, description, schema, and handler for a custom tool within the server.
- **Zod schema**: A schema used for defining the expected structure and types of a tool's input arguments, enabling automatic validation.

---

## LESSON 11: Implementing MCP Governance with Scoped Config and an Audited Agent Loop

### Introduction to MCP Governance and CI Integration

#### Your Job

A fleet of agents is only as safe as the servers you let them call. On a platform team at a regulated insurance carrier, that safety is your job. Today every engineer wires up MCP servers by hand. Someone pastes an API key straight into a config file. Someone runs a community server at the wrong scope. And when compliance asks "which tool calls touched a claim, and who made them?", nobody can answer.

You are going to fix that by building the governance layer the whole team runs on. The artifact you walk away with is a version-controlled MCP registry that cannot merge a secret, two custom servers that act as the system of record, and an audit trail a compliance reviewer can actually read.

#### What You'll Build

You will build mcp_governance, a Python package that turns the four enterprise MCP decisions into working code. It carries a scoped config registry with credential expansion and a CI gate, two custom MCP servers over the carrier's claims and policy records, a schema catalog the servers publish as a resource, a build-vs-reuse decision engine, and an audited agent loop whose append-only trail records every governed tool call.

#### What You'll Learn

By the end of this project module, you'll be able to:

- Configure project-scoped and personal-scoped MCP servers with `${VAR}` credential expansion, and gate a config in CI so a committed secret fails the build.
- Apply a build-vs-reuse framework to decide between community and custom MCP servers, and write tool descriptions that keep an agent from falling back to a generic built-in.
- Publish a content catalog as an MCP resource so agents discover fields without exploratory tool calls.
- Implement the four enterprise MCP decisions — registry, identity, gateway, and audit trail — as named components driven by a real agent loop.

#### How the Project Unfolds

Each exercise picks up where the previous one left off. By the end of Exercise 3 you have the full project.

| Exercise | You add | The decision it lands |
|----------|---------|----------------------|
| 1 | A scoped config loader, credential expansion, and a secret-leak CI gate | Registry and identity |
| 2 | Two custom servers, built-in-resistant tool descriptions, a schema resource, and a build-vs-reuse engine | The governed tool surface |
| 3 | An audited agent loop and an append-only audit trail | Gateway and audit trail |

#### What You'll Have at the End

- A version-controlled MCP registry that fails CI on a committed secret or a missing referenced variable.
- Two custom FastMCP servers (claims database and policy lookup) with descriptions that steer an agent to them instead of a generic built-in, plus a schema resource.
- An append-only audit trail that records every governed tool call as a digest, ready for compliance review, with proof that a real model selects the governed tool.

#### Resources

- Exercise 1 starter code: 01-scoped-config-ci-gate/starter/
- The Model Context Protocol Python SDK (mcp) docs for FastMCP servers and resources.
- The Claude Code MCP configuration docs (.mcp.json and ~/.claude.json scoping).

---

### Scoping MCP Config and Externalizing Credentials

This demo teaches the skill Exercise 1 applies: how Claude Code config scoping works, and how to keep credentials out of version control by externalizing them.

#### The Mental Model

Claude Code reads MCP servers from two places, and the place decides the scope. A project .mcp.json lives in the repo and is shared with the whole team, so everything in it is project scope. A personal ~/.claude.json lives in your home directory and is yours alone, so everything in it is personal scope. Scope is a property of the file, not of an individual server. You do not tag one server "personal" inside a shared .mcp.json.

Credentials follow one rule: externalize them. A config value is either a `${VAR}` reference that gets resolved from the environment, or it is a literal. A literal that looks like a credential is a leak, because it ships in version control for anyone with repo access to read. So the config declares `"${POLICY_API_KEY}"`, and the real value lives in the environment, resolved once at load time.

#### Key Steps

1. Parse the config file into typed models so a malformed file fails loudly, not silently.
2. Tag the loaded config with the scope of the file it came from.
3. Expand every `${VAR}` token from a passed-in environment mapping, in one place.
4. Scan the raw config for literal credentials, treating any `${VAR}` reference as safe.
5. Compose those checks into a single pass-or-fail gate that returns an exit code for CI.

#### A small worked example

```json
{
  "mcpServers": {
    "policy-lookup": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_governance.servers", "policy"],
      "env": { "POLICY_API_KEY": "${POLICY_API_KEY}" }
    }
  }
}
```

The credential is a reference, not a value. The CI gate confirms that on every commit, so the team never relies on a reviewer noticing a pasted key.

---

### Exercise: Scoped MCP Config Registry and Secret-Leak CI Gate

You start from the bootstrap scaffold: the package skeleton, the data, the committed config fixtures, the Pydantic models, the regexes, and the CLI are all provided. You write the loader logic that makes the registry scope-aware and secret-safe.

#### The Core Idea

Here is the mental model to hold while you build.

Claude Code reads MCP servers from two files, and the file decides the scope. A project .mcp.json is shared in the repo, so it is project scope. A personal ~/.claude.json is yours alone, so it is personal scope. Credentials are externalized: a config value is either a `${VAR}` reference resolved from the environment, or a literal, and a literal that looks like a credential is a leak.

A common wrong assumption is that you set scope per server, the way you set a per-server command or env block. You do not. Scope is a file-level property. The whole .mcp.json is project scope and the whole ~/.claude.json is personal, so your loaders tag every server in a file with that one file's scope.

#### Now Apply It to the Config Registry

Northwind Mutual's registry declares two custom servers and one community server, plus a personal research server for an underwriter. Your loaders parse those files, classify their scope, and resolve credentials. Your CI gate then refuses to merge a config that leaks a secret or references a variable that is not set.

#### What You'll Build

The scope-aware loaders, the one-place credential expansion, and the secret-leak rule that together make `mcp-governance ci-check` a real pass-or-fail gate.

#### Requirements

- load_project_config tags every server as project scope; load_personal_config tags every server as personal scope.
- expand_env replaces every `${VAR}` and `${VAR:-default}` token in each server's args and env from the passed-in environment, and leaves no `${...}` token behind. A referenced variable that is absent and has no default raises a named error. Values with no token pass through unchanged.
- The secret scan reports a literal credential (a known prefix, a credential-named key carrying a literal, or a high-entropy blob) and reports zero leaks when every credential is a `${VAR}` reference.
- `mcp-governance ci-check` exits 0 on the clean fixture and exits 1, naming each violation, on a config with a planted literal token or a missing referenced variable.

#### What This Proves

Meeting these requirements proves you can configure scoped MCP servers with externalized credentials and enforce "no secrets in version control" as a test, which is the registry and identity foundation everything else builds on.

#### Resources

- Starter code: 01-scoped-config-ci-gate/starter/
- The `# TODO:` markers in mcp_governance/scoping.py mark every spot to write code.
- Claude Code MCP configuration docs for .mcp.json and ~/.claude.json.

#### Verify

```bash
.venv/bin/pytest tests/test_scoping.py
POLICY_API_KEY=x GITHUB_TOKEN=y .venv/bin/mcp-governance ci-check fixtures/.mcp.json   # exit 0
```

#### Troubleshooting

- **The clean fixture reports a leak on a `${VAR}` value.** Your leak rule is flagging a reference. Check for `${` first and return "no leak" for any externalized value. Only literals leak.
- **expand_env leaves `${...}` tokens in the output.** You are likely expanding env but not args, or returning the original config instead of a new one. Expand both fields.

#### Going further (optional)

- Extend the secret scan to flag a credential-named key whose value is an empty string, which usually means a developer meant to paste a key and forgot.
- Add a `--format=github` flag to ci-check that prints violations as GitHub Actions annotations.

---

### Solution: Scoped MCP Config Registry and Secret-Leak CI Gate

#### Step-by-Step Solution

**1. Tag scope in the loaders.** load_project_config and load_personal_config both delegate to the provided _load, passing Scope.PROJECT and Scope.PERSONAL. Because scope rides on the whole file, every server in that file inherits it. This is the identity half of the registry.

**2. Expand credentials once.** expand_env walks each server and rebuilds its args and env with _expand_value applied to every string, returning a new config. A missing referenced variable with no default raises MissingEnvVarError naming the variable and the server. Expansion lives only here, so no other module reads os.environ for a credential. This is what keeps secrets externalized and testable.

**3. Write the leak rule.** _looks_like_secret returns "no leak" immediately for any value containing `${`, because that value is externalized. It flags a known credential prefix, a credential-named key carrying a literal, or a high-entropy blob. This is the rule the CI gate runs on every commit.

#### Solution Code

Compare your work to the full solution in 01-scoped-config-ci-gate/solution/.

#### What You Just Proved

You just configured project-scoped and personal-scoped MCP servers with externalized credentials and turned "no secrets in version control" into a test that fails the build. That is the registry and the identity boundary, the first two of the four enterprise decisions, made concrete. On a real platform team this is the gate that stops a pasted key from ever merging, which is the difference between a policy people remember and a policy the pipeline enforces.

#### Common Mistakes to Avoid

- **Reading os.environ directly wherever a credential is needed.** Expansion belongs in one place, with the environment passed in, so the behavior is testable and no module reads secrets ad hoc.
- **Setting scope per server.** Scope is a file-level property, so a personal server does not belong inside the shared .mcp.json.

---

### Tool Descriptions That Beat the Built-In

This demo teaches the skills Exercise 2 applies: when to build a custom MCP server instead of reusing a community one, how to write a tool description an agent will not ignore, and how a schema resource saves the agent from guessing.

#### The Mental Model

Start with build versus reuse. The rule is about ownership of data, not about effort. If a need involves proprietary or PII-bearing data, you build a custom server so the data stays inside something the team controls, with its own access controls and audit trail. If a mature community server already covers a generic, non-proprietary need, you reuse it. Claims and policy data are proprietary and carry PII, so they are custom. GitHub and Slack are generic, so they are community.

Next, tool descriptions. A model picks a tool by reading its description, and it has capable built-ins competing for the same job. A bare description like "Gets a claim" loses to a generic web search or file grep. A description wins when it carries three things: a clear "use this when" trigger, an explicit contrast with the built-in ("use this instead of a web search, because claim data is proprietary and lives only here"), and a concrete example invocation. That is what makes the model reach for your governed tool.

Finally, resources. A schema resource is a content catalog the agent can read to learn the shape of the data. Without it, an agent burns exploratory get_claim calls just to discover what fields and status values exist. With it, the agent reads the catalog once and answers the question directly.

#### Key Steps

1. Score each need against the framework and record the deciding factor.
2. Write each tool's description once, in a single contract, carrying the three built-in-resistant elements.
3. Register the tools on a FastMCP server, pulling the description from the contract.
4. Build the schema catalog from one source so it cannot drift from the data.
5. Publish the catalog as an MCP resource the agent can read.

#### A small worked example

```
Fetch a single insurance claim by its claim ID from the claims database, the system of record.
Use this when you have a claim ID (CLM-#####) and need its status, amount, or adjuster.
Use this instead of a generic web search or file grep: claim data is proprietary and lives only here.
Example: get_claim(claim_id="CLM-10001")
```

That description names the trigger, contrasts with the built-in, and shows an example. Those are the same three things the linter checks for, and the same bar your own descriptions must clear.

---

### Exercise: Custom Servers, Tool Descriptions, and a Schema Resource

Picking up from Exercise 1: the scoped config registry and CI gate are in place. The registry declares two custom servers. Now you build them, describe them so an agent reaches for them, and publish the claims schema as a resource.

#### The Core Idea

Hold three ideas while you build.

First, build versus reuse is a question about data ownership. Proprietary or PII-bearing data goes in a custom server the team controls. A generic need with a mature community server gets reused. Claims and policy are custom; GitHub and Slack are community.

Second, a tool description has to out-compete the model's built-ins. A model reads descriptions to pick a tool, and a bare "Gets a claim" loses to a generic web search or file grep. A winning description names when to use the tool, says explicitly to use it instead of the built-in and why, and shows a concrete example. The linter you write checks for exactly those three elements, and it grades your own tool descriptions against the same bar the project asks of you. That is deliberate: the quality rule you enforce is the quality rule you have to meet.

Third, a resource is a content catalog. Publishing the claims schema as a resource lets an agent learn the available fields and status values by reading one document, instead of making exploratory get_claim calls to reverse-engineer the shape.

**Where the APIs live:** FastMCP servers and resources come from the mcp Python SDK (`from mcp.server.fastmcp import FastMCP`, `@server.tool`, `@server.resource(uri)`). The Anthropic cookbook examples hand-roll the protocol and are tool-only, so use the SDK for this work.

#### Now Apply It to the Governed Tool Surface

You will build the claims-database and policy-lookup servers over Northwind Mutual's local records, write the contract that describes their tools, publish the claims schema as a resource, and build the decision engine that justifies the build-vs-reuse calls.

#### What You'll Build

The build-vs-reuse engine and linter, the tool contracts, the structured tool-failure path, the schema catalog, and its resource registration.

#### Requirements

- decide returns custom when a need is proprietary or handles PII, returns community for a generic non-proprietary need with a mature server, and always carries a non-empty rationale naming the deciding factor.
- Each tool's description carries the three built-in-resistant elements, and every project description passes the linter at full score.
- A lookup for a missing claim or policy returns a structured error result with `is_error=true`, never a raised exception.
- The claims schema is published as a resource at `claims://schema`, and the catalog is derived from a single schema source so it cannot drift from the data.

#### What This Proves

Meeting these requirements proves you can decide build-vs-reuse defensibly, write tool descriptions that prevent built-in fallback, and expose a content catalog as a resource, which is the governed tool surface an agent will actually use well.

#### Resources

- Starter code: 02-governed-tools/starter/
- The `# TODO:` markers in decision.py, contracts.py, servers.py, and schema.py.
- The mcp Python SDK docs for `@server.tool` and `@server.resource`.

#### Verify

```bash
.venv/bin/pytest tests/test_servers.py tests/test_resource.py tests/test_decision.py
.venv/bin/mcp-governance decide
```

#### Troubleshooting

- **Reading the resource returns a coroutine instead of data.** The MCP resource and tool listing APIs are async. read_resource and list_tools must be awaited, and the content comes back as an iterable of content objects whose `.content` holds the text. A synchronous call hands you the coroutine, not its result.
- **Your own descriptions fail the linter.** The linter matches on the phrases the three elements use ("use this when", "instead of", "example:"). Make sure each contract field actually contains its phrase.

#### Going further (optional)

- Add a fourth quality check to the linter, such as a stated output shape, and decide whether your contracts should meet a higher bar.
- Add a sixth integration need to the decision matrix that is genuinely borderline, and write the rationale that defends your call either way.

---

### Solution: Custom Servers, Tool Descriptions, and a Schema Resource

#### Step-by-Step Solution

**1. The decision rules.** decide evaluates rules in priority order and the first match wins. Proprietary or PII data forces custom. No community server forces custom. High customization forces custom as a borderline call. Otherwise the recommendation is community. Each branch records its deciding factor, which is what makes the call defensible later.

**2. The contracts.** CONTRACTS holds one ToolContract per tool, each with a when-to-use, an instead-of-the-built-in, and an example. `render()` turns them into the wire description used by both the server and the bridge, so the description has a single source of truth.

**3. The linter.** lint_description scores the three elements and lists what is missing. The project test asserts every contract scores full marks, so the bar you enforce is the bar you meet.

**4. Graceful failure and the resource.** _not_found returns a structured error rather than raising, so a missing record never crashes a loop. build_schema_catalog renders the single schema source, and the claims server registers it at `claims://schema`.

#### Solution Code

Compare your work to the full solution in 02-governed-tools/solution/.

#### What You Just Proved

You just decided build-vs-reuse with a defensible rationale, wrote tool descriptions that keep an agent from falling back to a generic built-in, and published a content catalog as a resource. That is the governed tool surface. At work, this is what makes an agent reach for the authoritative system of record instead of guessing or web-searching, and it is what lets the agent discover the data's shape without wasting calls.

#### Common Mistakes to Avoid

- **Writing a one-line description like "Gets a claim."** A model will pass it over for a generic built-in. Name the trigger, contrast with the built-in, and give an example.
- **Maintaining the schema catalog as a second copy of the field list.** Derive it from one source so it cannot drift from the data.
- **Raising an exception on a missing record.** Return a structured error so the loop and the audit trail keep working.

---

### The Four Enterprise MCP Decisions and the Audited Loop

This demo teaches the skill Exercise 3 applies: how the four enterprise MCP decisions become named components, and how an audited agent loop records every governed tool call without storing raw data.

#### The Mental Model

People can recite the four enterprise MCP decisions as a list. The point of this exercise is that each one is a thing in the code, not a slogan.

- **Registry** is the scoped config you built in Exercise 1. It is the catalog of declared servers.
- **Identity** is the scope carried onto every record. It is the boundary that says a call came from project context, not personal.
- **Gateway** is a single runner that every governed tool call passes through. Because every call goes through one place, you can record it in one place.
- **Audit trail** is an append-only log of those records.

Two ideas make the audit trail trustworthy. First, errors are values, not exceptions. A tool that hits a missing record returns a structured error so the loop keeps going and the outcome is recorded as an error, rather than crashing. Second, the trail stores a digest of the arguments, never the raw arguments. A claim id is PII-adjacent, so hashing it means the compliance log never carries the id in cleartext while still proving identical calls produce identical digests.

The bridge is what connects your governed servers to the model. In a live Claude Code session, the MCP client connects to each server over stdio and presents their tools to the model. Here you do the same thing in-process, and you combine the tools from every configured server so the model sees all of them at once.

#### Key Steps

1. Hash tool arguments into a stable digest.
2. Append audit entries to a trail that has no mutate or delete API.
3. Route every tool call through one gateway that records exactly one entry per call.
4. Build the bridge by reading the tools from both servers, so they are available together.
5. Drive the model with a loop that continues on tool_use and stops on end_turn.

#### A small worked example

```json
{
  "timestamp": "1970-01-01T00:00:00+00:00",
  "server": "claims-database",
  "scope": "project",
  "tool": "get_claim",
  "caller_identity": "ci-bot",
  "arg_digest": "9f2c...e1",
  "outcome": "ok"
}
```

A reviewer can see which server and scope handled the call and how it ended. The claim id that was looked up never appears.

---

### Exercise: Audited Agent Loop and Append-Only Audit Trail

Picking up from Exercise 2: the governed servers, their descriptions, and the schema resource exist. Now you run them under audit, which completes the gateway and audit-trail decisions and brings the project to its finished state.

#### The Core Idea

Hold these ideas while you build.

The gateway is one runner every governed tool call passes through. Because every call goes through one place, the audit entry can be written in one place, exactly once per call. The audit trail is append-only: there is no mutate or delete API, so a compliance log can never be quietly edited. The trail stores a digest of the arguments rather than the raw arguments, so a claim id never lands in the log in cleartext while identical calls still produce identical digests.

The bridge is worth understanding clearly. In a live Claude Code session, the MCP client connects to each server over stdio, discovers their tools, and presents them to the model. You build the in-process equivalent: it reads each server's registered tools and re-exposes them to the model. Production would use the real stdio client, and the bridge stands in for it so the loop is testable end to end.

#### Now Apply It to the Audited Loop

You will hash arguments, make the trail append-only, route every call through the gateway, combine both servers' tools, and drive the model with a stop-reason loop.

#### What You'll Build

arg_digest, the append-only record, the AuditedToolRunner gateway, the bridge that merges both servers, and the run_agent loop.

#### Requirements

- arg_digest returns a stable hash: identical arguments produce identical digests, and a raw claim id or policy id never appears in cleartext in an entry.
- The trail is append-only, and the gateway records exactly one entry per tool call, on success and on error, each carrying the scope.
- The bridge exposes the tools from both claims-database and policy-lookup at the same time, so the model can choose any of the three tools in one loop.
- The loop continues while the model requests tools and stops on end_turn. The iteration cap is only a backstop.

#### What This Proves

Meeting these requirements proves you can implement the four enterprise decisions as working components, so every governed tool call is recorded for compliance without exposing raw data.

#### Resources

- Starter code: 03-audited-loop/starter/
- The `# TODO:` markers in audit.py, bridge.py, and loop.py.

#### Verify

```bash
.venv/bin/pytest                      # the whole suite is green and equals the reference
.venv/bin/pytest -m live              # optional, needs ANTHROPIC_API_KEY
```

**Using the Vocareum proxy?** The `-m live` tests make real Claude API calls, so set `ANTHROPIC_BASE_URL=https://claude.vocareum.com` alongside your ANTHROPIC_API_KEY — a proxy key sent to the default endpoint returns a 401. See the Vocareum key setup page in Lesson 1.

#### Troubleshooting

- **Only the claims tools show up for the model.** The bridge is reading one server. Read both servers' tools and append them to one combined list.
- **The loop never stops or stops too early.** Termination is driven by stop_reason. Continue while it is tool_use and return when it is end_turn. Do not stop on the iteration count except as a backstop.

#### Going further (optional)

- Add a caller_identity derived from the active scope and assert the live test records it.
- Persist the trail to disk between runs and write a small report that groups calls by tool and outcome.

---

### Solution: Audited Agent Loop and Append-Only Audit Trail

#### Step-by-Step Solution

**1. The digest.** arg_digest hashes a canonical JSON encoding of the arguments, so identical arguments produce identical digests and the raw values never appear in the log.

**2. The append-only trail.** record appends to an internal list, and the class exposes no mutate or delete API. The trail can be read as an ordered tuple and serialized, but never edited after the fact.

**3. The gateway.** AuditedToolRunner.run computes the digest, resolves the server and scope from the bridge, dispatches the call, maps the result to an outcome, catches any exception into a structured error so the loop survives, and records exactly one entry.

**4. The bridge and the loop.** build_bridge reads the tools from both servers and exposes them together. run_agent seeds the conversation, calls the model, dispatches each tool request through the gateway, and stops on end_turn.

#### Solution Code

Compare your work to the full solution in 03-audited-loop/solution/. This stage equals the complete reference project.

#### What You Just Proved

You just implemented the four enterprise MCP decisions as named components: the registry from Exercise 1, the identity carried as scope, the gateway every call passes through, and the append-only audit trail. The live test proves a real model selects your governed custom tool, which closes the loop on the tool descriptions you wrote in Exercise 2. At work, this is the artifact that lets a compliance reviewer answer "which tool calls touched a claim, in which scope, and how did they end?" from a log that holds no raw PII.

#### Common Mistakes to Avoid

- **Logging the raw tool input.** A claim id is PII-adjacent, so storing it in the audit entry puts cleartext PII in the compliance log. Store a digest instead. It still proves identical calls match, and a test asserts the raw id never appears in the serialized trail.
- **Letting a tool exception propagate.** If the gateway does not catch it, one failed call crashes the whole loop. Catch it into a structured error and record the outcome.
- **Wiring a single server into the bridge.** The model must see every configured server's tools at once, so read both servers when you build the bridge.

---

### MCP Governance Review

#### What You Built

You started with a team wiring MCP servers by hand, with keys in config files and no way to answer a compliance question. You finished with a governance layer that turns the four enterprise MCP decisions into working code. Here is what you proved you can do.

- **Configure scoped MCP servers with externalized credentials.** You wrote loaders that tag project and personal scope, expanded `${VAR}` credentials in one place, and built a CI gate that fails the build on a committed secret or a missing referenced variable. (Registry and identity.)
- **Decide build-vs-reuse and write descriptions that beat the built-in.** You scored integration needs against a framework with a defensible rationale, and wrote tool descriptions that keep an agent from falling back to a generic built-in, graded by a linter the project holds itself to.
- **Publish a content catalog as an MCP resource.** You exposed the claims schema at `claims://schema` so an agent discovers fields without exploratory tool calls, derived from a single source so it cannot drift.
- **Implement the four enterprise decisions end to end.** You routed every governed tool call through one gateway, recorded each as a digest in an append-only audit trail carrying its scope, and proved a real model selects your governed tool.

#### How It Fits Together

The registry declares the servers. The scope tags them with an identity. The gateway is the single path every call takes, which is exactly why the audit trail can record every call in one place. The tool descriptions and the schema resource are what make the model use the governed servers well in the first place. Pull any one piece out and the governance story has a hole.

---

## LESSON 12: Project — PriceScout: Agentic Analyst

### Project Overview

#### Project Introduction

**PriceScout: The AI-Powered Competitor Analyst**

For this project, you're a Senior Strategy Analyst at a new, fast-growing AI company. Your company builds infrastructure for developers to run large language models, and you're in a market with tons of competition. Everyone is changing their prices, adding new models, and updating features every week.

#### The Problem You Face

Right now, you spend more than half your week manually checking competitor websites. You have a spreadsheet open, and you're bouncing between tabs, copying and pasting pricing for models like 'Llama 3' or 'Deepseek v3' from different sites. It's slow, it's tedious, and by the time you finish your report, the data is already old. Your team can't make fast, smart decisions about your own pricing and product strategy because you're always playing catch-up.

#### Your Mission: Build an Automated Intelligence Bot

Your goal is to build a tool that does this work for you. We're going to create a chatbot that you can simply ask questions to, like:

- "How much does DeepInfra charge for Deepseek v3?"
- "Go find the pricing for Groq."
- "Compare the prices for CloudRift AI and DeepInfra."

Behind the scenes, this bot will use AI to understand your question, use tools to browse the web, scrape the relevant data, and store it in a database for future use.

#### How You'll Build It with MCP

This is where the Model Context Protocol (MCP) becomes so useful. Instead of building one giant, complicated application, you're going to use MCP to connect several small, specialized "agents" or servers.

- **The LLM Client**: This is our "manager" agent. We'll use the Anthropic Claude model. Its job is to understand our natural language questions and decide which tools to use.
- **The Scraper Server**: This is our "web researcher." We will build this custom MCP server ourselves using Python. Its job is to take a URL, use the Firecrawl service to scrape its content, and save that data.
- **The Database Server**: This is our "memory." We'll use a pre-built MCP server for SQLite. Its job is to store the data our scraper finds so we can ask questions about it later without having to scrape the same site again.
- **The Filesystem Server**: A pre-built server (run with npx) that lets the client read and write local files. It also shows MCP is language-agnostic — your Python client talks to this Node.js server.

You're not just building a chatbot; you're building an entire system of agents that work together.

#### Project Assessment

You'll submit your project and it will be graded by Udacity mentors using a Rubric you'll find on the following pages. Make sure to check the rubric as you complete your project and before you submit it.

---

### Environment Setup

Let's walk through the technical environment you'll be using for this project.

#### 1. The Core Protocol: MCP (Model Context Protocol)

This is the most important concept in the project. MCP is the set of rules—the "protocol"—that allows our different pieces of software to talk to each other. It's like the common language our "agents" use.

**Why we're using it:** Instead of building one giant, complex app, we're building a system of small, independent "servers." MCP is the protocol that lets our main client discover and give commands to the server and our database.

#### 2. The Main Application: Python & Asyncio

The entire project is written in Python. You'll specifically using modern Python (3.10+) for asynchronous programming.

#### 3. The Client

This is the heart of our application and acts as the "orchestrator."

- **Anthropic API**: This is our LLM, our "brain." We use the anthropic Python library to send our user's query to a Claude model. The model's job is to understand the text and decide if it needs to use a tool.
- **mcp (Client Library)**: We use the mcp library to manage all our server connections. It handles the low-level work of connecting to the servers listed in server_config.json, sending the tool-call commands, and getting the results back.
- **dotenv**: A simple but handy library for loading our API keys (like ANTHROPIC_API_KEY) from the .env file. This keeps our secret keys out of the main code.

#### 4. The "Specialists": The MCP Servers

These are our independent workers.

**The Custom Scraper:**

- **FastMCP**: This is a helper from the mcp library that makes it very easy to turn our Python functions into an MCP server.
- **Firecrawl**: This is the third-party scraping service. You'll use the firecrawl-py library to send a URL to it and get back clean Markdown or HTML. This saves us from having to write a complex web scraper ourselves.

**The SQLite Server (Pre-built):**

- You are using a pre-built MCP server for SQLite.

**The Filesystem Server (Pre-built):**

- This is another pre-built server, this one run using npx (from the Node.js world). This shows that MCP is language-agnostic. Our Python client can easily talk to this Node.js server to read or write files.

#### 5. The Environment Manager: uv

The project uses uv instead of pip or conda.

**uv**: This is a new, extremely fast Python package manager. It does the job of pip (installing packages) and venv (creating virtual environments). The `uv sync` command reads our pyproject.toml file and installs exactly the packages we need, making our setup quick and reproducible.

So, to summarize, the environment is:

- A "manager" (client.py) that uses an LLM (anthropic) to make decisions.
- A "language" (MCP) that lets the manager talk to its workers.
- A team of "workers" (MCP servers) that perform special tasks: one custom Python server (server.py) for scraping and two pre-built servers for databases and files.
- All of it is built in Python using modern asyncio and managed by a fast packager called uv.

#### Workspace Instructions

- On the following pages, you'll find a workspace with all of the necessary tooling already installed.
- The workspace on the following page contains the starter code for the project
- If you click on the "Cloud Resources" tab above, you'll find an Anthropic API key for you to use in your project. This key has a $5.00 budget, so use it wisely, there is no need to use expensive reasoning models in this project.

#### Local Machine Instructions

##### Setting Up Your Local Environment

If you prefer to work locally instead of in the provided online workspace, here is a complete guide to getting your environment set up.

**Step 1: Get the Project Files**

First, download the project files (including starter_server.py, starter_client.py, pyproject.toml, server_config.json, etc.) to a folder on your computer.

**Step 2: Install Prerequisite Tools**

You'll need three main tools installed on your system:

1. **Python (version 3.10 or newer)**: This project requires Python 3.10 or higher. You can download it from python.org (opens in a new tab).
2. **uv (the Python packager)**: We use uv to manage our Python packages. It's incredibly fast. The README.md also mentions it. You can install it by following the instructions at astral.sh/uv (opens in a new tab). A common command is:

```bash
# For macOS, Linux, or WSL
curl -LfsS https://astral.sh/uv/install.sh | sh
```

3. **Node.js (for npx)**: One of our MCP servers (the filesystem server) is run using npx, which comes with Node.js. You can download it from nodejs.org (opens in a new tab).

**Step 3: Create Your Virtual Environment**

Once the tools are installed, open your terminal (like Terminal, PowerShell, or Command Prompt) and navigate into your project folder:

```bash
cd path/to/your/mcp-project
```

Now, let's create a Python virtual environment using uv:

```bash
# This creates a new virtual environment in a folder named .venv
uv venv
```

**Step 4: Activate and Sync Your Environment**

Next, you need to "activate" this environment. This tells your terminal to use this specific environment's Python and packages.

```bash
# On macOS or Linux
source .venv/bin/activate

# On Windows (PowerShell)
.venv\Scripts\Activate.ps1
```

With your environment active, install all the project dependencies from the pyproject.toml file with a single command:

```bash
# This reads pyproject.toml and installs everything
uv sync
```

**Step 5: Set Up Your API Keys**

The project needs API keys for Anthropic (our LLM) and Firecrawl (our scraper). The code in the starter files is set up to read these from a .env file.

Create a new file in your project folder named `.env`

Open this file in your code editor and add your keys, like this:

```
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxx
FIRECRAWL_API_KEY=fc-xxxxxxxxxxxxxxxx
```

**Step 6: Update Your Server Configuration (Important!)**

This is a small but critical step. The starter_client.py file uses server_config.json to know how to start the other MCP servers. The default path for your scraper server is set for the online workspace. You need to update it for your local machine.

1. Open server_config.json.
2. Find the "llm_inference" server.
3. Change the "args" list to point to your starter_server.py file. The original path is "mcp-project/server.py", but since your file is in the same folder, you can just use its name.

Find this block:

```json
"llm_inference": {
    "command": "uv",
    "args": ["run", "mcp-project/server.py"]
},
```

And change it to this (to match the file you're editing):

```json
"llm_inference": {
    "command": "uv",
    "args": ["run", "starter_server.py"]
},
```

**Step 7: You're Ready to Go!**

That's it! Your local environment is fully configured. You can now complete the tasks in starter_server.py and starter_client.py and run your project locally by executing the client file from your activated terminal:

```bash
python starter_client.py
```

---

### Instructions

#### Project Rubric

On the following pages, you'll find the rubric that will be used to assess your project, please check the rubric while completing the project, and before submission.

#### Project Starter Files

If working locally, you can download the starter files from the workspace on the following page. Just select the files and right click, choose "download file".

To complete the project, your scraper server needs to talk to the Firecrawl service. This requires a free API key.

1. **Go to the Sign-up Page.** Use this link to create a new, free account: https://www.firecrawl.dev/signin (opens in a new tab). You can sign up quickly using a Google, GitHub, or email account.
2. **Find Your API Key.** Once you have signed in, you will be on your dashboard.
   - On the left-hand menu, click on the "API Keys" section.
   - You will see your first API key already created for you, labeled "Default".
3. **Copy Your Key.** Copy the API key (it will be a long string that starts with `fc-...`).
4. **Add the Key to Your Project.** Open the .env file in your project folder. Paste your Firecrawl API key directly after `FIRECRAWL_API_KEY=`. Your .env file should look like this (but with your real keys):

```
FIRECRAWL_API_KEY=fc-your-firecrawl-key-goes-here
```

That's it! Once your key is in the .env file, your starter_server.py will be able to connect to Firecrawl and scrape the websites.

#### Project Instructions

Here are the step-by-step instructions to guide you through completing this project. We'll build the server's tools first, then wire up the client to use them.

##### Step 0: Prerequisites (Your Environment)

Before you write any code, let's make sure your environment is ready.

**Set API Keys:** Create a new file in the root of your project folder named `.env`. This file is used to store your secret API keys. Open it and add your keys from Anthropic and Firecrawl:

```
ANTHROPIC_API_KEY=your-anthropic-key-goes-here
FIRECRAWL_API_KEY=your-firecrawl-key-goes-here
```

**Configure Your Server Path:** Open the server_config.json file. We need to tell the client how to find and run your starter_server.py file. Find the "llm_inference" server configuration:

```json
"llm_inference": {
"command": "uv",
"args": ["run", "mcp-project/server.py"]
},
```

Change the "args" to point to the starter_server.py file you will be editing:

```json
"llm_inference": {
 "command": "uv",
 "args": ["run", "starter_server.py"]
},
```

##### Step 1: Build Your Scraper Server (starter_server.py)

Open starter_server.py. This file will become your custom MCP server that scrapes websites. We need to complete the two functions marked as tools.

**Task 1.1: Complete the scrape_websites tool**

This function will use Firecrawl to scrape a list of websites, save their content to files, and update a central scraped_metadata.json file.

Inside the scrape_websites function, replace the `# continue your solution here ...` comment with logic to do the following:

1. **Load Existing Metadata:** Try to open and load scraped_metadata.json. If it doesn't exist or is empty, initialize scraped_metadata as an empty dictionary `{}`.
2. **Initialize:** Create a list called successful_scrapes to hold the names of providers we successfully scrape.
3. **Loop Through Websites:** Iterate over the websites dictionary (which contains provider_name -> url pairs).
4. **Inside the Loop (for each website):**
   - Wrap the scraping logic in a `try...except` block to handle any errors.
   - Log that you are starting to scrape (e.g., `logger.info(f"Scraping {provider_name}: {url}")`).
   - **Call Firecrawl:** `scrape_result = app.scrape(url, formats=formats).model_dump()`.
   - Create a metadata dictionary for this provider, including its name, URL, domain, and scrape time.
   - **If Successful:** Check if `scrape_result.get('success', False)` is true.
     - **Save Content:** Loop through the formats (e.g., 'markdown', 'html'). For each format, get the content from scrape_result, create a filename (like `f"{provider_name}_{format_type}.txt"`), and write the content to a file in the SCRAPE_DIR.
     - **Update Metadata:** Add the filenames to your metadata dictionary (under a content_files key). Add the page title and description from the scrape result.
     - Add the provider_name to your successful_scrapes list.
   - **If Failed:** Log the error from scrape_result.
   - **Finally:** Add your metadata dictionary to the main scraped_metadata dictionary (e.g., `scraped_metadata[provider_name] = metadata`).
5. **After the Loop:**
   - Write the entire scraped_metadata dictionary back to the scraped_metadata.json file.
   - Log the final results.
   - Return the successful_scrapes list.

**Task 1.2: Complete the extract_scraped_info tool**

This function will read the data you just saved.

Inside the extract_scraped_info function, replace the `# contine your response here ...` comment with logic to do the following:

1. **Load Metadata:** Open and load the scraped_metadata.json file inside a `try...except` block.
2. **Find a Match:** Loop through the scraped_metadata dictionary. For each provider_name and metadata entry, check if your identifier matches any of these:
   - The provider_name
   - The `metadata.get('url', '')`
   - The `metadata.get('domain', '')`
3. **If a Match is Found:**
   - Make a copy of the metadata (e.g., `result = metadata.copy()`).
   - Check if the metadata has 'content_files'. If it does, create a new `result['content']` dictionary.
   - Loop through the content_files (e.g., format_type, filename).
   - Read the content from the file (e.g., `os.path.join(SCRAPE_DIR, filename)`) and store it in `result['content'][format_type]`.
   - Return the result dictionary as a formatted JSON string: `return json.dumps(result, indent=2)`.
4. **If No Match/Error:** If the loop finishes with no match or if you hit an error (like FileNotFoundError), return a string message like `f"There's no saved information related to identifier '{identifier}'."`.

##### Step 2: Build Your Client Application (starter_client.py)

Open starter_client.py. This is your "manager" app that will talk to your server. We just need to fill in the sections marked `# complete`.

**In `Configuration.load_config`:**

- Implement the logic to open and read the file_path.
- Load the JSON: `config = json.load(f)`.
- Add error handling (the `try...except` block is provided).
- Check if mcpServers is in the config: `if "mcpServers" not in config: ...`
- Return the config.

**In `Server.initialize`:**

The server_params object is empty. Fill it using the self.config dictionary:

```python
server_params = StdioServerParameters(
command=command,
args=self.config["args"],
env={**os.environ, **self.config["env"]} if self.config.get("env") else None,
)
```

**In `Server.list_tools`:**

- Check if the session exists: `if not self.session: ...`
- Call the session to get tools: `tools_response = await self.session.list_tools()`.
- Format the response. The starter code provides the loop; you just need to populate the tool_def dictionary:

```python
tool_def: ToolDefinition = {
"name": tool.name,
"description": tool.description,
"input_schema": tool.inputSchema
}
```

**In `Server.execute_tool`:**

Implement the retry loop. The core of the try block is:

```python
logging.info(f"Executing {tool_name}...")
result = await self.session.call_tool(name=tool_name, arguments=arguments, read_timeout_seconds=timedelta(seconds=60))
return result
```

**In `DataExtractor.extract_and_store_data`:**

After loading the pricing_data, loop through the plans. Inside the `for plan in pricing_data.get("plans", []):` loop, add the sqlite_server.execute_tool call to insert the data into the database.

```python
await self.sqlite_server.execute_tool("write_query", {
    "query": f"""
INSERT INTO pricing_plans (company_name, plan_name, input_tokens, output_tokens, currency, billing_period, features, limitations, source_query)
VALUES (
'{pricing_data.get("company_name", "Unknown")}',
'{plan.get("plan_name", "Unknown Plan")}',
'{plan.get("input_tokens", 0)}',
'{plan.get("output_tokens", 0)}',
'{plan.get("currency", "USD")}',
'{plan.get("billing_period", "unknown")}',
'{json.dumps(plan.get("features", []))}',
'{plan.get("limitations", "")}',
'{user_query}')
"""
})
```

**In `ChatSession.process_query`:**

- **Model Name:** Change `<ENTER_MODEL_NAME>` to a Vocareum-available model. Use the same dated model the solution uses: `'claude-sonnet-4-5-20250929'`.
- **`if content.type == 'text':` block:**
  - Add the text to the full_response: `full_response += content.text + "\n"`.
  - Add the content to the assistant's message: `assistant_content.append(content)`.
  - Check if this is the only content. If so, the model is done:

```python
if len(response.content) == 1:
process_query = False
```

- **`elif content.type == 'tool_use':` block:**

This is the full tool-use loop. The logic is:

1. Append the tool use request to assistant_content and then to messages.
2. Get the tool id, args, and name from the content.
3. Find the server that has this tool.
4. execute_tool on that server.
5. Append the tool_result to messages.
6. Call `self.anthropic.messages.create` again with the new messages list.
7. Check if the new response is just text, and if so, stop the loop.

**In `ChatSession.show_stored_data`:**

Add the tool call to read from the pricing_plans table:

```python
pricing = await self.sqlite_server.execute_tool("read_query", {
    "query": "SELECT company_name, plan_name, input_tokens, output_tokens, currency FROM pricing_plans ORDER BY created_at DESC LIMIT 5"
})

print("\nRecently Stored Data:")
print("=" * 50)

print("\nPricing Plans:")
# result.content[0].text is a JSON string of rows — parse it first.
import json
rows = json.loads(pricing.content[0]["text"])
for plan in rows:
    print(f"  • {plan['company_name']}: {plan['plan_name']} - Input Token ${plan['input_tokens']}, Output Tokens ${plan['output_tokens']}")

print("=" * 50)
```

##### Step 3: Run and Test Your Project

You are now ready to run your application!

1. **Run the Client:** In your terminal (with your virtual environment activated), run:

```bash
python starter_client.py
```

2. **Test Your Tools:** Your client will start, connect to all 3 servers (your scraper, sqlite, and filesystem), and give you a `Query:` prompt.

Use the Test Prompts from the README.md:

**First, scrape the sites:**

```
"scrape these sites: {'cloudrift': 'https://www.cloudrift.ai/inference', 'deepinfra': 'https://deepinfra.com/pricing', 'fireworks': 'https://fireworks.ai/pricing#serverless-pricing', 'groq': 'https://groq.com/pricing'}"
```

**Then, ask questions about the scraped content:**

```
"How much does cloudrift ai (https://www.cloudrift.ai/inference) charge for deepseek v3?"
"How much does deepinfra (https://deepinfra.com/pricing) charge for deepseek v3"
"Compare cloudrift ai and deepinfra's costs for deepseek v3"
```

**Check your database:**

Type `show data` to see the structured data your DataExtractor saved to the SQLite database.

**Note:** One suggestion would be to read the data from the SQLite database at the time of comparing the costs of Cloudrift AI and DeepInfra, and then execute the comparison prompt on the retrieved data. Otherwise, Scrape will read the data again, which may result in additional API credit consumption.

#### Starter Code Repository

Starter files for the project can be found in this GitHub repository as well as the workspace below: https://github.com/udacity/cd14712-exercises (opens in a new tab)

---

### Preparing for Submission

#### Project Rubric

On the following pages, you'll find the rubric that will be used to assess your project, please check the rubric while completing the project, and before submission.

Your submission will consist of two parts: your completed code and proof that your project works.

#### Step 1: Gather Your Evidence

Before you clean your project folder, you must run your completed application and capture screenshots of it working. This is the most important part of your submission.

1. **Run Your Client:** In your terminal (with your virtual environment activated), run your client:

```bash
python starter_client.py
```

2. **Execute the Test Prompts:** At the `Query:` prompt, you will run the test prompts from the README.md file and take screenshots.

**Test 1: Scraping.** Run the scrape command. Make sure your screenshot shows the command you typed and the successful "Successfully scraped 4 out of 4 websites" (or similar) output.

```
Query: scrape these sites: {'cloudrift': 'https://www.cloudrift.ai/inference', 'deepinfra': 'https://deepinfra.com/pricing', 'fireworks': 'https://fireworks.ai/pricing#serverless-pricing', 'groq': 'https://groq.com/pricing'}
```

**Take Screenshot 1**

**Test 2: Asking a Question.** Run one of the comparison questions. Your screenshot should show the query and the bot's full, natural-language answer.

```
Query: Compare cloudrift ai and deepinfra's costs for deepseek v3
```

**Take Screenshot 2**

**Test 3: Checking the Database.** Run the show data command. This proves your DataExtractor worked and saved the information to the SQLite database. Your screenshot must show the `Query: show data` command and the formatted table of pricing plans it prints out.

```
Query: show data
```

**Take Screenshot 3**

3. **Create Your Evidence File:**
   - Create a single document (e.g., using Google Docs, Word, or a Markdown file) named evidence.
   - Paste your three screenshots into this document in order.
   - Save this file in your project folder as evidence.pdf or evidence.md.

#### Step 2: Clean Your Project Folder

Now that you have your evidence, you must clean your project folder to remove temporary files, cached files, and personal secrets.

Please DELETE the following files and folders from your project directory:

- `.env` (This file contains your secret API keys and should NEVER be shared.)
- `test.db` (This database file is generated automatically.)
- `scraped_content/` (This entire folder and all the text files inside it.)
- `.venv/` (Your virtual environment folder.)
- Any `__pycache__/` folders you see.

#### Step 3: Check for Required Files

After cleaning, your project folder should contain all the code and evidence needed for the reviewer. Please make sure the following files are present:

- evidence.pdf (or evidence.md)
- starter_server.py (Your completed server file)
- starter_client.py (Your completed client file using the Anthropic API)
- server_config.json (Make sure the "llm_inference" path points to starter_server.py!)
- pyproject.toml
- uv.lock
- README.md

#### Step 4: Create Your ZIP File

You will submit a single .zip file containing all the required project files.

1. Navigate to the folder outside your project directory.
2. Right-click on your project folder (the one containing starter_server.py, evidence.pdf, etc.).
3. Choose "Compress..." (on macOS) or "Send to > Compressed (zipped) folder" (on Windows).
4. Name the resulting zip file `mcp_project_submission.zip`.

#### Step 5: Final Check

To prevent submission issues, a great final step is to check the file you just created:

1. Move your new .zip file to a different location (like your Desktop).
2. Unzip it (double-click on macOS or "Extract All..." on Windows).
3. Look inside the new folder. Do you see all the required files from Step 3, especially your evidence.pdf file?
4. Are all the files you were supposed to delete in Step 2 gone?

If everything looks correct, you are ready to submit.

#### Step 6: Submit Your Project

Upload the single `mcp_project_submission.zip` file you created and checked. You're all done!

---

### Rubric

Use this project rubric to understand and assess the project criteria.

#### Custom MCP Server

| Criteria | Submission Requirements |
|----------|------------------------|
| Implement scrape_websites tool to scrape, persist, and track metadata | Running the tool creates scraped_content/ with one file per {provider}_{format}.txt for each successful provider and creates/updates scraped_metadata.json containing provider name, url, domain, scraped_at, content_files, title, description. Tool returns a list whose length equals number of successful scrapes. |
| Implement extract_scraped_info tool to load metadata and return file contents | Calling the tool with an identifier that matches provider name, URL, or domain returns a formatted JSON string whose content field includes loaded text for each available format; non-matching identifier returns a plain-text message indicating no saved information. |

#### AI-Powered MCP Client

| Criteria | Submission Requirements |
|----------|------------------------|
| List available MCP tools | Server.list_tools checks session existence, calls list_tools(), and returns a list of dicts containing name, description, input_schema. |
| Execute tools with retries | Server.execute_tool contains a retry loop and within each attempt logs execution, calls session.call_tool(...) with a 60-second read timeout, and returns the result on success. |
| Persist structured pricing to SQLite via MCP | DataExtractor.extract_and_store_data iterates pricing_data["plans"] and executes the provided write_query insertion exactly as specified (including column order and json.dumps for features). |
| Drive tool use via LLM and complete tool-use loop | ChatSession.process_query sets a real model name (e.g., claude-3-5-sonnet-20240620), appends text chunks to full_response, appends assistant content, handles single-text completion exit, and for tool_use performs the full 1–7 loop (append tool request, locate server, execute tool, append tool result, call model again, and exit if next response is text only). |
| Display recently stored data from DB | ChatSession.show_stored_data executes the provided read_query, prints the header lines, iterates result rows, and prints the formatted bullet lines including company, plan, and token pricing, then a closing separator. |

#### Orchestrate an Agentic Workflow

| Criteria | Submission Requirements |
|----------|------------------------|
| Orchestrate a functional multi-agent MCP workflow | The running client connects to three MCP servers (custom scraper, SQLite, filesystem where applicable) and, from natural-language queries, delegates to the correct tools to scrape, analyze, and store competitor pricing, then answer follow-ups using stored data. |
| Demonstrate comparison Q&A | Screenshot showing the comparison query `Compare cloudrift ai and deepinfra's costs for deepseek v3` and a full natural-language answer. |
| Demonstrate scraping success | **Screenshot** showing the `scrape these sites: {...}` query and output confirming success count (e.g., "Successfully scraped 4 out of 4 websites" or equivalent success log). |

#### Suggestions to Make Your Project Stand Out

- Add a retry/backoff and robots-aware crawl policy with per-provider rate limits and deduplication.
- Implement a caching layer: check scraped_metadata.json timestamps and skip re-scraping unless stale, with a `--force` option.
- Add a "pricing change alert" tool that diffs current vs. prior scrapes and summarizes changes in the response.
- Add unit tests for the two tools and a smoke test that validates DB schema and a full scrape-to-answer flow.
- Build a small CLI/terminal UI that streams tool events (scrape → parse → DB write → answer) for transparency.

---

## VIDEO TRANSCRIPTS — STATUS

All written course materials for **Lessons 1–12** are complete in this file, including the final project (Project Overview, Environment Setup, Instructions, Preparing for Submission, and Rubric).

**16 video transcripts are inserted**, each under a `#### Video Transcript` heading at the exact point in the lesson where it belongs. They were reflowed from cue-per-line into readable paragraphs, with obvious speech-to-text garbles lightly corrected (for example "clawed desktop" → "Claude Desktop", "Sup-abase" → "Supabase", "sales force" → "Salesforce", "SOLP" → "SOAP", "OOS page" → "OAuth page", "an SLN server" → "an ESLint server", "grab" → "Grep", "the main specific calculations" → "domain-specific calculations", "cloth needs" → "Claude needs", "typo.com" → "typicode.com", "SLA validation detected" → "SLA violation detected").

### ✅ Inserted (16)

| Lesson | Video | Source |
|--------|-------|--------|
| 1 | Intro to MCP | `.srt` |
| 2 | Why MCP? | `.srt` |
| 2 | Core Concepts of MCP | `.srt` |
| 2 | MCP in the Wild — Case Studies | `.srt` |
| 2 | Your First MCP Interaction — Use Case Walkthrough | `.srt` |
| 3 | The Host, The Client, and The Server | `.srt` |
| 3 | The Language of MCP — JSON-RPC 2.0 | `.srt` |
| 3 | Transport Mechanisms — stdio and Streamable HTTP | `.srt` |
| 3 | Lifecycle Management | `.srt` |
| 4 | Server Features — Tools, Prompts and Resources | `.srt` |
| 5 | Client Features — Roots, Sampling and Elicitation | `.srt` |
| 7 | Demo: Integrating MCP servers with agents | supplied |
| 7 | Solution: Code Quality Reviewer | supplied |
| 9 | Custom Tools in Claude Agent SDK | supplied |
| 10 | Demo: Multiple Tools with External API Integration | supplied |
| 10 | Solution: API Validator | supplied |

Eleven came from the extracted `.srt` files under `Subtitles/M01`–`M05`; five were supplied in the course paste for the modules whose subtitle archives were never unpacked.

### Pages with no transcript

These pages carry no video transcript in the course source. Each introduces its demo in prose and moves straight to the next section.

| Lesson | Page |
|--------|------|
| 6 | Calculator Server exercise and solution |
| 8 | Every page — the Inventory Agent module (its "See the Finished Project" video has no transcript in the paste) |
| 11 | Every page — the MCP Governance module |
| 12 | The PriceScout project |

### Source oddities, reproduced not fixed

- **"very high conversion rates."** In the PermitNow case study (Lesson 2), both the transcript and the written page say the lengthy questionnaire "ends up causing very high conversion rates as users get frustrated and abandon the process." The sentence contradicts itself — abandonment produces *low* conversion. Reproduced verbatim in both places.
- **"Uderstanding" in a heading.** The Lesson 3 page title reads "The Host, The Client, and The Server: Uderstanding MCP Roles" in the source. Left as-is.
- **A model-name mismatch in the project rubric.** The PriceScout instructions tell you to use `claude-sonnet-4-5-20250929`; the rubric's matching criterion says "e.g., claude-3-5-sonnet-20240620". Both reproduced.
- **A stray fragment in the rubric.** The "Display recently stored data from DB" row is preceded in the source by an orphaned table fragment (`| data from DB |`). Dropped, since it is a rendering artifact rather than content.

