# Agent Evaluation and Observability with Claude — Complete Course Materials

---

## LESSON 1: Introduction to Agent Evaluation and Observability with Claude

### Agent Evaluation and Observability with Claude

An AI agent is only useful if you can trust what it does. This course teaches you to measure an agent's work and watch how it behaves in production.

You will learn three skills:

- **Structured outputs.** You use a schema to make an agent return data in a fixed format. The output stays predictable, and your code can read it without guesswork.
- **Evaluation.** You write tests that score an agent on three things: did it finish the task, was the answer good, and did it hold up run after run.
- **Observability.** You record what the agent does on each run, so you can find and fix problems in production.

You practice these skills on real systems:

- A mortgage document extractor whose schema refuses to invent data.
- An insurance policy pipeline that sends each document to auto-approve or to a human reviewer.
- A supply-chain risk investigator that turns sources that disagree into one honest briefing.
- A final project that brings evaluation and observability together.

The three projects and the final project are written in Python. A few shorter lessons use the Claude Agent SDK in TypeScript.

By the end, you can build agents you trust, and prove it with numbers.

---

### Prerequisites

Before starting this course, you should be comfortable with the following. You don't need to be an expert in any of them — a working familiarity is enough.

#### Programming

- **Python.** You can read and write basic Python, including functions, classes, and type hints. The three projects and the final project are Python. You run them with pytest and install them with pip.
- **Basic TypeScript and Node.js.** A few shorter lessons use the Claude Agent SDK in TypeScript. You can read async/await and run npm scripts.

#### Tooling

- **Command line.** You can run commands in a terminal (macOS, Linux, or WSL on Windows).
- **Python 3.11 or newer**, with venv and pip.
- **Git.** You can clone a repo, make a branch, and commit changes.
- **A code editor** such as VS Code.

#### AI concepts

- General experience using an LLM (Claude, ChatGPT, or similar) as a user. You don't need prior experience building with LLMs — that's what this course teaches.
- Basic understanding of APIs (requests, responses, API keys)

---

### Course Resources, Workspaces, and Repositories

#### Course Resources

This course uses two code repositories. Each lesson tells you which one to open.

##### Python projects

The three projects and the final project live here:

https://github.com/udacity/cd15552-Claude-AI-Engineer-Evaluation-and-Observability (opens in a new tab)

This repository holds the mortgage extractor, the insurance pipeline, the supply-chain investigator, and the final project. Every exercise ships a `starter/` folder you fill in and a `solution/` folder to check against. You run the tests with pytest.

##### TypeScript exercises

The shorter Claude Agent SDK lessons use this repository:

https://github.com/udacity/cd14715-claude-code-classroom (opens in a new tab)

This repository holds the structured-outputs and agent-evaluation exercises. You run these with npm.

##### Your API key and the base URL

Your Claude API key comes from Vocareum and starts with `voc-`. It does not call the Anthropic API directly. It calls a Vocareum proxy, so you must set the base URL to `https://claude.vocareum.com`. Set it once with the `ANTHROPIC_BASE_URL` environment variable, or pass `base_url="https://claude.vocareum.com"` when you create the client. The next page shows both ways.

##### Using Claude Code

Claude Code runs only inside the Vocareum workspace. To use it, open the workspace, then git clone the Python repository into it:

```bash
git clone https://github.com/udacity/cd15552-Claude-AI-Engineer-Evaluation-and-Observability
```

In the Vocareum workspace, the API key and base URL are already set for you, so Claude Code and your Python code can call Claude with no extra setup.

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

## LESSON 2: Introduction to Structured Outputs

Welcome to the module on structured outputs. You have seen how large language models can generate amazing, creative, and human-like text. But what happens when your application does not need a story, but instead needs specific, predictable data?

Imagine you are building a customer support tool. A user writes, "My order #ABC-123 hasn't arrived, and I'm pretty upset about it." Your application needs to extract two key pieces of information: the order number (ABC-123) and the customer's sentiment (unhappy). If the model responds with a full paragraph explaining the situation, your code has to somehow find and parse that information. If the model formats it differently next time, your code might break. This is where the power of structured outputs comes in.

### Why You Need Structured Outputs

This module is all about transforming a model from a creative conversationalist into a reliable data-processing engine. Instead of getting back unpredictable free-form text, you can command the model to provide its response in a perfect, consistent format every single time. It's like giving the model a fill-in-the-blanks template that it must follow. This template is often referred to as a schema, which precisely defines the expected structure, data types, and constraints for the output.

This completely changes what you can build. You can create applications that:

- Automatically extract names, dates, and locations from news articles.
- Classify user feedback into neat categories like "bug report," "feature request," or "positive feedback."
- Generate data that can be sent directly to another program or database without any extra cleanup.

By the end of this module, you will be able to control a model's output, ensuring you get predictable and validated data that your applications can depend on.

### Key Terms

- Structured outputs
- Schema

---

### Structured Outputs in Claude Agent SDK

Relying on an AI agent to produce free-form text is unreliable for your applications that need to parse data. A model might express the same information in many different ways, causing your parsing code to fail. Even when you request a specific format like JSON, the output is not guaranteed to be valid or contain all the necessary fields, which can lead to errors in your production system.

#### Video Transcript

You ask an agent to analyze a product review and pull out the key details. It responds with a perfect paragraph for a human, but it's a nightmare for your code. How do you reliably parse that?

Relying on parsing free-form text is brittle. Ask for a score, and you might get "the score is eight," or "eight out of ten," or "8," or even "I rated it highly" — the same meaning, four completely different strings. Your parsing code breaks on every variation.

You think, "I'll just ask for JSON." This works sometimes, but it isn't a guarantee. The model can still give you malformed JSON, miss fields you need, or even invent new ones you weren't expecting. In a demo, a 95% success rate for parsing seems pretty good. But in a production system, a 5% failure rate is a huge problem. That means one in 20 requests could fail, creating real issues for your users.

There is a way to enforce Claude's output format while working with the Claude Agent SDK. It's called structured output. This feature compels the model to generate output that strictly follows a predefined structure you give it. Think of it like a binding contract between your code and the agent. Your code defines the rules in a schema, and the agent is obligated to follow them, making invalid output extremely rare.

That means no regex to extract values, no try/catch blocks around JSON parsing, no null checks for missing fields. All of that defensive code you would normally write just disappears. The schema enforces the shape of your data.

This contract is typically defined using tools like Zod or Pydantic, which translate to JSON Schema under the hood — an industry standard for validating JSON data. You're not just asking for JSON. You are providing the precise architectural plans for the output you expect.

The most basic part of your schema is defining the names of your fields. For each field, you must specify its data type. Is it a string of text, a number, or maybe a boolean? You also control which fields are required and which ones are optional. Required fields are guaranteed to be present in every response — the model must fill them in. Optional fields give the model flexibility when a value doesn't apply, like a discount code that not every order has.

Schemas can also contain nested objects, which is how you model real-world data. A review analysis might have a top-level sentiment field, but also a nested metadata object containing reviewer name, date, and verified purchase. You can nest as deep as your data requires.

Let's walk through a practical example: an agent that analyzes customer reviews. Your goal is to reliably extract key information from unstructured text — sentiment, a star rating, key points, and a summary. To do this, you first define your product review schema. It specifies that sentiment must be one of three choices, and rating is a number 1–5. This schema becomes your single source of truth.

Your agent starts with this: a block of unstructured text from a review. A human can easily read it, but your application just sees a long string of characters. This is your input. After processing it with your schema, the agent produces this. It's not just structured, it's validated. You know the rating is in range, and the sentiment is an allowed value. This is trustworthy data.

This reliability changes how you build applications. You can eliminate entire classes of errors related to parsing and data validation. Your code becomes simpler, more robust, and much easier to maintain.

The most common use case is pulling specific fields from any unstructured text. You can extract key details from emails, legal documents, or support tickets to automate your workflows and save time. You can also use structured outputs to categorize user input. By defining the possible categories in your schema, you force the model to choose one, which makes your classification tasks highly consistent. When your agent needs to talk to another system, the data format has to be perfect. Structured outputs let your agent generate data that can be directly used by other APIs, enabling reliable integrations.

Here's a good way to think about it. A free-form response is like a blank page: creative, but unpredictable. Structured outputs are like a form with required fields — constrained, but you're guaranteed to get the information you need.

What happens if the model still can't produce a valid output? The SDK is built for production. It gives you a specific error, so you can build robust error handling, like trying a simpler prompt or notifying a user.

This is the fundamental shift in thinking. Structured outputs transform an AI from just a creative conversational partner into a reliable, predictable data source that you can build automated systems on top of. This reliability is the bridge between impressive demos and production-grade applications. When data integrity is non-negotiable, structured outputs are a foundational requirement. It's how you move from "look what AI can do" to "look what my application can do, powered by AI."

#### Enforcing structure with schemas

With Structured Outputs, you can force an AI agent's response to conform to a predefined schema. This schema acts as a contract, defining the exact structure, data types, and constraints for the output data.

##### Core components of a schema

- **Fields and data types**: Specifying field names and their types, like string or number.
- **Required and optional fields**: Guaranteeing that essential data is always present.
- **Constraints**: Adding rules, such as a number range for a rating or a list of allowed values for a category.
- **Nested objects**: Modeling complex data by including objects within other objects.

By using a schema, your applications receive predictable, validated data. This eliminates the need for you to write complex parsing logic and error handling, making your code simpler and more robust.

#### Benefits and common applications

The primary benefit of structured outputs is that you can transform the AI from a creative conversationalist into a reliable data source. This is essential for building production-grade applications.

##### Common use cases

- Extracting key details from documents, emails, or user feedback.
- Classifying user input into predefined categories.
- Generating perfectly formatted data for integrations with other APIs and systems.

---

### Module Summary

You have successfully learned how to transform a large language model from a creative text generator into a predictable data source for your applications.

Congratulations on completing this module. You have taken a significant step toward building more robust and reliable AI-powered systems by learning how to enforce structure on model outputs.

With the ability to define and apply schemas—predefined structures that dictate the format, data types, and constraints for model outputs—you can now confidently build applications that extract specific information from unstructured text, like pulling a customer's name and order number from an email. You can also classify user requests into predefined categories, creating smoother workflows for any system that needs to route information.

#### Apply what you have learned

To put this into practice, try creating a simple schema to pull the main subject, sentiment (positive, negative, neutral), and key entities from a recent news article or product review. This small exercise will solidify your understanding of how structured outputs work in a real-world context.

Your ability to get structured, predictable data from an AI agent is a powerful skill. It moves your work from experimentation to production-ready development. Keep this momentum going, and continue to build applications that are not just intelligent, but also dependable.

#### Key Terms

- **Structured outputs**: The practice of forcing a large language model to generate data in a specific, predictable, and validated format.
- **Schema**: A predefined structure that acts as a template or contract, defining the exact fields, data types, and rules for the model's output.

---

## LESSON 3: Implementing Structured Outputs

Welcome to the module on implementing structured outputs. We are ready to move beyond generating free-form text and start getting predictable, usable data from agents.

### Key Terms

- Structured Output
- Schema
- JSON Schema
- Zod

### Why Structured Outputs Matter

When asking an agent to summarize information, the response can be slightly different every time. While large language models are powerful, their creative and unpredictable nature can be a challenge when building reliable applications. Parsing unstructured text is often brittle and can easily break.

This is where structured outputs change the game. Instead of receiving a simple string of text, an agent can be instructed to return its response in a clean, perfectly formatted structure—like a JSON object—every single time.

Imagine building an application to analyze customer product reviews. With structured outputs, a response could look like this:

```
sentiment: positive
rating: 5
summary: "The customer loved the battery life and design."
recommends_purchase: true
```

This data is immediately ready to be used in an application, whether it's to power a dashboard, update a database, or trigger another automated workflow. There is no need to write complex code to guess what the agent meant.

### What to Expect

In this module, we will learn how to define a precise schema, or template, for the data we want back from an agent. Then, we will learn how to enforce that schema, guaranteeing that the agent's response always follows the rules.

By the end of this module, we will be able to transform an agent from a conversational partner into a reliable data processing engine, opening up new possibilities for building robust, intelligent applications.

---

### Demo: Product Review Analyzer

This demo shows how to get reliable, structured data from an agent. When an agent needs to return information in a specific format, like JSON, asking for it in the prompt is not enough. The agent might return text that looks like JSON but has errors, or it might ignore the instruction entirely.

This example builds a product review analyzer that extracts specific details from a review text, such as sentiment, a rating, and key points. By enforcing a strict output structure, the agent's response is always in a predictable and usable format.

#### Video Transcript

Welcome back. Remember in Lesson 5, we parsed Claude's response with regex. That worked, but you can't rely on that in production. You can't hope that an LLM would follow your format exactly just by telling it in the prompt. We need some guarantee.

In the Claude Agent SDK, structured outputs solve this. You define a schema — what the fields you want are, the types they are, and what values are valid — and the API enforces it with high confidence, guaranteeing the response either matches your schema or it retries. No more regex, no more guessing, and no more "please return JSON."

In the demo today, we will explore just that. Let's start with sample-reviews.ts. This is where I have defined some reviews for us: a positive review, a negative review, and a neutral review. We want Claude to help us analyze these reviews. I have a name, some text, and an expectedSentiment. We want Claude to analyze this review and tell us it is positive. But we don't just want it to tell us that it's positive — we want it to follow a certain schema that we will give it now.

Let's go back to our product-review analyzer. This is where we define the schema that we want. We want Claude to tell us what the sentiment is just from the text, a rating from 1–5, keyPoints, a summary, and whether or not we recommend that purchase to the user.

Let's scroll down first. Here you see our agent — a very typical agent that we saw in previous lessons. We have our prompt, and we have our options. Our options only include the model for now, and then we look for the type being success, and then we console.log the message.

Let's see what happens when we run this. To run it, I navigate to the demo folder, and then npm run start. Here, we see the object that is returned to us from Claude. As you can see, the type is result, the subtype is success, which is what we're looking for. There is no error. This is the main part. This is the result. "I'll analyze this product review based on the review text, here is my analysis," and then it returns nice Markdown information of what that review is: a sentiment, a rating, keyPoints, a summary, whether or not we recommend the purchase, and some notes in the end.

As you can see, it followed the schema that we gave it — but not exactly. We didn't want natural language. We wanted JSON. We want something more structured. If we are going to pass it to our downstream applications, anyone consuming our API, or just the rest of our application logic, we want something valid and structured. That's what we will try to do next.

Let me paste the code for that. Here I've added all the code we need to enforce JSON in the agent responses. In the options of the query object, here, we're adding outputFormat. This defines the type — in this case, json_schema — and the schema that we want our product analyzer to follow. We don't want just a result in natural language. We want a result following a very specific schema that we have defined using Zod. In production, you almost always want to use Zod to define your schemas. This is the standard for TypeScript.

Now we just got exactly what we needed, following the schema that we gave Claude: the sentiment, the rating, keyPoints as an array, a summary, and whether or not we recommend the purchase, which is a boolean. Now, as you can see, we can easily pass this object to downstream applications, anyone consuming our API, or the rest of our application logic without worrying about data transformation or whether or not it's valid JSON.

Now here we added outputFormat, like we saw. Now, we don't only check for success, we also check for the structured output field, because remember that result field — it exists, but it's empty. Where we have the result is in structured_output, a new field on the message object. If we console.log just that, we get what you saw in the console some seconds ago. We parse that. This is the power of this thing. We can parse it using our review schema to make sure it is valid JSON, and it matches our schema exactly. Then we return it to the rest of our application logic.

Here in our index, I can tell, for sure, that my response matches what I want. There is a sentiment, a rating, keyPoints, summary, and whether or not we recommend it. That is pretty powerful, because now your agent can return data that can be used without any further transformation from your side.

But what if it fails? It has a max-retries environment variable, and we check for when we exceed that number of retries, and then we return an error: "we could not parse the output using that schema within that number of tries." The subtype here is error_max_structured_output_retries, and that is provided by Claude. The default, I think, is three or five. If it exceeds that, then it returns an error here. You can handle the error however you like.

That's structured outputs in the Claude Agent SDK.

#### Access the workspace

Access the workspace from the Cloud Resources tab and navigate to the lesson-07-structured-outputs/demo folder to find the demo code. If you want to run the code locally, you can also find it on GitHub here (opens in a new tab).

#### How It Works

The process involves defining a data structure, telling the agent to use it, and then validating the output. This approach replaces unreliable methods like manually parsing text with a more robust and type-safe system.

##### Step 1: define the output structure with zod

First, define the exact structure for the agent to return. In this demo, the file product-review-analyzer.ts uses Zod to create a schema called ProductReviewSchema.

This schema specifies that the output must be an object containing:

- **sentiment**: A string that must be one of positive, negative, or neutral.
- **rating**: A number between 1 and 5.
- **keyPoints**: An array of strings with at least one item.
- **summary**: A string with a maximum length of 200 characters.
- **recommendsPurchase**: A boolean value (true or false).

Using Zod provides a clear, single source of truth for the data's shape and rules.

```typescript
export const ProductReviewSchema = z.object({
  sentiment: z
    .enum(["positive", "negative", "neutral"])
    .describe("Overall sentiment of the review"),

  rating: z
    .number()
    .min(1)
    .max(5)
    .describe("Numerical rating from 1-5 stars"),
  // ...and so on
});
```

The `.describe()` method adds human-readable descriptions to each schema field, which can be valuable for documentation, generating API specifications, or improving agent prompt instructions.

##### Step 2: convert the zod schema to a JSON schema

While Zod is great for defining schemas in an application, the agent's API needs the schema in a standard format it understands: JSON Schema. Use the zod-to-json-schema library to perform this conversion.

```typescript
import { zodToJsonSchema } from "zod-to-json-schema";

export const ProductReviewJSONSchema = zodToJsonSchema(ProductReviewSchema, {
  $refStrategy: "root",
});
```

##### Step 3: query the agent with the schema

When calling the query function, include the outputFormat option. Here, specify the type as json_schema and pass the ProductReviewJSONSchema just created. This instructs the agent to return its response in a JSON format that strictly follows the rules of the schema.

```typescript
for await (const message of query({
    prompt,
    options: {
    model,
    // use JSON Schema for structured output
    outputFormat: {
        type: "json_schema",
        schema: ProductReviewJSONSchema,
    },
    },
}))
```

##### Step 4: validate and use the response

When the agent sends back a successful result, the data is found in the message.structured_output field. Because the schema was specified, the data matches the defined structure.

The final step is to use ProductReviewSchema.parse() to validate the output and get a fully-typed TypeScript object. This step provides an additional layer of client-side runtime validation and ensures that the data conforms to the expected types within the application, enhancing robustness. Using parse() also provides type safety, meaning the code editor will know the exact shape of the result object, preventing common errors.

```typescript
if (message.type === 'result') {
    if (message.subtype === 'success' && message.structured_output) {
        // The output is already validated and structured
        return ProductReviewSchema.parse(message.structured_output);
    }
}
```

#### Running the Demo

To run this demo, navigate to the demo directory for this module and follow these steps.

##### Setup

1. **Install dependencies**: From the root of the repository, run `npm install`.
2. **Configure environment**: Copy the example environment file to a new file.

```bash
cp .env.example .env
```

The ANTHROPIC_MODEL is already set in the .env file. The API key and base URL are pre-configured in the lab environment.

##### Execution

1. **Run the script**: From the demo directory, execute the start command.

```bash
npm start
```

2. **Observe the output**: The console will display the structured output from analyzing a sample review, showing the extracted sentiment, rating, and other details. It will also show the results of the type safety checks.

#### Summary

Enforcing structured outputs is critical for building reliable applications with agents. By defining a clear schema with a tool like Zod, the agent's responses become predictable, validated, and type-safe. This eliminates the need for fragile text parsing and makes the agent's output immediately usable in code.

---

### Exercise: Structured Outputs - Meeting Notes Analyzer

In this exercise, you will build a meeting notes analyzer. You will use Zod schemas and the Claude Agent SDK's structured output feature to extract specific information, such as action items, decisions, and participants, from unstructured meeting transcripts. This will help you transform raw text into predictable, validated data.

#### Exercise goal

Your goal is to complete the analyzeMeeting() function in src/meeting-analyzer.ts. This function will take a meeting transcript as a string and return a structured object that conforms to a predefined Zod schema.

Access the workspace from the Cloud Resources tab and navigate to the lesson-07-structured-outputs/exercise/starter folder to find your starter code. If you want to run the code locally, you can also find it on GitHub here (opens in a new tab).

#### Getting started

Before you begin, ensure you have completed the necessary setup steps.

##### Requirements

- Node.js and npm installed.
- Dependencies installed by running npm install from the repository root.
- An .env file created from .env.example in the exercise directory. The ANTHROPIC_MODEL must be set in this file.

##### Starter files

Your work will be focused entirely on one file. The other files are provided for testing and context.

- **src/meeting-analyzer.ts**: This is the file you will modify. It contains TODO comments guiding you through the implementation.
- **src/sample-transcripts.ts**: Contains sample meeting transcripts that will be used to test your function.
- **src/index.ts**: The test runner script that executes your analyzeMeeting() function and prints the output. Do not modify this file.

#### Instructions

Follow the TODO comments in src/meeting-analyzer.ts to complete the exercise. The core tasks involve defining schemas, configuring the SDK, and processing the output.

##### 1. Add descriptions to Zod schemas

The first step is to enhance the predefined Zod schemas. The model needs to understand what kind of information to extract for each field. You will provide this guidance using the .describe() method on each field in the schemas.

- In ActionItemSchema, DecisionSchema, and MeetingAnalysisSchema, append .describe() to each field.
- Write a clear, concise description for each field. For example, for a task field, a good description would be "The task to be completed". These descriptions are critical as they are passed to the model to guide the extraction process.

##### 2. Convert the Zod schema to JSON schema

The Claude Agent SDK requires a standard JSON Schema to enforce structured outputs. The starter code has a placeholder for this conversion.

- Confirm that MeetingAnalysisJSONSchema is correctly created using the zodToJsonSchema() function.
- Ensure the option { $refStrategy: "root" } is used. This option flattens any nested schemas (like ActionItemSchema and DecisionSchema) into a single, complete schema definition.

##### 3. Configure the query for structured output

Next, you will instruct the query() function to use your JSON Schema.

- Inside the query() call, add the outputFormat option.
- Set the type to "json_schema".
- Assign your MeetingAnalysisJSONSchema to the schema property.

##### 4. Validate and return the structured output

Finally, you need to process the response from the model. When you use outputFormat, the model's response will contain a structured_output field.

- Inside the for await loop, check if a message is a successful result.
- If a successful message contains structured_output, use MeetingAnalysisSchema.parse() to validate the data.
- Parsing with Zod ensures the model's output strictly matches your schema definition. If validation is successful, return the parsed object.

#### Run your code

Once you have completed all the TODOs, you can test your implementation.

Run the test script from the exercise directory:

```bash
npm start
```

#### Success criteria

You have successfully completed the exercise if your code runs without errors and meets the following criteria:

- The program analyzes all three sample transcripts successfully.
- The output for each analysis includes date, participants, topic, actionItems, decisions, and a summary.
- Extracted actionItems contain task, assignee, dueDate, and priority.
- Extracted decisions contain decision, rationale, and impact.
- The program does not throw a "Failed to get structured output" error.

---

### Exercise Solution: Structured Outputs - Meeting Notes Analyzer

This solution guide walks you through the "Structured Outputs - Meeting Notes Analyzer" exercise. You will see how to combine Zod schemas with the Claude agent SDK to extract reliable, structured data from unstructured text.

#### Introduction to the exercise

In this exercise, you will build a function that analyzes meeting transcripts. The goal is to automatically extract key information like action items, decisions, and participants into a structured format. This is a common task where language models excel, but ensuring the output is predictable and validated is crucial for building reliable applications. You will use Zod schemas to define the desired output structure and the SDK's outputFormat feature to enforce it.

#### Video Transcript

In the exercise, you were asked to complete the analyzeMeeting function. The analyzeMeeting function takes a transcript and defines a Claude SDK agent to parse that transcript and return structured output.

Now, the structured output that we want to return is of this shape. We need a date, a list of participants (which is just a list of strings), a topic, a list of action items, and a list of decisions. These two are particular in the sense that they are nested schemas. Each of these is an actual schema of its own. This is the ActionItemSchema defined in line 22, and this is the DecisionSchema defined in line 31. This is the main parent schema that we want Claude to follow.

If we scroll down to our agent here, in options, we add outputFormat to ask Claude to follow a specific format. This format should return JSON, and should follow the MeetingAnalysisJSONSchema that we just defined. Then we check for the type result, subtype of success, and whether or not the message has a structured_output field. If it has a structured_output field, we use Zod's parse method to parse that using the MeetingAnalysisSchema and return it to the caller. If for whatever reason we failed to do that, we throw an error.

Let's look at our index file and see what we expect here. Here we call our analyzeMeeting function, passing the sprint planning meeting transcript that is defined in our sample transcripts here. This is our sprint planning meeting, a typical meeting you would find. Then we console.log the output here.

Let's run the project. If I navigate to Lesson 7, exercise, solution, and npm run start, we can see that Claude returned exactly what we asked it to. Just from looking at the transcript here, which is a typical exchange between attendees, it was able to parse through it and get the date, what the topic was, the list of participants, action items — it identified three of them — decisions, just one, and the summary of the meeting.

Here we can see the power of structured output with the Claude Agent SDK. To add structured output to your agent, all you need to do is append an outputFormat here of type json_schema and the schema, and then you check for whether the message object has a structured_output property. If it does, you parse that and return it to your downstream applications.

#### Access the workspace

Access the workspace from the Cloud Resources tab and navigate to the lesson-07-structured-outputs/exercise/solution folder to find the solution code. If you want to run the code locally, you can also find it on GitHub here (opens in a new tab).

#### Solution walkthrough

This walkthrough explains the implementation in the src/meeting-analyzer.ts file. The solution involves defining a clear data structure, converting it for the API, and then prompting the model to fill it.

##### Step 1: Define the data structure with Zod

First, you need to define the exact shape of the data you want to extract. Zod is used for this because it provides a clear way to define complex, nested objects and automatically validate data against them.

The solution defines three schemas:

- **ActionItemSchema**: Describes a single action item with a task, assignee, dueDate, and priority.
- **DecisionSchema**: Describes a single decision with the decision, rationale, and impact.
- **MeetingAnalysisSchema**: This is the main schema that brings everything together. It includes meeting metadata like date and participants, along with arrays of actionItems and decisions.

Notice the use of .describe() in the schemas. These descriptions provide additional context to the model, helping it understand what kind of information to place in each field.

The following code shows the main schema, which combines the meeting metadata with arrays of action items and decisions.

```typescript
export const MeetingAnalysisSchema = z.object({
    date: z.string().describe("Meeting date in ISO format (YYYY-MM-DD)"),
    participants: z.array(z.string()).describe("List of meeting participants"),
    topic: z.string().describe("Main topic or title of the meeting"),
    actionItems: z.array(ActionItemSchema).describe("Action items from meeting"),
    decisions: z.array(DecisionSchema).describe("Decisions made during meeting"),
    nextMeetingDate: z
    .string()
    .optional()
    .describe("Next meeting date if mentioned (ISO format)"),
    summary: z
    .string()
    .max(500)
    .describe("Brief summary of the meeting (max 500 chars)"),
});
```

##### Step 2: Convert the Zod schema to a JSON schema

The Claude agent SDK's outputFormat option requires a standard JSON Schema, not a Zod schema directly. The zod-to-json-schema library makes this conversion simple. This step translates your Zod definition into a format the API can understand and use to structure its response.

```typescript
import { zodToJsonSchema } from "zod-to-json-schema";

// Convert to JSON Schema for API use
export const MeetingAnalysisJSONSchema = zodToJsonSchema(MeetingAnalysisSchema, {
    $refStrategy: "root",
});
```

##### Step 3: Implement the analyzeMeeting function

The core logic resides in the analyzeMeeting function. This function takes a raw transcript and uses the SDK to get a structured analysis.

**Construct the prompt**: The prompt clearly instructs the model to analyze the transcript and extract information corresponding to the fields in your schema. It is important that your instructions in the prompt align with the structure you defined.

**Call the query function**: The query function sends the request to the model. The key part of this call is the options.outputFormat object.

- You set type to "json_schema".
- You pass your converted MeetingAnalysisJSONSchema to the schema property. This tells the model to return its answer as a JSON object that strictly follows your defined structure.

```typescript
    for await (const message of query({
      prompt,
      options: {
        model,
        outputFormat: {
          type: "json_schema",
          schema: MeetingAnalysisJSONSchema,
        },
      },
    })) {
      // ... process the result
    }
```

**Process and validate the result**: The query function streams responses. You need to check for a successful result message that contains the structured_output. Once you receive it, you use MeetingAnalysisSchema.parse() to validate the JSON object. This final check ensures the model's output is not only structured correctly but also contains the right data types, which prevents errors in the rest of your application.

```typescript
    if (message.type === "result" && message.subtype === "success" && message.structured_output) {
      // Validate with Zod for type safety
      return MeetingAnalysisSchema.parse(message.structured_output);
    }
```

#### Running the solution

To test your implementation, you can run the index.ts file. This file imports your analyzeMeeting function and calls it with a sample transcript.

```bash
# From the exercise/solution directory
npm start
```

The output will show the structured data extracted from the sample meeting, demonstrating that the schemas and prompt worked correctly.

---

### Module Summary

Predictable, structured data can be retrieved directly from a language model by defining a clear output schema.

This module covered a critical skill for building reliable applications by creating a product review analyzer and a meeting notes extractor. This is a significant step forward from basic prompts toward building robust, production-ready systems.

By providing a model with a specific schema, unstructured text, like customer reviews or meeting transcripts, can be transformed into clean, validated data for immediate use in applications. This eliminates the need for fragile text parsing and makes code more dependable.

#### Key Terms

- **Structured Output**: Data returned from an agent that conforms to a predefined schema, such as a JSON object, instead of unstructured, free-form text.
- **Schema**: A set of rules or a template that defines the structure and types of data.
- **JSON Schema**: A standard format for describing the structure of JSON data. It's used by APIs to understand the required output format.
- **Zod**: A library used to define a schema, or a set of rules, for the data's structure and types. It helps ensure data is in the correct format.

---

## LESSON 4: Building a Resilient Mortgage Document Extraction System

### Why This Matters at Work

Picture yourself as the senior AI engineer at Meridian Home Lending, a mid-sized mortgage lender that processes roughly 800 loan files a month. Today, underwriters spend about 25 minutes per file re-keying loan applications, appraisals, and paystubs into the loan origination system — and about 7% of those re-keyed values come out wrong. The errors land on exactly the numeric fields that gate credit decisions, so a small typo compounds into a slow approval, or a denied application that should have closed.

The system you build in this lesson takes that work off the underwriters' plates. It hands them a record they can trust: an auditable, consistency-checked record that refuses to invent data and flags anomalies before a person ever sees them.

#### Video Transcript

Hi. Picture a mortgage lender processing around 800 loan files every month. Right now, underwriters spend about 25 minutes per file retyping values from appraisals and paystubs into their system. About 7% of those values come out wrong. These are the numbers that gate the credit decision, so one small typo can slow down an approval or deny a loan that should have closed.

In this project, we build a pipeline that reads these documents and hands back a structured, checked record the team can actually trust.

Let me show you two runs side by side. First, let me run it on an appraisal document. Now, this document writes the living area as "about 2,400 square feet," and the pipeline turns that into a clean integer: 2400. But notice everything it could not find. For instance, the date of birth, the phone number — it leaves as null. It does not guess, and it does not make up anything.

Now, let me run on a paystub whose numbers do not add up. This still extracts the record, but look at the validation part. The income line items add up to about $9,600, but the stated total says $10,800. The pipeline flags it and points at the exact field with the math error. An underwriter sees that problem before it even reaches a credit decision.

You build all of this across four exercises: a resilient schema that never fabricates a field; a two-pass pipeline that first classifies the document and then extracts it; a carefully written extractor prompt; and the math validator you just watched catch that mismatch. The whole thing is covered by 25 tests that run completely offline.

By the end, this pipeline is yours, and the same shape carries over to insurance claims, invoices, or any document you need to turn into trusted data. Let's get started.

### In this lesson, you'll learn how to:

- Design a resilient extraction schema that refuses to fabricate
- Orchestrate a two-pass classify-then-extract pipeline with forced and any tool choice
- Write an extractor system prompt that constrains the model's behavior on silent and ambiguous fields
- Validate mathematical consistency between what the document states and what its line items add up to
- Decide when each of these patterns is the right tool for the job

By the end of this lesson, you'll be able to build a structured-extraction pipeline on the Claude API.

### See the Finished Project in Action

The short video below walks through two extraction runs side by side. The first runs against an appraisal whose gross living area is written as "about 2,400 sq ft" and produces a structured record with 2400 as an integer. The second runs against a paystub whose line items don't add up to the stated total. It produces a structured record plus a discrepancy flag pointing at the exact field with the math error. The pipeline never silently fixes or fabricates a value, and it flags anomalies before they reach an underwriter.

### What You'll Build

A Python package called mortgage_extractor with a command-line entry point, mortgage-extract. You point it at the text of a mortgage document and it prints a typed JSON record plus a validation report. The record refuses to invent fields the document never stated, normalizes informal numerics ("about 2,400 sq ft") into typed values (2400), and flags arithmetic discrepancies between line items and stated totals instead of silently smoothing them over.

### How the Lesson Unfolds

You build the pipeline across four exercises. Each one picks up where the previous left off, and each leaves the project runnable with its tests passing.

| Part | What you add |
|------|--------------|
| 1. Resilient Schema | The JSON Schema and tool definitions: nullable unions, enum + "other" + *_detail, and per-document-type required lists. |
| 2. Two-Pass Tool Choice | The Pipeline class: a forced classify pass, an any-mode extract pass, and the tool_use parser. |
| 3. Extractor Prompt | The production prompt: a verbatim null rule, four contrastive few-shot examples, and one shared NORMALIZATION_RULES constant. |
| 4. Math-Consistency Validation | The validator: a calculated vs stated cross-check with a tolerance, and the None-not-0.0 invariant that keeps real bugs visible. |

By the end of Part 4, the whole pipeline runs end-to-end.

### Resources

- Starter code: 01-design-resilient-extraction-schema/starter/
- Anthropic Messages API tool use (opens in a new tab)
- JSON Schema draft-2020-12 reference (opens in a new tab)
- Anthropic cookbook: extracting structured JSON

---

### Designing a Schema That Refuses to Fabricate

#### Developing Your Intuition About Resilient Schemas

Imagine you hand the model a business card and a JSON Schema, and your schema lists phone as a required field. The card has no phone number on it. What does the model do? It invents one. Not because it's broken — because you told it the field was required, and it's doing its best to honor the contract you wrote.

Every field you mark required is a license to fabricate when the document is silent. A schema isn't just a description of the output format. It's a set of instructions about how to behave when the document doesn't fit the format cleanly. Get those instructions right and the model tells you the truth — including the truth "this wasn't stated." Get them wrong and it fills in the blanks for you, confidently, on exactly the fields you most need to trust.

In the demo below, you'll watch a schema get built around a real document, with each design choice narrated as it happens. Keep one question in mind: for each field, what should happen when the document just doesn't say?

#### The Three Idioms, and the Absence Each One Handles

The demo uses exactly three idioms. There are three because "the field isn't here" can mean three different things.

- **Plain optional** — "the document may not carry this at all." Leave the field out of required and give it a plain type. The model is free to emit it or omit it; consumers handle absence.
- **Nullable union** — "the field is here, but its value can be unstated." Use `type: ["string", "null"]`. Omitting the key means the section wasn't there; writing null means it was there and empty. Different facts, different downstream handling.
- **Enum + "other" + detail** — "the value space will grow over time." Use `enum: [..., "other"]` paired with a sibling `*_detail` string. When the model meets a value outside the list, it emits "other" and writes the real value into the detail field — no redeploy required.

The rule that ties them together: required is a contract you're enforcing, and every entry in it is a license to fabricate when the document is silent. Reach for it deliberately, never as a default.

#### Code Reference

The full schema built in the demo:

```python
def business_card_schema():
    return {
        "type": "object",
        "properties": {
            "name": {"type": "string"},
            "company": {"type": ["string", "null"]},
            "email": {"type": ["string", "null"]},
            "phone": {"type": ["string", "null"]},
            "job_title": {
                "type": "string",
                "enum": ["engineer", "designer", "manager", "other"],
            },
            "job_title_detail": {"type": ["string", "null"]},
        },
        "required": ["name"],
    }
```

The mortgage project applies these same three idioms across four sub-objects (borrower, property, loan, income) and serves three document types from one canonical schema. You'll write it in the exercise.

#### Related Resources

- JSON Schema draft-2020-12: type union (opens in a new tab)
- Anthropic cookbook: extracting structured JSON

---

### Exercise: Design the Resilient Extraction Schema

Picking up from the project preview: the starter scaffold gives you the typed result objects, the recording client, the fixture documents, and an empty mortgage_extractor/schema.py and tools.py. This is where you make the design decisions the whole rest of the pipeline depends on.

#### What You're Learning Here

You're designing a JSON Schema that refuses to fabricate. Recall the mental model from the demo: three different kinds of "field absent" each need their own idiom.

- A field that may not appear in the JSON at all stays out of required and uses a plain type.
- A field that appears but whose value can be unknown uses the nullable union `type: ["<base>", "null"]`.
- A categorical field whose value space grows over time uses `enum: [..., "other"]` paired with a sibling `*_detail` string.

Ground it in one concrete document: the appraisal in fixtures/documents/appraisal_informal_sqft.txt. It carries a full property section but no income section, and it lists property_type: Single Family (which is in the enum) where another appraisal might say Earth-Sheltered (which isn't). Your schema has to handle both without making the model invent an income section or pretend "earth-sheltered" is "single family."

Heads up — nullable and enum + "other" are not interchangeable. An enum without a nullable variant forces the model to choose between fabricating and emitting "other" when the document is silent. For fields that can be both silent and have a growing value space (like occupancy_type), reach for both idioms together.

#### Now Apply It to the Schema and Tool Definitions

You're the senior AI engineer at the mortgage lender, and your job in this exercise is to write the JSON Schema every downstream extractor will share. The schema decides what counts as "the document said so" and what counts as "the document was silent." Get it wrong and the model fabricates fields underwriting will trust.

#### What You'll Build

Two files in the mortgage_extractor/ package: schema.py (the canonical JSON Schema plus a nullable-fields walker) and tools.py (the four Anthropic tool definitions plus the per-document-type required-sections helper).

#### Requirements

- tools.extract_mortgage_data() returns a ToolDefinition whose input_schema is an object with a non-empty properties map.
- The schema marks borrower.full_name, property.address, and loan.amount as required in their sub-objects. Optional fields like borrower.coborrower_name and property.year_built live in properties but not in required.
- At least one categorical field uses enum: [..., "other"] paired with a sibling *_detail string field.
- At least three frequently-absent fields use the nullable union idiom. The test asserts that borrower.coborrower_name, property.hoa_dues_monthly, and income.bonus_ytd are all nullable.
- schema.list_nullable_fields(schema) returns the dotted paths of every nullable leaf (e.g., "income.bonus_ytd").
- tools.doc_type_extractor(doc_type) narrows the top-level required per document type: loan applications require borrower, property, loan; appraisals require property; income verifications require borrower, income. OTHER raises ValueError.

#### Resources

- Starter code: 01-design-resilient-extraction-schema/starter/
- JSON Schema draft-2020-12 type-union spec (opens in a new tab)
- Anthropic Messages API tool use (opens in a new tab)

#### Verify

```bash
.venv/bin/pytest tests/test_us01_schema.py -v
```

You're done when all five tests pass.

#### Troubleshooting

- **AssertionError: 'other' not in property_type enum.** Your PROPERTY_TYPES list is missing the "other" sentinel. Every enum the schema uses must end with "other" so the model has a legal escape hatch.
- **AssertionError: expected 'income.bonus_ytd' in nullable_paths.** Either your income.bonus_ytd uses type: "number" instead of type: ["number", "null"], or your list_nullable_fields walker isn't recursing into the income sub-object. The first is a schema fix; the second is a walker fix.
- **KeyError: 'amount' during AC-01-02.** loan.required is missing "amount". Required is set at the sub-object level, not the top level.

#### Stretch Challenges (Optional)

- Add a fourth document type (e.g., TITLE_REPORT) and a matching extract_title_report tool, narrowing _required_sections_for accordingly.
- Extend list_nullable_fields to also return each field's expected type alongside the dotted path, so downstream tooling could drive UI form widgets from it.

---

### Solution: Design the Resilient Extraction Schema

#### Video Transcript

In this video, we designed the schema — the contract that every extraction in this project has to follow. The one rule that drives the whole design is this: the schema must let the model say "the document did not state this" without forcing it to make something up. Because a fabricated value on a mortgage can deny someone a loan.

It all starts in the schema.py file, so let's begin with the categories. First, the categorical value lists, and notice each one ends in "other." Let me add them. The trailing "other" across these lists is the model's escape hatch. When a document names a category that is not in our list, the model emits "other" instead of being forced to pick a wrong one. And adding a new property type next quarter becomes a data change, not a redeploy.

Now, the schema itself, in the mortgage_data_schema function. This is a big block, so let me paste it in and then walk the three ideas that matter.

The first idea is the nullable field. A type of `["string", "null"]` means the model can return null when the document is silent. That is different from zero or an empty string. "Silent" and "said zero" are two different facts.

The second idea is the enum plus "other" plus a detail field. If the property type is something our enum does not list, the model picks "other" and writes the real value into property_type_detail. Nothing gets lost, and nothing gets forced.

The third idea is right here at the bottom: the required list. Notice income is not in it, because every field you mark required is a license to fabricate when the document does not carry it. An appraisal has no income section, so we must not force one.

One small helper to round out the file: the list_nullable_fields function, which walks the schema and returns every nullable field by name. Here it is. The list_nullable_fields function just delegates to a small recursive helper. That helper is not in the starter, so let me add it right below. The walk function steps through the schema property by property. Whenever a field type includes null, it records the dotted path, and it recurses into nested objects as it goes. That gives downstream code a clean list of which fields are allowed to be empty — for forms, audits, and documentation.

Now, let's open the tools.py file. A tool to the API is just a name, a description, and that schema. Let's build them up one at a time.

First, we will add two description strings the tools will point to. These are not in the starter, so let me add them here at the top, under the imports. Both of these carry the null rule right into the tool's own description, so the instruction travels with the tool.

Now the canonical extractor, within the extract_mortgage_data function. Let me fill this in. It is just a name, our description, and the schema we built a moment ago.

Next, we have the classifier, in the classify_document function. Let me add this in. This one carries its own small schema: the document type from a fixed list, and one sentence of reason for the choice.

Here we have an interesting one, the doc_type_extractor function. Let me add this. This takes the shared schema and narrows the required list for each document type. An appraisal only requires the property section. An income document only requires borrower and income. So the model is never forced to fabricate a loan amount on a document that has no loan.

Now the escape hatch. If a document is too damaged or off-topic to read, the model calls this instead of guessing.

The last piece is the _required_sections_for helper that doc_type_extractor just leans on. Let me add it. This is the table that decides which section each document type must carry. And notice, it refuses the OTHER type outright, because we should never try to extract a document we could not even classify.

This is done. Let's go ahead and test this. These tests run offline, so let me run them. All five tests have passed. They confirm the nullable fields are unions, the enums carry the "other" exit, and each document type requires only the sections it really has.

Let's step back. We designed a schema that lets the model be honest. It can say "not stated" with null. It can say something new with "other." And it is never required to invent a section the document does not have.

Next, we drive the schema through a two-pass pipeline that first classifies the document and then extracts it.

#### Key Takeaways

- **Three idioms, three kinds of absence.** Plain optional for "may not appear," nullable union for "appears but can be empty," enum + "other" + detail for "value space grows over time."
- **required is a contract, not a wish list.** Every entry licenses fabrication when the document is silent. Keep the shared required list to what every supported document type carries, and narrow it per document type with doc_type_extractor.
- **The schema is reusable introspection.** A small recursive walker over properties gives you every nullable path for free — useful for UI generation, audit logging, and documentation.

#### Step-by-Step Solution

##### Step 1: Categorical enum constants

Three constants, each ending with "other". The trailing sentinel is what gives the model a legal exit when the document names a category outside the schema's value space.

```python
PROPERTY_TYPES = ["single_family", "condo", "townhouse", "multi_family_2_4_unit",
                  "manufactured", "planned_unit_development", "other"]
OCCUPANCY_TYPES = ["primary_residence", "second_home", "investment", "other"]
LOAN_PURPOSES = ["purchase", "refinance_rate_term", "refinance_cash_out", "other"]
```

##### Step 2: mortgage_data_schema() applies the three idioms per field

Top-level required lists what every supported document type carries: borrower, property, loan. income is intentionally absent; only income-verification documents carry it. Each sub-object has its own required list and its own mix of plain, nullable, and enum-with-detail fields.

```python
"borrower": {
    "properties": {
        "full_name": {"type": "string"},
        "coborrower_name": {"type": ["string", "null"]},     # nullable: often absent
        "ssn_last4": {"type": ["string", "null"]},
        # ...
    },
    "required": ["full_name"],
},
"property": {
    "properties": {
        "address": {"type": "string"},
        "property_type": {"type": "string", "enum": PROPERTY_TYPES},  # enum
        "property_type_detail": {"type": ["string", "null"]},         # detail spillover
        "occupancy_type": {"type": ["string", "null"], "enum": [*OCCUPANCY_TYPES, None]},  # nullable + enum
        "year_built": {"type": ["integer", "null"]},
        # ...
    },
    "required": ["address", "property_type"],
},
```

##### Step 3: list_nullable_fields() is schema introspection

A recursive walker that returns the dotted path of every leaf whose type list contains "null".

```python
def list_nullable_fields(schema):
    paths = []
    _walk(schema, prefix="", out=paths)
    return paths

def _walk(node, prefix, out):
    properties = node.get("properties")
    if not isinstance(properties, dict):
        return
    for name, value in properties.items():
        path = f"{prefix}.{name}" if prefix else name
        type_field = value.get("type")
        if isinstance(type_field, list) and "null" in type_field:
            out.append(path)
            continue
        if value.get("type") == "object":
            _walk(value, prefix=path, out=out)
```

##### Step 4: Tool definitions wrap the schema for the API

Four tool definitions: the canonical extractor, the per-document-type extractor, the classifier, and the flag_for_review escape hatch.

```python
def extract_mortgage_data():
    return {
        "name": "extract_mortgage_data",
        "description": _EXTRACT_DESCRIPTION,  # null + "other" + detail rules
        "input_schema": mortgage_data_schema(),
    }

def doc_type_extractor(doc_type):
    schema = mortgage_data_schema()
    schema["required"] = _required_sections_for(doc_type)  # narrow per type
    return {
        "name": f"extract_{doc_type.value}",
        "description": (f"Extract structured mortgage data from a {doc_type.value} "
                        "document. Use null for any field not explicitly stated. ..."),
        "input_schema": schema,
    }
```

#### Why This Transfers

The schema you wrote is the contract every downstream extractor respects. Nullable unions let the model say "the document didn't state this" without breaking the schema. enum + "other" + *_detail absorbs categories the schema doesn't know yet, so adding a new property type next quarter is a data change, not a deployment. Per-document-type required lists keep required honest. This design fits any extraction task where "the document was silent" and "the document said zero" are different facts.

#### Common Mistakes to Avoid (Optional)

**Marking every section required so the model "can't omit anything."** It's tempting to put ["borrower", "property", "loan", "income"] in the top-level required so the output is always complete. In practice the model then fabricates loan.amount = 0 on income-verification documents that don't state a loan at all — the exact behavior the project is meant to prevent. Use per-document-type required lists instead. Every entry in required is a license to fabricate when the document is silent.

---

### Forced and Any Tool Choice for a Two-Pass Pipeline

#### Developing Your Intuition About Tool Choice

When you ask the model to do something with a tool available, who decides whether the tool gets called — you, or the model? The answer depends on a single parameter, tool_choice. Getting it wrong is one of the most common reasons an extraction pipeline returns free text when you expected structured data.

Think of it like the difference between asking a colleague to use the official form ("here's the form if you want it") and requiring it ("fill out this exact form, nothing else"). A pipeline that has to produce a routing decision can't afford "if you want it." It needs the form, every time, no exceptions.

In the demo below, you'll watch the same prompt run against three tool_choice configurations and see exactly what comes back each time. By the end you'll know why a two-pass design forces the tool on the first call and uses "any" on the second — and why "any" does nothing useful until you've registered a second tool.

#### The Three Modes, and Where Each Belongs

- **tool_choice="auto" — the model decides.** It may call the tool or answer in plain text. Fine for chat; wrong for a pipeline step that must produce structured output.
- **tool_choice={"type":"tool","name":...} — forced.** The model must call that exact tool. This is the right mode for pass 1, where the only acceptable output is a routing decision.
- **tool_choice={"type":"any"} — must call some tool, model picks which.** Only meaningful with two or more tools registered. This is the right mode for pass 2, where the model extracts via the doc-type tool or bails via flag_for_review.

One gotcha: "any" with one tool is identical to forced. Registering "any" feels like a softer choice, but until you add the second tool there's no choice to make. The flag_for_review escape hatch is what makes "any" load-bearing.

Parse the tool_use block, never the assistant text. The structured output lives in the tool call.

#### Code Reference

The pattern the demo uses, condensed:

```python
# Pass 1: forced
response = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=1024,
    system=classifier_prompt,
    tools=[classify_document_tool],
    tool_choice={"type": "tool", "name": "classify_document"},
    messages=[{"role": "user", "content": document_text}],
)

# Pass 2: any, with an escape hatch
response = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=1024,
    system=extractor_prompt,
    tools=[extract_paystub_tool, flag_for_review_tool],  # <- two tools
    tool_choice={"type": "any"},
    messages=[{"role": "user", "content": document_text}],
)

# Read the tool_use block
for block in response.content:
    if isinstance(block, ToolUseBlock):
        result = block.input  # the structured output
        break
```

The code above shows the raw SDK call so the two passes are easy to read. In the package you do not call client.messages.create directly. You call self.client.call(...) with the same arguments. self.client is a RecordingClient. It saves each request and response to disk and replays them, so the tests run offline with no API key. The arguments (model, tools, tool_choice, messages) are identical either way.

You'll wire this into Pipeline.classify_document and Pipeline.extract in the exercise.

#### Related Resources

- Anthropic docs: tool_choice modes (opens in a new tab)
- Anthropic cookbook: extracting structured JSON

---

### Exercise: Orchestrate Two-Pass Tool Choice

Picking up from Part 1: you have a resilient schema and a set of typed tool definitions. The pipeline still needs the orchestration that actually calls those tools — one forced call to route the document, one tool_choice="any" call to extract.

#### What You're Learning Here

The skill here is wiring up the two tool_choice modes that turn a single document's text into a typed Python object. The mental model from the demo, restated for the build:

- Forced tool_choice={"type":"tool","name":...} is for steps that must produce a routing decision and never text.
- tool_choice={"type":"any"} is for steps that must produce some structured tool call but can choose which one — only meaningful with at least two tools registered.
- Parse the tool_use block, never the assistant text.

Ground it in one concrete document: the loan application in LOAN_APP_TEXT (in tests/test_us02_pipeline.py). It needs to be classified as LOAN_APPLICATION, then routed to extract_loan_application, which the model picks over flag_for_review because the document is clean. Two API calls, one typed MortgageExtraction at the end.

Heads up — "any" with one tool collapses to forced. Registering tool_choice={"type":"any"} with only one tool behaves exactly like forcing that tool. The flag_for_review escape hatch is what makes "any" load-bearing in pass 2. Without it, you've written extra code for no functional difference.

#### Now Apply It to the Pipeline Class

You finished Part 1 with the schema and tool definitions. Now you build the Pipeline class that uses them: one forced classify call, one any-mode extract call, and a clean typed return.

#### What You'll Build

The mortgage_extractor/pipeline.py module: a Pipeline class with three methods (run, classify_document, extract) and a _single_tool_use_block helper that pulls structured output out of an Anthropic Message response.

#### Requirements

- Pipeline.classify_document(document_text) calls the API with tool_choice={"type": "tool", "name": "classify_document"} and returns a Classification(document_type, reason).
- Pipeline.extract(document_text, doc_type) calls the API with tool_choice={"type": "any"} against the doc-type extractor and flag_for_review. Returns a MortgageExtraction. Raises FlaggedForReviewError when the model calls the escape hatch. Raises ExtractionError when the model calls any other tool, or returns no tool call at all.
- Pipeline.run(document_text) chains classify, then extract. Raises UnsupportedDocumentTypeError with the classifier's reason when the type is OTHER.
- Pipeline.extract() has a defensive guard at the top: if doc_type is DocumentType.OTHER, raise UnsupportedDocumentTypeError immediately.
- _single_tool_use_block(response) filters response.content for ToolUseBlock instances and returns the first match. When expected_name is passed, it narrows the filter.
- Default model is claude-haiku-4-5-20251001; the model is configurable via the Pipeline constructor.

#### Resources

- Starter code: 02-orchestrate-two-pass-tool-choice/starter/
- Anthropic Messages API tool use, tool_choice modes (opens in a new tab)
- Anthropic cookbook: extracting structured JSON (opens in a new tab)

#### Verify

```bash
.venv/bin/pytest tests/test_us01_schema.py tests/test_us02_pipeline.py -v
mortgage-extract fixtures/documents/appraisal_informal_sqft.txt
```

You're done when both test files pass and the CLI prints a structured JSON payload.

#### Troubleshooting

- **ExtractionError: Response contained no tool_use block.** Most often tool_choice was set to "auto" instead of "any" (or omitted), and the model returned a TextBlock. Re-check the tool_choice argument in your extract() call.
- **AC-02-02 fails with "expected ≥2 tools, got 1".** You only registered the doc-type extractor in extract(). tool_choice="any" is only meaningful with at least two tools; add flag_for_review().
- **UnsupportedDocumentTypeError not raised when extracting with OTHER.** The defensive guard at the top of extract() is missing or in the wrong place. It must run before the API call, not after.

#### Stretch Challenges (Optional)

- Add a third pass that calls a summarize_extraction tool to produce a one-paragraph summary of the record. Use tool_choice="auto" deliberately and notice how it differs from the other two passes.
- Add latency and token-count instrumentation that records each call's wall-clock time and token counts, surfaced in a Pipeline.last_run_stats property.

---

### Solution: Orchestrate Two-Pass Tool Choice

#### Video Transcript

In the last exercise, we built the schema and the tools. Now we wire them into a two-pass pipeline. First pass, we force the model to classify the document. Second pass, we hand it the matching extractor and let it pull the data. The reason for two passes is simple: a different document type needs a different required list, so we have to know what it is before we extract.

It all lives in the pipeline.py file. Let's start with the classifier here. The classify_document method makes the model commit to one document type. Let me add it. This line is what makes pass one reliable. By naming the tool in tool_choice, we force the call. The model has no path to free text. It must return a classify_document tool call, which we then parse and validate into a typed Classification.

Now, the second pass: the extract method. Here we want the data, but we also want a clean way out if the document cannot be read. Let me add it. Here we offer two tools — the document-type extractor and a flag_for_review escape hatch — and we set tool_choice to "any." Now, "any" is the important word. It guarantees the model calls one of the tools. If we use "auto" instead, the model could answer with plain conversational text, and our parser would have nothing to read.

Notice the guard right here at the top. If somebody calls extract directly with the OTHER type, we raise a clear error. The run method short-circuits this case too, but a second entry point needs its own seat belt. If the model reaches for flag_for_review, we raise with its stated reason. Otherwise, we parse and validate into a MortgageExtraction.

Now let's look at the run method. This chains the two passes together. Let me add it. We classify first, and if the type comes back as OTHER, we stop right here, and we carry the classifier's own reason into the error. A downstream consumer sees exactly why the document was turned away, in the model's words. Otherwise, we extract with the type we just found.

The last piece is the small parser both passes lean on: the _single_tool_use_block function. Let me add it. This is the load-bearing idea of the whole module. The structured data lives in the tool_use block, never in the assistant's text. We walk the response content, keep only the tool_use blocks, and read the input of the first one. When we pass an expected name for the forced classify pass, we also confirm we got the tool we actually asked for.

Let's now run the tests. These use recorded responses, so they are fully offline. Eleven tests have passed on top of the schema tests. These confirm the forced classify, the "any" extraction, the escape hatch, and the tool-use parsing.

Let's step back. We built a two-pass pipeline that forces a classification, then drives a doc-type extractor with a guaranteed tool call and a clean escape hatch. And every typed value came out of a tool_use block, not loose text.

Next, we write the system prompt that tells the extractor exactly how to read these documents without making things up.

#### Key Takeaways

- **Forced pass 1, any pass 2.** Forcing the classifier makes routing reliable; "any" against the extractor plus flag_for_review makes extraction reliable and gives the model a clean way to bail.
- **Two short-circuits, one per entry point.** Guard OTHER in both run() and extract(), because callers can invoke extract() directly.
- **The parse is the pipeline.** _single_tool_use_block is the line that turns an API response into typed data. Read the tool-use block; ignore the text.

#### Step-by-Step Solution

##### Step 1: Pipeline.classify_document is the forced first pass

```python
def classify_document(self, document_text):
    classifier = classify_document()  # from tools.py
    response = self.client.call(
        model=self.model,
        max_tokens=self.max_tokens,
        system=prompts.classifier_system_prompt(),
        tools=[classifier],
        tool_choice={"type": "tool", "name": classifier["name"]},
        messages=[{"role": "user", "content": document_text}],
    )
    block = _single_tool_use_block(response, expected_name=classifier["name"])
    return Classification.model_validate(block.input)
```

##### Step 2: Pipeline.extract is any with an escape hatch

```python
def extract(self, document_text, doc_type):
    if doc_type is DocumentType.OTHER:
        raise UnsupportedDocumentTypeError(
            "extract() called with DocumentType.OTHER; classifier should "
            "have short-circuited earlier."
        )

    tools = [doc_type_extractor(doc_type), flag_for_review()]
    response = self.client.call(
        model=self.model,
        max_tokens=self.max_tokens,
        system=prompts.extractor_system_prompt(doc_type),
        tools=tools,
        tool_choice={"type": "any"},
        messages=[{"role": "user", "content": document_text}],
    )
    block = _single_tool_use_block(response)

    if block.name == "flag_for_review":
        reason = str(block.input.get("reason", "")) if isinstance(block.input, dict) else ""
        raise FlaggedForReviewError(reason)

    expected_extractor = doc_type_extractor(doc_type)["name"]
    if block.name != expected_extractor:
        raise ExtractionError(f"Unexpected tool call: {block.name!r}")

    return MortgageExtraction.model_validate(block.input)
```

##### Step 3: Pipeline.run chains classify, then extract

```python
def run(self, document_text):
    classification = self.classify_document(document_text)
    if classification.document_type is DocumentType.OTHER:
        raise UnsupportedDocumentTypeError(classification.reason)
    return self.extract(document_text, classification.document_type)
```

The classifier's reason carries forward into the error so downstream queues and logs have the model's stated reason for the rejection.

##### Step 4: _single_tool_use_block extracts the typed payload

```python
def _single_tool_use_block(response, *, expected_name=None):
    tool_uses = [b for b in response.content if isinstance(b, ToolUseBlock)]
    if not tool_uses:
        raise ExtractionError(f"Response contained no tool_use block; got "
                              f"{[type(b).__name__ for b in response.content]!r}")
    if expected_name is not None:
        named = [b for b in tool_uses if b.name == expected_name]
        if not named:
            raise ExtractionError(f"Expected tool_use for {expected_name!r}, got "
                                  f"{[b.name for b in tool_uses]!r}")
        return named[0]
    return tool_uses[0]
```

The expected-name path is for pass 1 (forced); the wildcard path is for pass 2 (any). Error messages name the actual block types received so the caller can diagnose schema or routing problems.

#### Why This Transfers

The pipeline you wrote is a production version of the cookbook's two-pass classify-then-extract pattern. This orchestration fits any pipeline that routes an input to one of several typed extractors with a fallback path for cases it can't handle.

#### Common Mistakes to Avoid (Optional)

**Treating extract() as a private helper and guarding only run().** It's tempting to assume the classifier always short-circuits OTHER before extract() runs. But callers who skip run() and invoke extract() directly — testing flows, batch processors, retry loops — need the defensive guard at the top of extract() too. Without it they get a confusing "unexpected tool call" error when the model picks flag_for_review, instead of the proper UnsupportedDocumentTypeError. Two short-circuits, one for each entry point.

---

### Contrastive Few-Shot Prompts With Inline Reasoning

#### Developing Your Intuition About Prompt Leverage

The schema told the model what structure the output must take. But the schema can't tell the model how to behave when a document doesn't fit the structure cleanly — when a field is silent, when a number is written informally, when the arithmetic doesn't add up. That behavior comes from the system prompt, and a system prompt has three layers of leverage on the model:

- **Rules** tell it what to do.
- **Examples** show it how the rules apply.
- **Reasoning inside the examples** teaches it why a rule fires when it does.

Drop any one layer and the model starts improvising at the edges — and the edges are exactly where extraction goes wrong. In the demo below, you'll watch a single prompt evolve through three drafts on the same task, and see why only the third one — explicit rules plus contrastive examples with visible reasoning — actually stops the model from fabricating.

#### Why the Third Draft Works

The three drafts map cleanly onto the three layers of leverage.

- **Draft 1 (vague)** had no rules, so the model improvised — bonus: 0 on a silent field.
- **Draft 2 (explicit criteria)** added rules, led by the verbatim null rule. It fixed the silent-field case but still mishandled an informal numeric because no example showed normalization in action.
- **Draft 3 (criteria + contrastive examples with `<reasoning>`)** added the missing layers. Four examples — clean, missing, informal, mismatch — each carrying an inline `<reasoning>` block that makes the why visible. The model matches not on how the document looks but on the decision behind each output.

Two things do the heaviest lifting:

- The **verbatim null rule** is the single biggest piece of leverage against fabrication. Every other rule says which-bucket-when; this one prevents the bucket-stuffing reflex that vague prompts induce.
- **`<reasoning>` is the part that teaches.** Examples without it teach the format; examples with it teach the rule. The model only emits the `<output>`, but it attends to the reasoning while generating.

#### Code Reference

The demo's third-draft prompt, abbreviated:

```python
SYSTEM = """\
You are an extraction agent. Call extract_paystub exactly once.

Categorical criteria:
1. Return null for any field not explicitly stated in the document. Do not infer, default, or fabricate.
2. Distinguish base income from bonus, commission, and overtime by the document's exact wording.
3. Numeric fields receive numbers, not strings.

Normalization rules:
- Square footage: emit an INTEGER (e.g., "about 2,400 sq ft" -> 2400).
- Currency amounts: strip "$" and commas; emit a NUMBER (e.g., "$5,200" -> 5200.0).

<example name="clean">
<input>Base monthly: $4,800. Bonus: $400.</input>
<reasoning>Both components stated. Sum equals stated total $5,200, validator will mark consistent.</reasoning>
<output>{"base_monthly": 4800.0, "bonus_monthly": 400.0, "stated_total": 5200.0}</output>
</example>

<example name="missing-bonus">
<input>Base monthly: $3,500. No mention of bonus, commission, or overtime.</input>
<reasoning>bonus is null because the document didn't state a value. Returning 0 would imply zero earned, not zero reported — different facts.</reasoning>
<output>{"base_monthly": 3500.0, "bonus_monthly": null, "stated_total": null}</output>
</example>
"""
```

The mortgage project's prompt extends this to four contrastive examples. You'll write it in the exercise.

#### Related Resources

- Anthropic docs: multishot prompting (opens in a new tab)
- Anthropic docs: use XML tags

---

### Exercise: Write the Extractor System Prompt

Picking up from Part 2: your pipeline runs end-to-end against the cached fixtures, but the prompt layer is doing the bare minimum. The model still fabricates fields the document never stated, still echoes "about 2,400 sq ft" as a string, and still silently corrects arithmetic it should be surfacing. This is where you build the prompt that actually constrains the model's behavior to what underwriting needs.

#### What You're Learning Here

The skill here is layering three kinds of pressure onto an extractor prompt. The mental model from the demo: the schema says what structure the output takes; the prompt says how to behave when the document doesn't fit cleanly. Three layers stack to handle that:

- Explicit numbered categorical criteria, with the verbatim null-handling rule first, tell the model what to do at each decision point.
- Four contrastive few-shot examples, each with an inline `<reasoning>` block, show the model what kind of decision belongs at each point.
- A single NORMALIZATION_RULES constant, interpolated into every extractor prompt, locks in the same answer to "what does 6.5% mean as a value" everywhere.

Ground it in one document: the missing-bonus paystub in fixtures/documents/income_missing_bonus.txt. Without the verbatim null rule, the model writes bonus_monthly: 0 because the schema asks for a number and "zero earned" is a plausible default. With it, the model writes bonus_monthly: null. Two valid-looking outputs; one of them is wrong.

#### Now Apply It to the Extractor Prompt

You finished Part 2 with a pipeline that works against simple prompts. Now you write the production prompt that handles the cases the simple version can't.

#### What You'll Build

The full mortgage_extractor/prompts.py module: NORMALIZATION_RULES, _CATEGORICAL_CRITERIA, _FEW_SHOT_EXAMPLES, and the prompt-assembly functions extractor_system_prompt and income_verification_system_prompt.

#### Requirements

- NORMALIZATION_RULES is a single string referenced from both extractor_system_prompt and income_verification_system_prompt. It names at minimum the three rules (square footage as integer, currency strip and float, percentage as decimal) with examples ("2,400" -> 2400, "6.5%" -> 0.065).
- _CATEGORICAL_CRITERIA is a numbered list with at least four items. Item 1 is the literal substring "Return null for any field not explicitly stated in the document. Do not infer, default, or fabricate."
- _FEW_SHOT_EXAMPLES contains exactly four `<example name="...">` blocks. Names contain (in any order) clean, missing, informal, and mismatch. Each example has `<input>`, `<reasoning>`, and `<output>` sub-elements.
- income_verification_system_prompt() interpolates _CATEGORICAL_CRITERIA, NORMALIZATION_RULES, and _FEW_SHOT_EXAMPLES. Against income_missing_bonus.txt, the pipeline returns bonus_monthly = None.
- extractor_system_prompt(DocumentType.APPRAISAL) interpolates NORMALIZATION_RULES and _FEW_SHOT_EXAMPLES. Against appraisal_informal_sqft.txt, the pipeline returns property.gross_living_area_sqft = 2400 (integer).

#### Resources

- Starter code: 03-write-extractor-system-prompt/starter/
- Anthropic prompt engineering: multishot prompting (opens in a new tab)
- Anthropic prompt engineering: use XML tags (opens in a new tab)

#### Verify

```bash
.venv/bin/pytest tests/ -v
mortgage-extract fixtures/documents/income_missing_bonus.txt
```

You're done when the full test suite passes and the CLI returns bonus_monthly: null for the missing-bonus paystub.

#### Troubleshooting

- **AC-03-01: expected ≥4 numbered criteria.** Your _CATEGORICAL_CRITERIA block has fewer than four numbered items, or the items start with `1)` instead of `1.` so the test's `^\s*\d+\.\s` regex doesn't match. Use the `\d+.` format.
- **AC-03-02b: example #N missing `<reasoning>`.** One of the four `<example>` blocks has no `<reasoning>...</reasoning>`. Re-check each.
- **bonus_monthly is 0, not null, on the missing-bonus fixture.** Either item 1 isn't the verbatim null rule, or your few-shot examples don't include the missing-bonus contrastive case. Both layers are needed: the rule tells the model to return null, the example shows it what that looks like.

#### Stretch Challenges (Optional)

- **In-prompt XML vs. prior message turns.** The few-shot examples here live inside the system prompt as `<example>` XML blocks. An alternative is embedding them as prior user/assistant message turns, which often nudges tool-use mimicry harder — but makes test assertions opaque, since your tests can no longer grep the prompt string for structure. Try rewriting the four examples as messages entries, rerun the behavioral tests, and decide which format suits this team's tooling.
- Add a fifth example covering a case the current four don't (e.g., a paystub with overtime but no commission). Confirm the test still passes — it only asserts ≥4.

---

### Solution: Write the Extractor System Prompt

#### Video Transcript

We have a schema and a pipeline, but the schema can only enforce shape. It cannot tell the model the difference between "the document said zero" and "the document said nothing." That judgment lives in the prompt. In this video, we build that prompt in three layers: normalization rules, explicit criteria, and contrastive examples.

It all lives in the prompts.py file, so let's start with normalization. The NORMALIZATION_RULES constant says how to turn messy text into clean typed values. Let me add it. Rule 1 is the "about 2,400 square feet" becoming the integer you saw in the preview. The key thing is that this is one constant. Every extractor prompt interpolates the same block. The answer to "what does 6.5% mean" is identical everywhere — one place to change it.

Now, the categorical criteria, the explicit decision rules — and the order matters here. Let me add it. Criterion 1, first on the list, is the verbatim null rule: return null for anything the document does not explicitly state. This one line does most of the work against fabrication. The rest disambiguate the income fields, so the model knows base from bonus from commission.

Now, the examples — and these are contrastive on purpose. Each one carries its reasoning, so the model sees the rule applied, not just the format. This is a big block, so let me paste it and walk the two cases that matter.

Here we have a couple of examples. One with the null-clean case, which has reasoning that mentions the bonus will be 0.00, and we also have another example for missing-bonus returning null. Here we have different reasoning. In the first one, commission was stated as zero, so the model reports 0.0. In this one, the document is silent about bonus, so the model returns null. Same shape, opposite answer — and the reasoning spells out why. That contrast is what a set of uniform examples could never teach.

This last one is the heart of the project. The components do not add up to the stated total, and the instruction is: do not silently fix it. Record both numbers exactly as written and let the validator catch the conflict downstream.

Now we assemble it, and not every document type gets every layer. Let me add the two functions in here. The income prompt gets the full categorical criteria stacked on top, because income is where base, bonus, and commission actually have to be told apart. The other document types skip that block, because for them it is just noise. Give each extractor only the pressure it needs.

Now, let's run the tests. Seventeen passed. They confirm the null rule is present and first, the normalization rules are shared, and the income prompt carries the full criteria block.

Let's look at what we have done in this video so far. We wrote a prompt in three layers: one set of normalization rules, explicit criteria with the null rule first, and contrastive examples that teach the hard calls by showing the reasoning. Together, they constrain the model far more than the schema alone ever could.

Next, we build a validator that catches the sum mismatch we just told the model to record, but not fix.

#### Key Takeaways

- **One normalization constant, interpolated everywhere.** A single NORMALIZATION_RULES string means "6.5% → 0.065" has exactly one answer across the whole pipeline.
- **The verbatim null rule goes first.** It's the heaviest lever against fabrication; lead with it so it sets the default for every silent field.
- **Four contrastive examples, four decisions.** Clean, missing, informal, mismatch — each with inline `<reasoning>` so the model learns the why, not just the format.
- **Assemble per document type.** Income prompts get the categorical criteria; other types don't need the base-vs-bonus disambiguation.

#### Step-by-Step Solution

##### Step 1: NORMALIZATION_RULES is one source of truth

```python
NORMALIZATION_RULES = """\
Normalization rules. Apply BEFORE writing values into structured fields:
1. Square footage: emit an INTEGER (e.g., "about 2,400 sq ft" -> 2400; "~3,100 SF" -> 3100).
2. Currency amounts: strip "$" and commas; emit a NUMBER (e.g., "$485,000" -> 485000.0; "$1,234.56" -> 1234.56).
3. Percentage fields (interest rates, ratios): emit a DECIMAL (e.g., "6.5%" -> 0.065; "6.875%" -> 0.06875).
"""
```

##### Step 2: _CATEGORICAL_CRITERIA carries explicit rules, verbatim first

```python
_CATEGORICAL_CRITERIA = """\
Categorical criteria:
1. Return null for any field not explicitly stated in the document. Do not infer, default, or fabricate.
2. Base income is regularly recurring wages paid for ordinary hours. Distinguish it from bonus (irregular, performance-tied), commission (tied to sales volume), and overtime (premium hours). When ambiguous, place the value in the most specific matching field; only use `other_earnings` as a last resort.
3. When a categorical field's value is not in the listed enum, emit "other" and write the actual value into the corresponding `*_detail` field. Do not pick the "closest" enum value.
4. Numeric fields receive numbers (per the normalization rules above), not strings. If the document is ambiguous about a numeric value (e.g., a smudged digit), emit null and rely on the validator / human review path.
"""
```

Item 1 is the verbatim null rule the test asserts. Items 2–4 disambiguate the rest of the categorical decision space.

##### Step 3: _FEW_SHOT_EXAMPLES carries four contrastive cases with `<reasoning>`

Each `<example>` block has `<input>`, `<reasoning>`, and `<output>` sub-elements. The four cases together teach the model when to return null, when to normalize an informal numeric, when to record an arithmetic discrepancy rather than fix it, and what a clean output looks like. See mortgage_extractor/prompts.py in the solution folder for the full four-block string.

##### Step 4: Assembly functions

```python
def extractor_system_prompt(doc_type):
    if doc_type is DocumentType.INCOME_VERIFICATION:
        return income_verification_system_prompt()
    intro = (f"You are an extraction agent for a mortgage lender. The document is a "
             f"{doc_type.value} document. Call `extract_{doc_type.value}` exactly once "
             "with the structured data the document contains, or `flag_for_review` if "
             "the document is unreadable or off-topic.\n\n")
    return intro + NORMALIZATION_RULES + "\n" + _FEW_SHOT_EXAMPLES

def income_verification_system_prompt():
    intro = ("You are an extraction agent for a mortgage lender. The document is an "
             "income-verification document (W-2, paystub, employer letter, etc.). "
             "Call `extract_income_verification` exactly once with the structured "
             "data the document contains, or `flag_for_review` if the document is "
             "unreadable.\n\n")
    return intro + _CATEGORICAL_CRITERIA + "\n" + NORMALIZATION_RULES + "\n" + _FEW_SHOT_EXAMPLES
```

#### Why This Transfers

The verbatim null rule does the heavy lifting against fabrication. The contrastive examples teach the model what counts as a "stated value" versus a silent field, what counts as normalization versus parsing, and how to record arithmetic discrepancies rather than fix them. The single NORMALIZATION_RULES constant means the same answer to "what does 6.5% mean as a value" applies to every extractor. This three-layer pattern fits any extraction problem where the document's silences and ambiguities matter as much as its statements.

#### Common Mistakes to Avoid (Optional)

**Treating per-document-type required lists as a "completeness" contract.** It's tempting to require every section a document carries so the model "can't omit anything," then be surprised when the model fabricates on silent fields. The fix: every entry in required is a license to fabricate when the document is silent. Mark only what that document type genuinely carries — ["borrower", "income"] for income verification, not ["borrower", "loan", "income"]. The prompt's null rule and the schema's per-type narrowing work together; weaken either and fabrications slip through.

---

### Redundant-Field Validation for Arithmetic Consistency

#### Developing Your Intuition About Cross-Checking the Model

A paystub lists base pay, bonus, commission, and overtime, and it also prints a monthly total. The line items add up to one number; the printed total says another. Ask a model for "the monthly total" and it'll often hand you back a clean, confident number — having quietly resolved the conflict for you. Now you have a record that looks perfect and is wrong, and nobody knows.

The fix isn't a smarter prompt. It's redundancy: ask for the same number by two independent paths, then compare them in code. Have the model extract the stated total verbatim from the document, and have Python sum the line items itself. The two should agree. When they don't, the document is internally inconsistent — and the right move is to surface the conflict, not pick a winner.

In the demo below, you'll watch a small validator catch a discrepancy the model would otherwise have silently "corrected" away.

#### Why Redundancy Is the Trick

The validator only works because the schema asked the model to do redundant work. If the only field were monthly_total, there'd be no second number to compare against — the model could read it from anywhere in the document (or invent it) and Python would have no way to check.

Same number, two derivation paths, surfaced separately:

- The model derives stated_monthly_total from the document text.
- Python derives calculated_monthly_total from the line items.

The two should agree. When they don't, the document is internally inconsistent, and the validator's job is to surface the conflict, not resolve it. Two more decisions make the validator trustworthy:

- **Tolerance.** Compare with `abs(calculated - stated) > tolerance`. A $1.00 tolerance absorbs cent-level OCR rounding without hiding a $500 mismatch.
- **The None-vs-0.0 invariant.** When there are no components, calculated_monthly_total must return None, not 0.0. Returning 0.0 makes the validator say "$0 vs stated $0 = consistent" and hides real bugs. None makes it skip the comparison, keeping the bug visible.

#### Code Reference

The validator the demo builds:

```python
def validate(extraction, *, tolerance=1.00):
    discrepancies = []
    if extraction.income is not None:
        calculated = extraction.income.calculated_monthly_total
        stated = extraction.income.stated_monthly_total
        if calculated is not None and stated is not None:
            delta = round(calculated - stated, 2)
            if abs(delta) > tolerance:
                discrepancies.append(Discrepancy(
                    field="total_monthly_income",
                    calculated=round(calculated, 2),
                    stated=round(stated, 2),
                    delta=delta,
                ))
    return ValidationReport(
        consistent=not discrepancies,
        discrepancies=discrepancies,
    )
```

And the property it depends on:

```python
@property
def calculated_monthly_total(self):
    components = [
        self.base_monthly,
        self.bonus_monthly,
        self.commission_monthly,
        self.overtime_monthly,
        self.other_monthly,
    ]
    non_null = [c for c in components if c is not None]
    return sum(non_null) if non_null else None
```

You'll write both in the exercise.

#### Related Resources

- Anthropic docs: reducing hallucinations with verification (opens in a new tab)
- Anthropic cookbook: extracting structured JSON

---

### Exercise: Validate Mathematical Consistency

Picking up from Part 3: your pipeline now extracts structured records, returns null when documents are silent, and normalizes informal numerics. The last gap is the validator that catches the silent failure case — a paystub whose stated total doesn't equal the sum of its components. Today those documents land in the underwriter's queue with bad arithmetic. This is where you close that gap.

#### What You're Learning Here

The skill here is enforcing arithmetic consistency through redundant fields. The mental model from the demo: for every line-itemized total, pull two values — calculated from the per-component fields in Python, and stated from the document verbatim through the model. The two should agree. When they don't, surface the discrepancy as a Discrepancy record rather than silently picking a winner.

The absent-vs-zero distinction is load-bearing: an income-less appraisal must report calculated = None, not 0.0, so the validator skips the comparison instead of confidently confirming "$0 vs stated $0."

Ground it in one document: the sum-mismatch paystub in fixtures/documents/income_sum_mismatch.txt. Base monthly is $5,416.67, commission $2,140.00, bonus $1,250.00, overtime $385.50, other $450.00 — the sum is $9,642.17. Stated monthly total: $10,892.17. The document says one number; the line items say another. The validator's job is to flag that gap before the loan moves to underwriting.

#### Now Apply It to the Income Sum and the Stated Total

You finished Part 3 with a pipeline that returns structured records. Now you make the records auditable.

#### What You'll Build

Two functions: Income.calculated_monthly_total (the property that sums the line items) in mortgage_extractor/models.py, and validate(extraction, *, tolerance) in mortgage_extractor/validator.py.

#### Requirements

- Income.calculated_monthly_total returns the sum of the five *_monthly fields, ignoring any that are None. Returns None (not 0.0) when every component is None.
- validate(extraction) returns a ValidationReport(consistent, discrepancies). consistent is True when the report has no discrepancies.
- A Discrepancy(field, calculated, stated, delta) is added when extraction.income has both a calculated_monthly_total and a stated_monthly_total and abs(calculated - stated) exceeds the tolerance.
- The default tolerance is DEFAULT_TOLERANCE_USD = 1.00 (from config.py), overridable per call via the tolerance keyword.
- Against fixtures/documents/income_sum_mismatch.txt, the report is consistent=False with one discrepancy on total_monthly_income.
- Against a clean extraction, the report is consistent=True.

#### Resources

- Starter code: 04-validate-mathematical-consistency/starter/
- Anthropic docs: reducing hallucinations with verification (opens in a new tab)

#### Verify

```bash
.venv/bin/pytest tests/ -v
mortgage-extract fixtures/documents/income_sum_mismatch.txt; echo "exit: $?"
```

You're done when every test passes and the CLI exit code on the sum-mismatch fixture is 1.

#### Troubleshooting

- **test_ac_04_02_default_tolerance_is_one_dollar fails on a $4,501.00 vs stated $4,500.00 case.** The tolerance comparison should be `delta > tolerance` (strict greater-than is right), but the rounding is off. The reference uses `delta = round(calculated - stated, 2)` so cent-level rounding doesn't pile up.
- **The clean extraction trips a discrepancy of one cent.** This is exactly why the default tolerance is $1.00, not 0.0. Cent-level OCR rounding (a $4,500.00 document showing up as $4,499.99 after a PDF pass) would otherwise produce false positives. If you set tolerance=0.0 in a test, expect to see them.
- **AssertionError: report.discrepancies != [] on an income-less appraisal.** Your calculated_monthly_total returns 0.0 instead of None for the empty-components case. The validator's `if calculated is not None and stated is not None` guard depends on None to skip the comparison.

#### Stretch Challenges (Optional)

- Add a second consistency check: loan applications with itemized closing costs. Add closing_costs_calculated and closing_costs_stated to the schema, then extend validate() to emit a discrepancy on that pair too.
- Add a percentage-based tolerance mode (e.g., 0.1% of the stated total) as an alternative to the absolute-dollar default. The validator picks whichever is larger, so large totals get a proportional tolerance.

---

### Solution: Validate Mathematical Consistency

#### Video Transcript

In the last exercise, we told the model to record a sum that does not add up and not to silently fix it. In this final exercise, we build the thing that actually catches that mismatch: the math-consistency validator. And the idea is redundancy. The model gives us the line items and the stated total. We add up the line items ourselves in Python and compare.

It starts in the models.py file, so let's add the sum first. The calculated_monthly_total property adds up the monthly income components, and there is one subtle line that matters a lot. Let me add it. We sum the components that are actually present, skipping the nulls. Here is the subtle part: if every component is null, we return null, not zero. Because an appraisal with no income section has not earned zero — it simply said nothing. Returning zero there would let a document with no income pass as a confident match. Null keeps "absent" and "zero" apart.

Also notice, we sum only the five monthly fields. The year-to-date bonus is deliberately left out, because mixing a yearly number into a monthly total would make every clean paystub look broken.

Now, the validator itself, in the validator.py file. Let me switch over and add the validate function. There are three guards, in order. First, does this document even have an income section? Second, do we have both halves — the calculated sum and the stated total? And third, is the gap bigger than our tolerance?

The tolerance is the careful bit. The default is $1, and it uses a strict greater-than, so a gap of exactly $1 still passes. Small enough to catch a real arithmetic error, loose enough to forgive a cent of rounding from the document scan. When all three guards hold, we record a discrepancy, and the report comes back not consistent.

Let's run the whole suite now, because this is the last piece. All 25 pass. The entire pipeline is now complete: schema, two-pass extraction, the prompt, and the validator.

Let's see it on a real document. This is the paystub whose numbers do not add up. The line items add up to about $9,600, but the stated total says $10,800. The validator flags it, names the field, and the command exits with code 1 — exactly the anomaly we wanted to surface before it reaches an underwriter.

Let's step back and look at what we have achieved. We designed a schema that never forces a fabrication. We drove it through a two-pass pipeline that classifies, then extracts, with a guaranteed tool call. We wrote a layered prompt that teaches null vs. zero and tells the model to surface conflicts, not hide them. And we closed the loop with a validator that checks the model's math against itself.

You now have a production-shaped extraction pipeline: typed, honest about what it does not know, and self-checking. The same shape carries straight over to claims, invoices, and intake forms.

#### Key Takeaways

- **None is not 0.0.** "No components to sum" and "the components summed to zero" are different facts. The `else None` is what keeps the validator from confidently passing income-less documents.
- **Three guards, in order.** Has an income section → both halves present → delta exceeds tolerance. Only then is it a real discrepancy.
- **Strict > on the tolerance.** A $1.00 default should let a $1.00 delta through as consistent; `>=` would flip that.
- **You've built the whole pipeline.** Schema, two-pass orchestration, production prompt, and now the validator that makes the output auditable — all four parts now run together end-to-end.

#### Step-by-Step Solution

##### Step 1: Income.calculated_monthly_total enforces the None-vs-zero invariant

```python
@property
def calculated_monthly_total(self) -> float | None:
    components = [
        self.base_monthly,
        self.bonus_monthly,
        self.commission_monthly,
        self.overtime_monthly,
        self.other_monthly,
    ]
    non_null = [c for c in components if c is not None]
    return sum(non_null) if non_null else None
```

The critical line is the `else None`: if every component is None, the property returns None, not 0.0. That's what makes the validator's skip-when-either-side-is-None guard work correctly on income-less appraisals.

##### Step 2: validate() diffs calculated vs stated and emits a Discrepancy on mismatch

```python
def validate(extraction, *, tolerance=DEFAULT_TOLERANCE_USD):
    discrepancies = []

    if extraction.income is not None:
        calculated = extraction.income.calculated_monthly_total
        stated = extraction.income.stated_monthly_total
        if calculated is not None and stated is not None:
            delta = round(calculated - stated, 2)
            if abs(delta) > tolerance:
                discrepancies.append(Discrepancy(
                    field="total_monthly_income",
                    calculated=round(calculated, 2),
                    stated=round(stated, 2),
                    delta=delta,
                ))

    return ValidationReport(
        consistent=not discrepancies,
        discrepancies=discrepancies,
    )
```

Three guards in order: `extraction.income is not None`, then `calculated is not None and stated is not None`, then `abs(delta) > tolerance`. The strict `>` lets exactly-$1.00 deltas through as consistent; `>=` would flip that.

##### Step 3: Wire it into the CLI

`__main__.py` (provided in Part 2's scaffold) was already calling validate(); it just had nothing to compute against. With Part 4's bodies in place, the CLI now returns the validation report with real discrepancies for inconsistent documents:

```bash
mortgage-extract fixtures/documents/income_sum_mismatch.txt; echo $?
```

Exit code 1 for inconsistent. The JSON validation block names the discrepancy with calculated, stated, and delta.

#### Why This Transfers

The validator enforces mathematical consistency through redundant-field design. The model emits both the line items and the stated total; Python sums the line items independently; the diff catches what the model would have silently corrected. The None-not-0.0 invariant keeps absent-vs-zero distinct, and the $1.00 tolerance lets cent-level OCR rounding through without hiding dollar-level mismatches. This pattern fits anywhere the source document and the structured extraction can be cross-checked through redundancy, such as invoice line items against invoice totals.

#### Common Mistakes to Avoid (Optional)

**Summing across monthly and YTD fields.** It's tempting to also include bonus_ytd in the sum because "more components is more accurate." In practice, mixing base_monthly with bonus_ytd produces a number with no meaningful relationship to stated_monthly_total, which is monthly. The validator then surfaces discrepancies that aren't there — every clean paystub looks inconsistent because the sum includes year-to-date numbers that dwarf the monthly total. Stick to the five *_monthly fields. bonus_ytd exists for downstream consumers that care about year-to-date trends; it doesn't belong in the consistency sum.

---

### When To Use These Patterns

#### A Decision Framework for the Four Patterns

The mortgage pipeline used all four patterns together. Here's how to decide when to reach for each on your next extraction problem.

**1. Resilient schema** (nullable unions, enum + "other" + detail, per-document-type required)

- **Reach for it when**: "the document was silent" and "the document said zero" are different facts, and a fabricated value would do real damage.
- **Strengths**: stops fabrication at its source; one schema serves many document shapes; categorical value spaces grow without redeploys.
- **Cost**: requires up-front thought about every field's kind of absence.
- **Skip it when**: the output is genuinely free-form and you don't need typed fields at all.

**2. Two-pass tool choice** (forced classify, any extract with an escape hatch)

- **Reach for it when**: one input could be several document types, each needing a different extractor, and you need a clean bail-out for inputs you can't handle.
- **Strengths**: reliable routing; structured output guaranteed; a graceful path for unreadable inputs.
- **Cost**: two API calls instead of one.
- **Skip it when**: there's only one document type and no routing decision — a single forced pass is simpler.

**3. Contrastive few-shot prompt** (verbatim null rule, contrastive examples with `<reasoning>`, shared normalization)

- **Reach for it when**: the schema is right but the model still misbehaves on edges — informal numerics, ambiguous categories, silent fields.
- **Strengths**: fixes behavior the schema can't express; teaches decisions, not just shape.
- **Cost**: examples consume tokens and need maintenance as cases evolve.
- **Skip it when**: one clear rule would solve the problem — don't paper over it with ten examples.

**4. Redundant-field validation** (calculated vs stated, tolerance, None-not-0.0)

- **Reach for it when**: the same fact appears by two independent paths (line items and a stated total) so you can cross-check in code.
- **Strengths**: catches errors the model would silently "correct"; turns extraction into something auditable.
- **Cost**: only works where the document carries redundancy to exploit.
- **Skip it when**: there's no second derivation to compare against — invest in review or human-in-the-loop instead.

Most production extraction systems use a mix of all four: shape the contract with the schema, route with tool choice, correct behavior with the prompt, and cross-check the result with validation.

---

## LESSON 5: Agent Evaluation & Metrics

### Video Transcript

You've built your agent. It can call tools, track its state, remember things across sessions, even route to different retrieval pipelines. But now comes the big question: is it any good?

Just because an agent runs doesn't mean it's doing the right thing, or doing it well, or even doing it safely. How do you know? Evaluation. That's what we'll explore, because without evaluation, you're working in the dark.

Imagine launching an agent that automates customer support. One day, it works great. The next, it starts calling the wrong tools, escalating simple tasks and burning through tokens. No alerts, no feedback, just failure.

For marketing and sales, imagine this: the agent identifies that a customer named Jane Doe hasn't been buying recently. Instead of suggesting a re-engagement strategy or alerting a sales rep, it decides to delete all of Jane Doe's records from the database. That's a misunderstanding with real consequences.

Evaluation isn't just about scoring. It's about visibility — about understanding how your agent behaves, and how to make it better. You don't need perfection. You do need consistent, measurable, improvable performance.

What do we evaluate? Let's look at four key areas.

**Task completion** is all about outcomes. Did the agent actually do what it was supposed to do? How many steps did it take? Did it need human help?

**Quality control** checks if the output follows the rules. Was the format correct? Did the agent respect the prompt instructions? Was the context actually used?

**Tool interaction** looks inside the agent. Did it choose the right tool? Were the arguments valid? Did the tool return something useful?

**System metrics** tell us how the agent uses resources. Are tool calls fast? How many tokens is it burning? How often does it fail silently due to context window overflow?

These categories give you a map of what to measure. But how do you measure it? There isn't just one way to evaluate. It really depends on what you care about and how deep you want to go.

**Final response evaluation** is the black-box approach. You gave the agent a task, you look at the final output. Did it succeed? This is great for end-to-end testing. You don't care how it got there, just that it worked. You can even use LLM-as-judge to evaluate the output automatically — for example, "did this response fully and accurately complete the task?" The downside: it tells you what happened but not why.

**Single-step evaluation** is where we zoom in. Instead of evaluating the whole run, we evaluate a single decision. Did the agent pick the right tool? Did it craft a valid input? This is faster to run and easier to debug. You can set up test cases and check if the step output matches the expected tool call. But it doesn't tell you whether the full task will succeed, just that one moment in time.

**Trajectory evaluation** is the most detailed. You trace the entire path the agent took — which tools it called, in what order, with what arguments, and what it did with the results. It's like a flight recorder for your agent. Perfect for complex workflows where the process matters as much as the result. You can compare the actual trajectory to an expected one, or even ask an LLM to judge whether the path was reasonable. It's more work, but it gives you real insight.

No matter which method you choose — final output, single step, or the whole trajectory — you'll always need a few essential pieces.

Start with **inputs**: the user prompt, the list of tools the agent can use, and maybe some extra context like memory or instructions. Then come the **outputs**: the agent's final response, or the tool calls it generated along the way. You'll also need **reference data**: a ground-truth answer, a correct sequence of tool calls, or an expected result to compare against. Finally, you need an **evaluator**: that might be an LLM-as-judge, a set of rules, or some heuristics to determine success or failure.

Sometimes you'll have a perfect reference to check against. Other times, you'll rely on pattern matching or common-sense evaluation. The key is building a repeatable process, so you're not guessing if your agent improved. You know.

Evaluating agents is challenging due to their variability and the subjective nature of many tasks, making it difficult to judge success, and requiring careful consideration of cost and the risk of overfitting evaluation metrics. This complexity necessitates moving beyond simple correctness checks to assess performance, efficiency, and user satisfaction.

Accept that no metric or strategy is perfect. You're not aiming for a silver bullet, you're building a compass — one that points you consistently toward better agents.

Once you can evaluate agents, you can start improving them. You might notice that your agent struggles with tool selection. That could point to unclear tool descriptions or poor prompt design. Maybe it uses too many tokens — time to shorten memory context or prune results. Maybe it gets the job done, but it takes 10 steps when it could take 3. That's a planning opportunity.

Good evaluation reveals opportunities. Great evaluation powers iteration.

---

### Evaluating Agents: How to Measure What Matters

Building an agent that can call tools, track state, use memory, and route queries is a major accomplishment — but it's only half the story. The real question is: does it work well, safely, and efficiently? Agent evaluation provides the feedback loop necessary to understand, improve, and trust your system.

#### Why Evaluation Is Essential

Without evaluation, agent behavior can drift unnoticed. An agent might start making incorrect tool calls, wasting tokens, or even taking harmful actions. For example, rather than alerting a sales rep about a disengaged customer, it might delete their records — a critical mistake. Evaluation ensures visibility into performance and safety, enabling iteration and progress.

#### Four Dimensions of Evaluation

Effective evaluation looks across multiple dimensions:

- **Task Completion**: Did the agent achieve its goal? How many steps did it take? Was human intervention needed?
- **Quality Control**: Was the output in the correct format? Did it follow prompt instructions and use the provided context?
- **Tool Interaction**: Did the agent choose appropriate tools and use valid arguments?
- **System Metrics**: How efficient was the run in terms of time, token usage, and failure rates?

Together, these give a comprehensive view of how the agent performs.

#### Three Evaluation Strategies

- **Final Response Evaluation**: Judges the end result only. This black-box method is great for end-to-end testing and can use an LLM-as-judge to assess success. However, it lacks insight into how the result was produced.
- **Single-Step Evaluation**: Focuses on one decision at a time, like selecting a tool or formatting a query. It's fast and ideal for debugging, but doesn't capture the agent's overall effectiveness.
- **Trajectory Evaluation**: Reviews the full execution path — tool calls, order, arguments, and results. This offers the richest insight, especially for complex workflows, but requires more setup and analysis.

#### What You Need for Evaluation

No matter the method, four core components are required:

- **Inputs**: User queries, tool options, memory, and instructions
- **Outputs**: Agent responses and tool call sequences
- **Reference Data**: Ground truth answers or expected actions
- **Evaluators**: Rules, heuristics, or models (like an LLM) to assess success

Sometimes exact reference data exists. Other times, evaluations rely on approximations and best-guess heuristics. The key is consistency — enabling meaningful comparisons over time.

#### The Challenge of Evaluation

Agents are dynamic and their tasks can be subjective. There's no universal metric for success, and overfitting to narrow criteria is a risk. Evaluation needs to go beyond correctness, covering efficiency, robustness, and user experience.

#### Summary

Agent evaluation isn't about finding a perfect score — it's about building a reliable compass. Whether judging outcomes, individual steps, or full trajectories, thoughtful evaluation reveals where to improve:

- Unclear tool descriptions?
- Inefficient planning?
- Bloated memory use?

Great evaluation doesn't just monitor performance. It drives better design.

---

## LESSON 6: Evaluating Agents Built with Claude Agent SDK

By the end of this module, you will know how to build an automated testing suite to measure and validate the performance of your agents.

You have built a powerful agent that can use tools and reason through complex tasks. But a critical question remains: how do you know if it's working correctly? How can you prove that it's reliable, not just for one test, but for thousands of different scenarios?

Imagine a customer support agent designed to process refunds. If it occasionally miscalculates the refund amount or fails to call the correct processing tool, it could lead to unhappy customers and financial errors. Simply running the agent a few times by hand is not enough to build confidence. To create production-ready applications, you need a systematic and automated way to verify their behavior.

This module introduces the fundamental practices for evaluating agentic systems. You will move beyond manual testing and learn to build a structured framework that automatically measures your agent's performance.

### Key Terms

- Agent trace
- Evaluator
- Test case
- Schema

### Learning Objectives

#### What you will learn

- The importance of creating repeatable and scalable evaluation processes.
- How to assess an agent's performance across different dimensions, from its internal reasoning to its final output.
- How to build specific evaluators that check for tool usage, data formatting, and accuracy.

By learning to systematically evaluate your agents, you gain the ability to build more robust, predictable, and trustworthy AI applications. You will be able to catch errors early, measure improvements over time, and deploy your agents with confidence.

---

### Demo: Evaluating Agentic Systems - Tip Calculator

To build reliable agents, a systematic way to measure their performance is necessary. This demonstration introduces a structured framework for evaluating an agent's behavior. A tip calculator agent is explored, and three specific evaluators are used to check its correctness, from tool usage to final output accuracy. This approach provides a clear, repeatable, and scalable method for agent assessment.

The demonstration focuses on three core evaluation tasks:

- Verifying that the agent called the correct tool with the correct parameters.
- Confirming that the agent's output matches a predefined data schema.
- Checking the mathematical accuracy of the agent's calculations.

#### Video Transcript

Welcome back. So far, we've been building agents and console-logging their tool use, their schemas, all sorts of things. But we never validated if those tool uses are correct, or if that schema is respected, or if the actual response makes sense. In this lesson, that's exactly what we will do.

Let me walk you through the code. Here we have our tip agent. The tip agent is one agent that we've seen before. The code for it is pretty simple. So far, it's simply a Claude Agent SDK agent with a prompt, some options, and an MCP server. The MCP server defines a single tool, that's calculate_tip. calculate_tip just calls the calculateTip function. We've seen all of this before, and it just returns the total amount and per-person amount. But that's not what we're here to talk about today.

Here, I have my allowedTools. Again: `mcp__`, name of the server, `__`, name of the tool — just makes it correct. Then we have our outputFormat, which follows this TipAnalysis JSON Schema, which we defined up here. As you can see, we have our billAmount, tipPercentage, tipAmount, totalAmount, etc., and a recommendation. This is what we expect to get back from our agent.

Now, let's walk through the interesting part. Here, in the response, in the messages that I get back from the agent, I check for any tool_use blocks, and I push them into a trace.toolCalls array. I have a trace defined at the top. The trace only has, in my case, a toolCalls array and a result. We want to check if the agent called the correct tools, and we want to check if the result followed the schema. These are two things that we will evaluate.

Here I'm pushing the tool call inside a trace.toolCalls array. I just push the name, and I push the input to that tool, because I also want to verify if the input is correct. Then, down here, the result of the agent — the actual structured output — is pushed into trace.result. Again, my trace has an array of tool calls and a result.

Now, that's all done. Let's go inside my index.ts file. Let me walk you through what we will actually execute. Here, I have a list of test cases. testCases is just an array of TipTestCase: it has a bill, a tip, a split, expectedTip, expectedTotal, expectedPerPerson, and a description. I'm going to run the agent for each and every one of these, and I will make sure that the tools are called correctly — our calculate_tip tool is called correctly with the correct arguments — and the structured output is respected by the end.

How do we do that? Let's go back to the index. Here in line 22, we're just calling the analyzeTip agent that we just discussed. Down here, I have a report. The report is nothing but an aggregation of all of these evaluators running.

Let's check our evaluators. If I click into runEvaluators, I can see that it takes a trace, which is of type AgentTrace — again, just an array of tool calls and a result — and the test case. For that test case, we will evaluate a few things. We will evaluate if the trace for this test case is correct: is it calling the correct tool, and is the input to that tool correct? We're checking the schema validity, if the schema validity is correct, and then, optionally, we have a calculation accuracy just to check if the math is correct. Then we check how many passed and what's the score overall. All of this code is available to you.

Let's check an example of these evaluators. Let's say evaluateToolCall. Let's check what this does. Here I have it at the top: it checks if the agent called the tip calculator tool correctly. This is the name of the expected tool. We have this in our MCP server and our tip calculator here. This is the name of the tool: calculate_tip. We have our `mcp__`, the name of the server, which is tip-calculator, and then underscore, the name of the tool itself.

Let me go back to my evaluators. Here we're checking if the expected tool has been called. That's number one. The toolCalls we get from the trace — and trace is passed to the function — we're going to check if this has that. Now, if the length is zero, that failed, because it hasn't made any tool call. Now, we check if the correct tool has been called: toolCalls.some, and then we check if the array has at least one tool with the expected name. Then, if none is called, we return this failed response here. The tool call evaluator's passed is false.

Then, here, we check if the correct parameters are provided. Not only do we check if the tool name is correct, we also check if the parameters are correct. This is the input. We're checking if it doesn't have a billAmount and it doesn't have a tipPercentage — that's the wrong parameters. Again, we fail the evaluation. Here, we're checking if the parameters match the test case; if no match is found, again, we fail the test. Then lastly, we return that the tool call evaluator has passed, because all of these don't match, which means we haven't failed. I'm calling this tool with the correct number of parameters and with the correct parameters. That's one of my evaluators.

I can walk you through a second one that just evaluates the schema validity. We give it a trace, we get the result from the trace. If there is no result, obviously, that failed. Then we safeParse this result here. If it doesn't succeed — the Zod safeParse doesn't succeed — which means that failed again. Then we have a few checks here: all required fields are present and valid. We fail if the score is less than one, and then otherwise, we just pass the schema validator. Those are my evaluators here.

Let's run this agent. All this code is available to you, so you can inspect it at your own time. Let's run this code and see what happens: npm run start.

We're starting the evaluation. This is our first test: standard 15% tip, no splits. We're going to check if the inputs are correct. We're going to check if the schema is respected, and we're going to check if the mathematical logic is actually correct. These are the evaluator results. Passed: the tool call evaluator correctly called this tool, which means one of those objects inside the toolCalls array has that name. Schema validity: all schema fields are valid. Calculation accuracy is also correct here. Then there is another case, and then there is another case. For all of these cases, all the evaluators have passed for my agent. We ran three tests, we passed three tests. The score is 100%.

That's an introduction of how you evaluate agents in the Claude Agent SDK. In the wild, in production, there are tools to do this. The frameworks usually come with their own tracing, but it's very helpful to know how those tracing tools actually work under the hood.

#### Access the workspace

Access the workspace from the Cloud Resources tab and navigate to the lesson-12-evaluating-agents/demo folder to find the demo code. If you want to run the code locally, you can also find it on GitHub here (opens in a new tab).

#### Demo setup

Follow these steps to prepare the project environment.

**Configure environment variables**: The application needs to know which model to use. Copy the example environment file to create a new .env file. This command should be run from the demo directory.

```bash
cp .env.example .env
```

In the Vocareum workspace, the API key is already configured. The .env file only needs to provide the ANTHROPIC_MODEL.

**Install dependencies**: The project uses several NPM packages. Install them using the following command.

```bash
npm install
```

#### Troubleshooting

If an error is encountered, check the following:

- **Error: ANTHROPIC_MODEL is not set**: Ensure the .env file has been created by running cp .env.example .env.
- **Error: API key not found**: This should not happen in the Vocareum environment. If running locally, make sure ANTHROPIC_API_KEY and ANTHROPIC_BASE_URL are set correctly in the .env file.

#### Running the evaluation

Once the setup is complete, the agent and the evaluators can be run with a single command.

```bash
npm start
```

The script will execute the agent against a series of predefined test cases. For each case, it will display the agent's output and a report from the evaluators, concluding with a final summary of the agent's overall performance.

#### Understanding the evaluation framework

The evaluation process relies on a few components working together: capturing a trace of the agent's work, defining a standard structure for evaluation results, and creating a set of test cases to check against.

##### The agent trace

To evaluate an agent, it is first necessary to know what it did. An agent trace is a log of the agent's significant actions. For this tip calculator agent, the trace captures two important pieces of information: the tool calls it made and the final structured result it produced.

The AgentTrace interface defines this structure:

```typescript
export interface AgentTrace {
  toolCalls: Array<{ name: string; input: Record<string, unknown> }>;
  result: TipAnalysis | null;
}
```

By capturing this data, the agent's internal decision-making process can be analyzed, not just its final answer.

##### The evaluator structure

To keep the evaluation process organized and consistent, each evaluator returns an object with a standard format. This ensures that results from different evaluators can be easily combined and reported.

The EvaluatorResult interface includes:

- **name**: The name of the evaluator.
- **passed**: A boolean indicating if the test passed.
- **score**: A number from 0 to 1, allowing for partial credit.
- **details**: A human-readable string explaining the outcome.

```typescript
interface EvaluatorResult {
  name: string;
  passed: boolean;
  score: number;
  details: string;
}
```

##### The test cases

Evaluations require a source of truth. Test cases provide specific inputs and the corresponding expected outcomes. The agent's performance is measured against these known-good examples.

Here are the test cases used in this demo:

| Bill | Tip % | Split | Expected Tip | Expected Total |
|------|-------|-------|--------------|----------------|
| $50 | 15% | 1 | $7.50 | $57.50 |
| $120 | 20% | 4 | $24.00 | $144.00 |
| $85.50 | 18% | 2 | $15.39 | $100.89 |

#### A closer look at the evaluators

This demonstration uses three distinct evaluators, each responsible for checking a different aspect of the agent's behavior.

| Evaluator | What It Checks | Partial Scores |
|-----------|----------------|----------------|
| Tool Call Evaluator | Did the agent call the correct tool with the correct parameters? | Yes, score varies based on the type of error. |
| Schema Validity Evaluator | Does the agent's final output conform to the Zod schema? | Yes, score is based on the proportion of valid fields. |
| Calculation Accuracy Evaluator | Do the numerical results match the expected values? | Yes, score is based on the proportion of correct calculations. |

##### Tool call evaluator

This evaluator confirms that the agent properly interacted with its tools. It checks four things in sequence:

1. Was at least one tool called?
2. Was the correct tool (calculate_tip) called?
3. Were all required parameters (billAmount, tipPercentage) included?
4. Did the values for the parameters match the inputs from the test case?

A failure at any step results in a failing grade with a partial score, providing insight into the specific error.

##### Schema validity evaluator

An agent that produces unpredictable output is unreliable. This evaluator ensures the agent's final result adheres to the predefined TipAnalysisSchema defined with Zod. It performs a safeParse operation and then checks that all fields in the output are present and have the correct data types. The score is calculated as the ratio of valid fields to the total number of fields, allowing for partial credit.

##### Calculation accuracy evaluator

The final and most straightforward evaluator checks if the agent's math is correct. It compares the tipAmount, totalAmount, and perPersonAmount from the agent's output to the expected values in the test case. A small tolerance is included to account for potential floating-point rounding differences.

#### The evaluation process

The index.ts file acts as the runner for the entire evaluation. Its logic is simple and effective:

1. It iterates through each TipTestCase defined in types.ts.
2. For each test case, it calls the analyzeTip function to run the agent and capture the AgentTrace.
3. It passes the AgentTrace and the TipTestCase to the runEvaluators function.
4. The runEvaluators function executes all three evaluators and compiles their results into a single EvaluationReport.
5. Finally, the script prints the detailed report for each test case and a summary of the overall performance across all tests.

#### Summary

This demonstration illustrates a powerful and adaptable pattern for evaluating agentic systems. By capturing a trace of the agent's actions and running a suite of focused evaluators against predefined test cases, an agent's behavior can be systematically assessed. This method allows for verification that the agent uses tools correctly, produces outputs in the right format, and delivers accurate results. This framework can be extended to evaluate any agent by defining the appropriate test cases and custom evaluators for a specific application.

---

### Exercise: Evaluating Agentic Systems - Sentiment Analysis

In this exercise, you will build a set of automated evaluators to assess the performance of a sentiment analysis agent. You are provided with a complete agent, a custom tool, and a testing framework. Your task is to implement the evaluation logic. This process is crucial for ensuring that agentic systems are reliable, accurate, and function as intended.

#### Goal

Your goal is to implement three distinct evaluators in TypeScript to verify an agent's tool usage, output structure, and analytical accuracy against a predefined set of test cases.

#### Project Overview

Access the workspace from the Cloud Resources tab and navigate to the lesson-12-evaluating-agents/exercise/starter folder to find your starter code. If you want to run the code locally, you can also find it on GitHub here (opens in a new tab).

The starter code contains a complete sentiment analysis application. Take a moment to familiarize yourself with the project structure.

- **src/sentiment-agent.ts**: Contains the agent logic. It captures a trace of its execution, including tool calls and the final result, which is essential for evaluation.
- **src/sentiment-tool.ts**: A custom tool provided to the agent for analyzing sentiment.
- **src/types.ts**: Defines the Zod schemas for the agent's structured output and the test cases you will use for evaluation.
- **src/index.ts**: The main script that runs the agent against each test case and executes your evaluators.
- **src/evaluators/index.ts**: This is the file you will modify. It contains the boilerplate and TODO comments for the three evaluators you need to build.

#### Setup and Execution

Before you begin, you need to set up the project environment.

1. **Install dependencies**: Open a terminal in the exercise/starter directory and run npm install.
2. **Configure environment**: Copy the example environment file.

```bash
cp .env.example .env
```

The `.env` file requires you to specify the model you want to use, for example, `claude-3-5-sonnet-20240620`. Your API key is already configured in the environment.

3. **Run the evaluator**: Execute the main script to run the agent and your evaluators.

```bash
npm start
```

Initially, the evaluators will show "Not implemented." As you complete each task, you can re-run this command to see your progress.

#### Your Implementation Tasks

Navigate to src/evaluators/index.ts and implement the logic for the three functions described below. Each function should return an EvaluatorResult object, which includes a passed status, a score from 0 to 1, and descriptive details.

##### 1. Tool call evaluator

In the evaluateToolCall function, you will verify that the agent used its tools correctly. A reliable agent should consistently call the right tool with the correct parameters.

- Confirm that the agent made at least one tool call.
- Check that the name of the tool called was mcp__sentiment-analyzer__analyze_sentiment.
- Verify that the text parameter was included in the tool call's input.

##### 2. Schema validity evaluator

In the evaluateSchemaValidity function, you will ensure the agent's output conforms to the expected structure. This is critical for applications that rely on predictable, machine-readable data.

- Confirm that the agent produced a final result.
- Use the provided SentimentAnalysisSchema.safeParse() method to validate the structure of the agent's output.
- Ensure all required fields (text, sentiment, confidence, keywords, explanation) are present and correctly typed.

##### 3. Accuracy evaluator

In the evaluateAccuracy function, you will measure whether the agent's analysis is correct. This evaluator assesses the quality of the agent's reasoning and final answer.

- Compare the sentiment value in the agent's result with the expectedSentiment from the test case.
- Assign a full score (1) for a correct match.
- Consider giving partial credit if the agent's answer is "neutral" when the expected sentiment was "positive" or "negative," as this is a less severe error than a direct contradiction.

#### Success Criteria

Your implementation is successful when you run npm start and the output shows that:

- All five test cases are executed.
- The Tool Call Evaluator passes for all test cases.
- The Schema Validity Evaluator passes for all test cases.
- The Accuracy Evaluator passes for all test cases.

#### Key Terms

- **Evaluator**: A function or system designed to automatically assess a specific aspect of an AI agent's performance, such as its accuracy, tool use, or output format.
- **Agent Trace**: A record of an agent's execution path, capturing key events like tool calls, inputs, and final outputs. This data is used as input for evaluators.
- **Zod Schema**: A declaration that defines the structure and data types of an object, used here to validate the agent's structured JSON output.

#### Summary

Completing this exercise provides hands-on experience in building an essential component of a robust agentic system: an evaluation suite. By implementing evaluators for tool use, schema adherence, and accuracy, you learn how to programmatically verify and measure an agent's behavior. This automated approach is fundamental for maintaining quality, catching regressions, and building trust in AI applications.

---

### Exercise Solution: Evaluating Agentic Systems - Sentiment Analysis

This solution demonstrates how to build and evaluate a sentiment analysis agent. It shows how a complete evaluation system is structured, from capturing agent actions to running automated checks and generating a performance report. This approach provides a repeatable and structured way to measure agent quality.

#### Project structure and setup

Access the workspace from the Cloud Resources tab and navigate to the lesson-12-evaluating-agents/exercise/solution folder to find the solution code. If you want to run the code locally, you can also find it on GitHub here (opens in a new tab).

The project is organized to separate concerns. The agent, tool, data types, and evaluators each have their own file.

```
src/
├── sentiment-tool.ts    # Custom tool for sentiment detection
├── types.ts             # Zod schemas and test case definitions
├── sentiment-agent.ts   # Agent that uses the tool and captures a trace
├── index.ts             # Evaluation runner that executes tests
└── evaluators/
    └── index.ts         # The three evaluator functions
```

Before running the solution, the environment variables need to be set up.

Copy the example environment file:

```bash
cp .env.example .env
```

The .env file requires the ANTHROPIC_MODEL. The API key and base URL are pre-configured in the workspace.

#### Video Transcript

Welcome back. In the exercise, you were given a task to build some evaluators. We had the sentiment analysis agent with a sentiment analysis tool provided, and your task was to implement the evaluators for that agent. You were given the tool with the server, you were given the types, you were given the actual agent, and your task was to implement the evaluators for that agent.

Let's walk through the code for the solution. Now here, starting with my sentiment agent. This is the agent you were given. It's a simple Claude Agent SDK agent that incorporates most of what we studied so far. We have our prompt, we have our options — just the model, MCP servers, which is basically our sentiment analysis tool server. If I go into that, you can see that it has a single tool, analyze_sentiment, which calls a detectSentiment function. Again, the reason why we have it as a separate function is because it's easy to unit-test it. Now here, we have some logic that detects a sentiment, whether it's positive, negative, or neutral.

Let's go back to our agent. We allow the sentiment-analyzer server's analyze_sentiment tool, and then we have an outputFormat that we expect this agent to output. It follows this JSON schema that we have defined here: text, sentiment, confidence, some keywords, and an explanation of why this sentiment was detected.

If I go back to my agent — here, the interesting part, again, I'm looking for the tool calls of this agent. I have a trace object defined at the top. It has two properties. The first one is a toolCalls array, where we will push, like we're doing here, any tool call that's been made by that agent, and then we will push the result of that agent. Your task was to build the evaluators to check if the agent called the correct tool and if the result matches the schema. Here we just push the name of the tool and the input to that tool, and you also needed to build an evaluator to check if the tool call was called with the correct inputs. Here in line 90, we push the actual structured output result into the trace. This was all provided code for you.

Now let's look at the evaluators that you were supposed to build. Here, evaluator number one is a tool call evaluator. This checks if the agent called the sentiment analysis tool correctly. On line 37, we have the name of the tool that we expect. Our task was to write code to check if that toolCalls array that we defined in the trace has that tool called. If the length is zero, which means it didn't call any tools, we fail. We check here if any — or some — of the tools called by the agent is that expected tool, which is this one. Then here, we also fail the evaluation if the parameters were not provided correctly. We check if it has a text input; if it doesn't, failed. Otherwise, we pass the tool call evaluator.

The second evaluator is the schema validity evaluator. Here we check if the result in that trace, first, exists. Second, it validates against the Zod schema. And third, since we already have all the fields, we check if all the fields are present. If not, we fail. If they are present, and everything else checks out, then we pass the eval.

Here, the accuracy. We check whether what the agent told us — the result of the agent — is actually accurate. It's correct and matches what we expect. If there's no result, we fail there. Otherwise, if the actual sentiment is the expected sentiment — which every test case you're given has an expected sentiment, which could be either positive, negative, or neutral — if that is indeed what the agent detected, then we correctly classify the sentiment, and we pass the eval. We give it partial credit if the expected is positive or negative but the agent detected neutral. We partially pass that. Otherwise, we fail.

We run all of these evaluators on our agent to check what the result is. Let's run the code, in the terminal: npm run start.

Here you can see that our agent is running and it is testing the strongly positive review: "I absolutely love this product, best purchase ever." The expected outcome here is that the classifier should classify it as positive. It detected it as positive with a 0.95 confidence. The keywords: "absolutely love," "best ever." Passes all the evaluation tests that we have. Then for the negative review, also passes all the evals. Here for the neutral one — this is simple keyword matching, by the way, it's not a sophisticated evaluator; it just checks if those keywords exist in the agent response. Here we have neutral with 0.75 confidence, again, passed all the evals, and it will run for all of our test cases that we have.

Hope that makes sense. That is how evaluators work on a very high level. Most of these frameworks, again, that you use to build agents have their own eval frameworks built in, that have their own tracing, but it's very helpful to know how these things sort of work under the hood.

#### Solution walkthrough

The solution is composed of several components that work together to run the evaluation.

##### Capturing an agent trace

The foundation of any evaluation is data. The sentiment-agent.ts file is modified to capture a trace of the agent's execution. An AgentTrace interface is defined to store important events.

```typescript
export interface AgentTrace {
  toolCalls: Array<{ name: string; input: Record<string, unknown> }>;
  result: SentimentAnalysis | null;
}
```

The analyzeSentiment function returns this trace object. Inside its loop, it populates the trace by recording tool calls and the final structured output before returning the completed trace.

```typescript
// A simplified view of how the trace is built in analyzeSentiment
const trace: AgentTrace = {
  toolCalls: [],
  result: null,
};

// ... inside the 'for await' loop ...
if (/* message is a tool call */) {
    trace.toolCalls.push({ /* ...tool details... */ });
}

if (/* message is the final result */) {
    trace.result = // ...parsed structured output...
}
// ... after the loop ...
return trace;
```

##### Defining evaluators

The core of the evaluation logic is in src/evaluators/index.ts. Three distinct evaluators are defined, each checking a different aspect of the agent's performance. Each evaluator returns a standard EvaluatorResult object.

```typescript
export interface EvaluatorResult {
  name: string;
  passed: boolean;
  score: number; // 0 to 1
  details: string;
}
```

- **evaluateToolCall**: Checks if the agent called the analyze_sentiment tool with the required text parameter.
- **evaluateSchemaValidity**: Checks for schema validity, which is the degree to which an agent's output conforms to a predefined data structure. It uses the Zod schema (SentimentAnalysisSchema) to validate the agent's final JSON output by checking for the presence and correct types of all required fields.
- **evaluateAccuracy**: Compares the sentiment field in the agent's output to the expectedSentiment from the test case. It gives partial credit for "neutral" predictions to allow for more nuanced scoring.

##### Running the evaluation suite

The src/index.ts file acts as the test runner. It iterates through a predefined list of testCases from src/types.ts.

For each test case, the script performs these steps:

1. Calls analyzeSentiment with the test case text to run the agent and get a trace.
2. Passes the trace and testCase to the runEvaluators function.
3. The runEvaluators function executes all three evaluators and aggregates their scores into a final EvaluationReport.
4. The results for each test are printed to the console.
5. After all tests run, a summary report shows the overall pass rate and average score.

#### Benefits of this evaluation pattern

This structured approach to agent evaluation provides several advantages:

- **Repeatability**: Automated tests ensure that evaluations are consistent every time they are run.
- **Clarity on failures**: Modular evaluators help pinpoint the exact cause of a failure, whether it is an incorrect tool call, invalid output, or an inaccurate result.
- **Quantitative measurement**: Scores provide a clear metric to track agent performance and measure improvements over time.

#### Running the solution

To execute the evaluation, follow these steps from the exercise/solution directory:

1. Install dependencies:

```bash
npm install
```

2. Run the evaluation script:

```bash
npm start
```

Detailed output will appear for each test case, including the agent's detected sentiment, individual evaluator results, and a final summary report on the agent's overall performance.

#### Solution summary

This exercise solution implements a comprehensive agent evaluation pattern. The foundation of this pattern is capturing a detailed trace of the agent's behavior. Evaluation is broken down into small, focused evaluator functions, which are run against a set of test cases with known inputs and expected outputs. By aggregating the results, a comprehensive report on agent performance can be produced, identifying specific areas for improvement and creating repeatable tests.

#### Common mistakes to avoid

- **Incorrect environment setup**: Forgetting to create the .env file from the example will cause the application to fail because the model name is missing.
- **Brittle evaluators**: An evaluator that checks for an exact string in the explanation field would be too strict. The current accuracy evaluator is more robust because it focuses only on the categorical sentiment output.
- **Trace is missing data**: If the agent is not properly instrumented, the AgentTrace might not capture all the necessary information, leading to incorrect or incomplete evaluations.

---

*Evaluate Agents Built with Claude Agent SDK - Exercise Solution: Evaluating Agentic Systems - Sentiment Analysis*

---

### Module Summary

You can now build and implement a systematic evaluation framework to measure the performance of an agentic system.

Congratulations on completing this module. You have invested your time in learning one of the most critical skills for creating reliable and trustworthy AI applications: automated evaluation. Moving from theory to hands-on implementation is a significant step, and you have successfully navigated it.

#### What You Learned

You are now equipped to move beyond simply building agents that work and can now build agents you can prove work correctly. You have learned to capture an agent trace, a record of an agent's actions during a task, and write focused evaluators, functions that assess specific aspects of an agent's performance. These evaluators programmatically check if an agent:

- Calls the correct tools with the correct parameters.
- Produces output that conforms to a predefined data schema, a formal definition of the structure of data.
- Delivers an accurate and correct final answer.

#### Apply what you have learned

Consider an agent you might build for a personal project, such as one that helps organize your notes or summarizes news articles. Before using it regularly, you can apply the evaluation pattern from this module. Create a few test cases, specific inputs and their corresponding expected outputs, to verify the agent's correctness. This practice will solidify your skills and give you confidence in your creation.

The ability to systematically test and validate AI behavior is what separates simple prototypes from professional, production-ready systems. You have established a strong foundation for building high-quality agents. Keep applying this disciplined approach, and continue to build with confidence.

#### Key Terms

- **Agent trace**: A record of an agent's execution path, capturing key events like tool calls, inputs, and final outputs. This data is used as input for evaluators.
- **Evaluator**: A function or system designed to automatically assess a specific aspect of an AI agent's performance, such as its accuracy, tool use, or output format.
- **Test case**: A specific input and a corresponding expected output used to verify the correctness of a system.
- **Schema**: A formal definition of the structure of data. In this context, it defines the expected format of the agent's output.

---

## LESSON 7: Build a Validated, Routed Insurance Policy Extraction Pipeline

### See the Finished Project in Action

The video below walks through one full run of the finished pipeline. A directory of 10 renewal documents goes in. The retry loop fires on a malformed premium. One document escalates without retry because the source is missing data. The independent reviewer call fires on a stronger model. The run ends at a JSON file naming which policies can auto-post and which need a human reviewer.

#### Video Transcript

Hi. So picture an insurance carrier processing around 2,000 renewal documents every single month. The premiums, the deductibles, the coverage limits — all of it has to land in the billing system correctly. And when the extraction gets it wrong, say a negative premium slips through, the carrier sends out incorrect bills, and the call center spends the next quarter cleaning up the mess.

So in this project, we build a pipeline that reads these documents, checks every value, and decides which ones are safe to post automatically and which ones need a human's eyes.

Let me show you one full run. So here I'm running the finished pipeline over a folder of ten renewal documents. You can watch here how, for each policy, it pulls out the structured data, validates it, and when something is off — like a malformed premium — it retries, this time feeding the mistake back to the model. When the document is simply missing the data, it stops early and escalates, instead of wasting calls.

Then a secondary, stronger model reviews the extraction independently, and a set of checks looks for contradictions across the fields.

And here is what comes out: a short summary, counting how many policies can post automatically, how many go to a human, and how many are pulled out for spot checks. And this file carries one decision per policy. And every one has a recorded reason. So a policy sent to a human might say, "the reviewer disagreed on the premium amount." The operations team does not have to guess why something needs a second look. It is written right there.

And you build all of this across four exercises: the retry loop that knows when to give up, batch processing at half the cost, the independent reviewer, and the routing that sends each policy to the right queue. The whole thing is covered by 45 tests.

By the end, this pipeline is yours, ready to drop onto a real document processing team. So let's get started.

### Why This Matters at Work

A regional insurance carrier processes about 2,000 policy renewal documents every month. Premiums, deductibles, coverage limits, and endorsement schedules all need to land in the policy administration system before each renewal's anniversary date. When the operations team gets it wrong, the carrier sends out incorrect billing notices, and the call center spends the next quarter cleaning up the mess.

You build the kind of pipeline an applied-LLM engineer would ship on a document-processing team. The pipeline takes messy OCR text, runs it through Claude with checks at every step, and produces a queue of routing decisions an ops manager can act on. By the end you'll have a real Python package with 45 passing tests. It cuts API costs in half. It stops hallucinated values from corrupting downstream billing. And it routes work to humans in a way that catches drift.

### What This Lesson Is Really About: Evaluation and Observability

The insurance pipeline is a means to an end. The real skill underneath every exercise is the theme of this course: evaluation and observability for systems built on Claude. One idea ties it all together: never trust a model's word that it got the answer right. You evaluate the output. You watch the system over time. You build the plumbing that lets a human see what the model can't tell you itself.

That theme shows up in each of the four exercises.

**You evaluate output, not API status.** A validator that sorts failures into format, consistency, and missing_source is an evaluation harness. In batch processing, a request that "succeeded" is not the same as an extraction that's correct. The success metric and the quality metric are two different things.

**You add independent judgment.** The reviewer is a second, stronger model that judges the first model's work. The hard part isn't calling the API. The hard part is keeping the judge independent, so the extractor's reasoning never contaminates the reviewer's verdict.

**You measure calibration and drift.** The calibration report asks the question at the heart of observability: when the model says it's 95% confident, is it right 95% of the time, and where is it wrong? You slice that report by policy type and field to find the bad cells an overall number would hide. You add a stratified sampler that catches the model drifting before it becomes a quarter-end incident.

**You act on the signals.** The router turns all of this into a decision. It refuses to auto-approve on the model's self-reported confidence alone when an independent reviewer or a structural check disagrees.

Every validator, reviewer, calibration slice, and drift sampler you build here is a pattern you'll reach for any time you put an LLM in front of work that has to be right.

### What You'll Build

You'll build a Python package called policy_extractor with a command-line tool. Point it at a directory of insurance renewal documents. For each one, the tool produces either a clean structured extraction record or a routing decision that says "this needs a human."

The package retries the recoverable mistakes and gives up early on the unrecoverable ones. It batches the monthly cycle through the Message Batches API for a 50% cost discount. It gets a second independent reading from a stronger Claude model on every extraction. And it routes each policy to one of three queues: auto-approve, human-review, or spot-check.

### What You'll Learn to Do

By the end of this project, you will be able to:

- Build retry-with-error-feedback loops that pass the prior offending value back to the model, and tell the difference between mistakes a retry can fix and mistakes no retry will ever fix.
- Design batch processing workflows with custom_id correlation, per-item failure isolation, and a follow-up batch for the recoverable failures. You'll also work out how often to submit a batch given a stated SLA.
- Run independent reviewers as a second Claude call built only from the source document and the proposed extraction, with no extractor reasoning leaking into the reviewer's prompt. You'll pair that with a within-policy integration pass that catches cross-field contradictions the per-field reviewer can't see.
- Build a deterministic human-in-the-loop router that decides on three independent signals at once. You'll also add a stratified spot-check sampler that catches drift in the high-confidence band before it becomes a quarter-end incident.

### How the Project Unfolds

You assemble the pipeline across four exercises. Each one picks up where the previous one left off. Each one leaves the project runnable with its tests passing.

| Exercise | What you add | Working state when you finish |
|----------|--------------|-------------------------------|
| 1. Retry With Error Feedback | The single-document extractor, the validator, and the retry loop | 13 tests pass; policy-extractor extract works on one document |
| 2. Batch Processing + SLA | Batch submission with one resubmission round, plus the SLA-to-frequency helper | 24 tests pass; policy-extractor batch works on a directory |
| 3. Independent Review + Integration | The reviewer call (no extractor context) plus three within-policy integration checks | 36 tests pass; the review and integration layers are callable |
| 4. Deterministic HITL Routing | The router on three signals, the stratified spot-check sampler, and the calibration report | 45 tests pass; the full policy-extractor pipeline command works |

By the end of Exercise 4 you have the whole pipeline.

### What You'll Have at the End

- A working Python package (policy_extractor) with a command-line tool and 45 passing tests.
- A real test suite that covers each layer in isolation and end-to-end.
- A routing-decision JSON file from one full pipeline run, ready to hand to an ops team.
- A sliced calibration report that shows where the model's self-rated confidence is and is not trustworthy.
- A portfolio-ready demo of the pipeline running on 10 synthetic renewal documents, with no PII and no real carriers.

### Resources

- Starter code for Exercise 1: 01-retry-with-error-feedback/starter/
- Bundled policy fixtures: data/policies/POL-2025-*.txt (10 documents: clean, missing-schedule, and inconsistent-premium cases)
- Anthropic Messages API reference (opens in a new tab)
- Anthropic Message Batches API reference

---

### Retry With Error Feedback

#### Why Naive Retries Get You Stuck

Here's a trap that's easy to fall into. You ask Claude to extract a structured policy record. The premium amount comes back as -1850.62. A premium can't be negative, so you retry. The model returns 1850.62, the rest of the record looks fine, and you move on thinking the retry worked. Three weeks later your billing system flags 40 policies where the model "fixed" the negative premium but quietly changed the deductible on the second pass.

The fix is not "retry more times." The fix is to tell the model exactly what was wrong on the previous attempt, with the offending value embedded verbatim. The fix also means recognizing the cases where no retry will ever work, so you stop spending tokens on doomed attempts.

#### The Three Moving Parts

Three pieces of code work together.

**First, a validator that categorizes the failure.** When you check the extraction, you don't just answer "good" or "bad." You answer "good," "bad in a way I can describe and the model can fix," or "bad in a way no retry can fix because the source document doesn't contain the answer." The three categories are format (the value is structurally wrong, like a negative premium), consistency (the values are individually fine but they contradict each other, like a stated premium that doesn't equal the sum of its line items), and missing_source (the document doesn't state this field).

**Second, a retry loop that branches on the category.** On format or consistency, you retry. On missing_source, you escalate right away and don't call the API again. The escalation goes to a human reviewer with a note explaining what the document was missing.

**Third, a prompt-builder that feeds the prior attempt back in.** This is the heart of the pattern. The retry prompt contains the raw offending value plus a description of what was wrong. The model can only correct what it can see. If you tell it "the extraction was invalid" it will guess. If you show it `premium_amount: -1850.62` and "the premium amount cannot be negative; re-read the document," it has a concrete anchor to correct against.

#### Key Steps

1. **Run the extraction.** Force the model into a structured tool call. The Anthropic SDK enforces the schema, so you never have to recover from malformed JSON. You only validate the content.
2. **Validate the result.** Check required fields first. If a required field is null, that's missing_source. Check numeric ranges next. Negative premium, negative deductible, negative coverage limit are all format errors. Check cross-field consistency last. A stated premium that disagrees with the sum of its line items is a consistency error.
3. **Branch on the category.** missing_source returns an escalation record right away. format or consistency appends the prior extraction and error to a list of prior attempts and re-runs the loop.
4. **Build the retry prompt with the prior attempt embedded verbatim.** Wrap the prior extraction value and the validator's error message in a structured block the model can read. The model then revises the specific field the validator flagged, instead of guessing.
5. **Cap the retry budget.** Three attempts is plenty. If the model can't get it right in three tries on a recoverable failure, escalate. Otherwise you spend money on a doomed run.

#### A Representative Snippet

Here is the retry-feedback block. It is close to what you'll write in Exercise 1.

```python
if prior_attempts:
    feedback_blocks = []
    for i, attempt in enumerate(prior_attempts, start=1):
        feedback_blocks.append(
            f"<prior_attempt index=\"{i}\">\n"
            f"  <extraction>{attempt['extraction']}</extraction>\n"
            f"  <validation_error field=\"{attempt['error_field']}\" "
            f"category=\"{attempt['error_category']}\">\n"
            f"    {attempt['error_message']}\n"
            f"  </validation_error>\n"
            f"</prior_attempt>"
        )
    user_content += (
        "\n\nYour previous attempts were rejected by the validator. Review the "
        "errors and produce a corrected extraction.\n\n" + "\n".join(feedback_blocks)
    )
```

The `attempt['extraction']` is the raw dict the model returned last time. Not a description of it. Not a summary. The actual value. That is what gives the model a concrete anchor for the correction.

---

### Exercise: Retry With Error Feedback and Futile-Retry Escalation

Picking up from the demo, you saw the retry-with-error-feedback pattern in isolation. Now it's your turn to wire it up over a real Anthropic API call, with a real validator, a real Anthropic SDK client, and a real policy renewal document as the input.

#### What You're Learning Here

You're building a retry loop that can tell the difference between a mistake the model can fix and a mistake the model can never fix. That distinction stops your pipeline from burning tokens on doomed retries and from quietly corrupting downstream systems with hallucinated values.

The mental model has two parts. First, the model can only correct what it can see. Append the prior offending value verbatim to the retry prompt, not a paraphrase of the error. Second, not every validation failure is recoverable. If the source document does not contain the field, no number of retries will produce a real answer. Halt and escalate.

Here is one concrete case. When a policy document says "Endorsements: see attached Schedule A" but Schedule A is not in the document, your validator should return category="missing_source" and your retry loop should call the API exactly once. The same document with a negative premium should retry and succeed on attempt two, because the model can see what it returned and revise it.

#### Now Apply It to the Single-Document Extractor

You're working on the single-document path of the policy extraction pipeline. Make `policy-extractor extract data/policies/POL-2025-009.txt --policy-id POL-2025-009` return a structured extraction record on a clean document, retry once on a malformed one, and escalate without retry when the document is missing an endorsement schedule.

#### What You'll Build

A working extract_with_retry function in policy_extractor/retry.py, a validate_extraction function (with three helpers) in policy_extractor/validator.py, and the retry-feedback block in policy_extractor/extractor.py's build_extraction_messages.

#### Requirements

- The extractor calls the Anthropic Messages API with the extract_policy tool forced via tool_choice={"type": "tool", "name": "extract_policy"}.
- The validator returns a ValidationError with a category of "format", "missing_source", or "consistency" and a detected_pattern tag (for example "negative_premium", "endorsements_absent", "premium_does_not_match_components").
- On format or consistency failure, the retry loop appends the prior extraction and validation error to a prior_attempts list and re-runs up to max_retries=3. The retry prompt embeds the raw prior value verbatim.
- On missing_source failure, the loop returns a RetryFutileEscalation immediately and makes no further API call.
- The successful return record carries retry_count, final_attempt_index, and a validation_history listing each rejected attempt with its detected_pattern.

#### How This Exercises Retry With Error Feedback

You write the retry loop, the validator's three-stage check, and the feedback block. Together they make a working extractor that tells recoverable failures apart from irrecoverable ones.

#### Resources

- Starter code: 01-retry-with-error-feedback/starter/
- Sample policies in data/policies/. Try POL-2025-001.txt for a clean run, POL-2025-010.txt for a stated-premium-vs-components mismatch (consistency error), and POL-2025-009.txt for an endorsement schedule that is referenced but not enclosed (missing_source).
- Anthropic Messages API reference (opens in a new tab)
- Anthropic tool use guide (opens in a new tab)

#### Verify

```bash
.venv/bin/pytest tests/test_us01_retry.py -v
```

Target: 13 passed, 1 skipped.

#### Troubleshooting

- **ValueError: No tool_use block found in response.** The model returned text instead of calling the tool. Check that you are passing the full tool_choice={"type": "tool", "name": "extract_policy"} dict with both keys. Only the "name" key alone is not enough.
- **The consistency test fires false positives on every policy with itemized line items.** You wrote `stated == sum(components)`. Use a tolerance: `abs(stated - sum(...)) > 0.01`. Cents drift through floating-point arithmetic.
- **The model "fixes" the wrong field on retry.** Your retry prompt is missing the prior extraction verbatim. Make sure the `<prior_attempt>` block contains the raw extraction dict, not just a description of the error.
- **POL-2025-009.txt runs three retries and exhausts the budget instead of escalating after one call.** Your validator is returning the error with the wrong category. The "Schedule A referenced but not enclosed" case should produce endorsements: null from the model, and your _check_required_present should catch that as missing_source.

#### Stretch Challenges (Optional)

- Add a per-policy retry-budget telemetry hook that logs each attempt's detected_pattern to stderr. The summarize_patterns helper in policy_extractor/summary.py will then surface recurring patterns across a full run.
- Extend the validator with a fourth check that flags a deductible larger than the coverage limit. Decide which category that belongs to (consistency is the right call). Verify your retry loop handles it the way you expect.

---

### Solution: Retry With Error Feedback and Futile-Retry Escalation

#### Video Transcript

In this video, we are going to pull structured data out of an insurance renewal document, check that it actually makes sense, and then retry in a smart way when the model gets something wrong. The real skill here is twofold. We feed the model's own mistake back to it so it can correct it. We also recognize where a mistake can never be fixed by retrying — we stop early, instead of burning calls.

We build it across three files, so let's start with the checks in the validator.py. The job of the validate_extraction function is to look at one extracted record and return either nothing, meaning it is clean, or a single validation error that says what is wrong and which category it falls into. Let me add it.

The order of these three checks matters. We look for missing fields first, because you cannot range-check a value that is not even there. Then we check the numbers are in range, because a negative number cannot be cross-checked against anything. And consistency comes last.

Now let me fill in the three checks themselves here. So each check tags its failure with a category. A missing field is missing_source, which means the data is just not in the document. A negative number is a format error. And a mismatched premium is a consistency error. The category is what tells the retry loop what to do next.

One detail worth pausing on is right here. We compare the premium to the sum of its parts with a small tolerance: $0.01. If you used a plain equals sign instead, floating-point math on cents would drift, and you would flag a false error on almost every itemized policy.

Now let's open the extractor.py file, where we have the tool schema and the prompt available already. The piece we add is the feedback block inside the build_extraction_messages function. Let me add it. Within this function, on a retry, we hand the model back exactly what it returned last time and exactly why it was rejected. For each earlier attempt, we build a small block that holds the raw value the model produced, and the validator's complaint about it. This is what makes the correction work. Without the prior value in front of it, the model often fixes the wrong thing by luck, and you just trade one bug for another.

Now the loop that ties it together, in the retry.py file. Let me open it. Here is the extract_with_retry function. It calls the model, validates the result, and then decides what to do based on that category. Let me add it.

Let's take a look into this one. If the result is clean, we return the finished record, and we are done. However, if the failure is missing_source, we stop right there and return an escalation, because no amount of retrying will make the document say something it does not say. For a format or consistency error, we add that attempt to the history and loop again — this time with the feedback block attached.

One small thing that trips people up is the tool_choice setting. It needs both the type and the name. Leave out the type key, and the model is suddenly free to skip the tool entirely, and then there is no structured output to parse.

Let's check this now. The tests for this exercise use a recorded model response, so they run offline with no key and no cost. Let me run them. All checks have passed. They confirm the three checks fire in the right order, the retry prompt really carries the prior value, a missing field escalates without a second call, and a recoverable error loops and corrects.

Let's step back. We built a loop that does two jobs at once. It gives the model what it needs to fix a real mistake, and it refuses to waste calls on a mistake that can never be fixed.

Next, we take this single-document extractor and run a whole month of renewals through it with the Message Batches API, for half the cost.

#### Step-by-Step Solution

Let's walk through the solution one piece at a time, in the same order the system runs them.

##### Step 1. The validator

The validator looks at one extraction dict and returns either None (clean) or a ValidationError tagged with category and detected_pattern. The order of the checks matters because the earlier checks short-circuit the later ones. Required-present runs first because a null field cannot be range-checked. Numeric range runs next because a negative number cannot be cross-field-consistent. Consistency runs last.

The required-present check walks _REQUIRED_FIELDS and returns a missing_source error for the first null field it finds. The numeric-range check returns a format error for the first negative number. The consistency check compares stated premium_amount to the sum of premium_components with a tolerance of 0.01, returning a consistency error when they diverge. Every failure has a category, and the category tells the retry loop what to do next.

##### Step 2. The retry-feedback block

In build_extraction_messages, the `if prior_attempts:` branch builds one `<prior_attempt>` block per prior attempt and concatenates them onto the user message. Each block contains the raw prior extraction dict, the field that failed, the category, the detected pattern, and the validator's message. The model reads those blocks and sees exactly what it returned last time, plus what was wrong with it. That gives it a concrete anchor for the correction. Without the raw prior value the model often "fixes" a different field by luck and you end up with a different bug.

##### Step 3. The retry loop

extract_with_retry is a `for attempt_index in range(max_retries + 1)` loop. Each iteration: build the messages with the running prior_attempts list, call the API with the tool forced, parse the tool use, validate. The branch on the validator's result is the skill applied: None returns the success record, `category == "missing_source"` returns a RetryFutileEscalation immediately (no further API call), and any other category appends to prior_attempts and loops. If the loop falls through, we have exhausted the budget on a format or consistency failure and we escalate with `retries_exhausted__` prefixed to the last detected pattern.

Notice what the success record carries: retry_count, final_attempt_index, and a validation_history of every rejected attempt with its detected pattern. The run-level aggregator (summarize_patterns) reads those histories across a full run and produces a frequency table, so the ops team can see "5 of 10 auto policies hit premium_does_not_match_components this month" and investigate upstream.

#### Solution Code

Compare your work to the full solution in 01-retry-with-error-feedback/solution/. The interesting files are policy_extractor/validator.py, policy_extractor/extractor.py (the `if prior_attempts:` block in build_extraction_messages), and policy_extractor/retry.py.

#### How the Solution Demonstrates Retry With Error Feedback

You wrote a retry loop that does two things at once. First, it gives the model the information it needs to correct its mistakes, by embedding the prior value verbatim. Second, it recognizes when no correction is possible, by categorizing missing-source failures and halting right away. The same pattern shows up any time you ask an LLM to produce structured output you have to validate: document extraction, code generation, data normalization.

#### Common Mistakes to Avoid (Optional)

- **Calling the model again with the same prompt on retry.** This is the most common version of the bug. The model has no signal about what went wrong, so it returns either the same output or a different output by luck. Always include the prior offending value and the validator's error in the retry prompt.
- **Treating all validation failures as recoverable.** A document that does not mention the endorsement schedule is not going to start mentioning it after a retry. Categorize the failure as missing_source and escalate without spending more tokens.
- **Using == for the premium-components consistency check.** Floating-point arithmetic on cents will introduce drift. Use a tolerance like `abs(stated - sum(components)) > 0.01`.
- **Passing only {"name": "extract_policy"} to tool_choice instead of {"type": "tool", "name": "extract_policy"}.** Without the "type" key, the SDK treats this as tool_choice="auto" and the model can decide not to call the tool at all. The response will then have no tool_use block and your parser will raise.

---

### Batch Processing and the SLA Helper

#### Why Batch the Monthly Cycle

Let's start with the numbers. Your carrier processes 2,000 renewals a month. If you call the real-time Messages API for each one, you pay full price for every call and you tie up a worker waiting on each response. The Message Batches API solves both problems at once. You submit a list of requests as a single batch. The API processes them asynchronously and returns the results within 24 hours, at 50% of the real-time price.

But here's the thing: "asynchronous within 24 hours" is not a free win. If your operations SLA says "all renewals processed within 8 hours of receipt," and the batch API's own ETA is 12 hours, then batching cannot meet your SLA no matter how often you submit. You need a helper that does that math up front and tells you, in plain English, "this SLA is too tight for batching, fall back to the real-time API."

#### The Three Constraints That Shape the Code

**Constraint 1: per-item correlation by custom_id, not by index.** When you submit a batch, you assign each request a custom_id. When the results come back, you correlate by that id. You do not use the position in the response list because the API can reorder results, and you do not use the index because partial failures mean some items will be missing from the response entirely.

**Constraint 2: per-item validation runs after the batch ends.** The Batch API's status="succeeded" only tells you the API call returned. The model's output can still be malformed, exactly like a real-time call. You still run your validator on every successful item, exactly the same way you did in Exercise 1.

**Constraint 3: no multi-turn tool conversations inside a batch request.** The Batch API does not support multi-turn within one request. If your validator rejects an item on format or consistency, you cannot retry inside the same batch. You queue the failed items for a follow-up batch with the prior-attempts feedback threaded in.

#### Key Steps

1. **Submit one batch.** Build one request per policy with a unique custom_id. Submit via client.messages.batches.create(requests=[...]). Get back a batch id. The SDK gives you a BatchClient boundary you can stub for tests; in production it adapts to anthropic.Anthropic().messages.batches.
2. **Collect when it ends.** Poll client.messages.batches.retrieve(batch_id) until processing_status == "ended", then iterate client.messages.batches.results(batch_id). Each result is one of MessageBatchSucceededResult, MessageBatchErroredResult, or MessageBatchExpiredResult. Normalize them into your own BatchItemResult shape.
3. **Per-item branch.** Walk the results. For each succeeded item with a tool_input, run validate_extraction. Clean → final record. missing_source → escalate. format/consistency → queue for round 2 with the prior-attempts feedback. Errored or expired → queue for round 2 without feedback.
4. **Round 2 is one follow-up batch.** Submit the queue as a second batch. Treat any second-round failure as terminal escalation. There is no round 3.
5. **The SLA helper is pure math.** Given sla_hours and batch_eta_hours, compute head_room = sla_hours - batch_eta_hours. head_room is the longest a request can wait before it must be submitted and still finish in time. If head_room is negative, raise SLATooTightError and recommend the real-time API. Otherwise return max(1, ceil(24 / head_room)) as the minimum batches-per-day.

#### A Representative Snippet

This is the shape of the SLA helper. Notice the boundary case.

```python
def submission_frequency(*, sla_hours: float, batch_eta_hours: float) -> int:
    if sla_hours <= 0 or batch_eta_hours <= 0:
        raise ValueError("sla_hours and batch_eta_hours must be positive.")
    if sla_hours < batch_eta_hours:
        raise SLATooTightError(
            f"SLA {sla_hours}h is shorter than batch_eta {batch_eta_hours}h. "
            "Batch processing cannot meet this SLA; use the real-time Messages API."
        )
    head_room = sla_hours - batch_eta_hours
    if head_room <= 0:  # sla_hours == batch_eta_hours: submit once per batch cycle
        return max(1, math.ceil(24.0 / batch_eta_hours))
    return max(1, math.ceil(24.0 / head_room))
```

The denominator is head_room, not sla_hours. That difference is the whole point. A batch takes batch_eta_hours to come back, so a request must be submitted at least that long before the deadline. Divide by sla_hours and you ignore that turnaround: you submit too rarely, and the last request in a window misses its SLA. When sla_hours == batch_eta_hours, head_room is zero. You cannot divide by zero, so the helper falls back to 24 / batch_eta_hours — one submission per batch cycle, the most often batching can run.

---

### Exercise: Batch Processing With SLA-Driven Submission Frequency

Picking up from Exercise 1: you have a working single-document extractor with retry-with-error-feedback. In this exercise you plug that per-item logic into the Message Batches API for a 50% cost discount on the monthly cycle, and add the helper that derives submission frequency from an SLA.

#### What You're Learning Here

Here's what we're after: you're learning to design a batch processing workflow that can survive partial failures, and to do the math that says whether batching is even viable for your SLA.

The mental model has three load-bearing constraints, and it's worth holding all three in your head before you write a line. First: correlate by custom_id, never by index. The Batch API can reorder responses, and partial failures mean some indices will be missing entirely. Second: the Batch API does not support multi-turn tool conversations inside one batch request. If your validator rejects an item, you cannot retry inside the same batch; you queue the item for a follow-up batch with the prior-attempts feedback threaded in. Third: the batch's 24-hour completion contract is the only guaranteed bound. There is no latency SLA. So if your operations SLA is shorter than the batch's own ETA, batching cannot meet it.

Heads up: a batch item with status="succeeded" is not the same as a validated extraction. The succeeded status only means the API call returned a tool_use block. The model's output can still be malformed (negative premium, mismatched components, missing endorsements). You run your validator on every successful item exactly the same way you did in Exercise 1. If you only check the batch status, you ship corrupt data to the next layer.

#### Now Apply It to the Monthly Renewal Cycle

Let's wire up the batch path of the pipeline. Your job is to make `policy-extractor batch data/policies/ --dry-run-sample 3` work end-to-end. The dry-run gate runs three policies real-time first, reports a first-pass success rate, and only authorizes the full bulk batch if the rate clears a configurable threshold.

#### What You'll Build

Two functions in policy_extractor/batch.py: submission_frequency (the SLA math) and process_with_resubmission (the two-round batch flow).

#### Requirements

- submission_frequency(sla_hours, batch_eta_hours) raises SLATooTightError when sla_hours < batch_eta_hours, raises ValueError on non-positive inputs, and otherwise returns max(1, ceil(24 / head_room)) where head_room = sla_hours - batch_eta_hours. When head_room is zero (sla_hours == batch_eta_hours), fall back to max(1, ceil(24 / batch_eta_hours)) instead of dividing by zero.
- process_with_resubmission(...) submits the policies as a single batch with each request keyed by custom_id = policy_id.
- Per-item results are routed by custom_id. Succeeded + clean validation → final record. Succeeded + missing_source → escalate immediately. Succeeded + format/consistency → queue for one resubmission round with the prior-attempts feedback. Errored / expired / canceled → queue for resubmission without feedback.
- The resubmission round submits a second batch with the queued policies and their prior-attempts threaded in. Any second-round failure (validation or batch-item) escalates as terminal with detected_pattern prefixed by "retries_exhausted__" or "batch_item_{status}".
- The function returns a dict mapping policy_id to either PolicyExtraction or RetryFutileEscalation.

#### How This Exercises Batch Processing

You write the SLA math, and you write the two-round batch flow with custom_id correlation and per-item failure isolation. Each of those is the skill applied to the same project's monthly renewal cycle.

#### Resources

- Starter code: 02-batch-and-sla/starter/
- Sample policies in data/policies/. The bundled set covers all the per-item outcomes you need to test.
- Anthropic Message Batches API reference (opens in a new tab)
- Batches API pricing (opens in a new tab)

#### Verify

```bash
.venv/bin/pytest tests/test_us01_retry.py tests/test_us02_batch.py -v
```

Target: 24 passed, 2 skipped.

#### Troubleshooting

- **All test results come back keyed by integer indices, not policy ids.** You are correlating by position in the response list. Use item.custom_id instead. The Batch API can reorder.
- **One test asserts a format failure was resubmitted, but your code reports it as terminal escalation.** You categorized the error wrong, or you put it on the wrong path in the round 1 branch. The branch is: succeeded + clean → final, succeeded + missing_source → escalate immediately, succeeded + format/consistency → queue for Round 2.
- **submission_frequency(sla_hours=24, batch_eta_hours=24) returns 1 but you expected something else.** That is actually correct. At the boundary, head_room is zero, so the helper falls back to ceil(24 / batch_eta_hours) = ceil(24 / 24) = 1 batch per day. The test for this boundary case is checking that you didn't silently divide by zero or return 0 here.
- **SLATooTightError is being raised for SLAs that should be valid.** Check your inequality. The guard is `sla_hours < batch_eta_hours`, strictly less than. Equal SLAs are tight but viable.

#### Stretch Challenges (Optional)

- Add a third round of resubmission for batch-level failures (where the entire batch errored, not individual items). Decide what the budget should be and how to surface the failure mode to the caller.
- Generalize _build_request to accept a tool_choice override, so callers can swap in a different tool definition for related batch jobs (claims intake, endorsement processing) without touching the orchestration.

---

### Solution: Batch Processing With SLA-Driven Submission Frequency

#### Video Transcript

In the last exercise, we built an extractor that handles one document at a time, with retries. Now we are going to run a whole month of renewals through it — around 2,000 documents — and cut the cost in half using the Message Batches API. Before any of that, there is a small piece of math that tells us how often to submit a batch so we still hit our deadline.

It all lives in the batch.py file, so let's start with that math. The submission_frequency function is pure math with one important guard. Let me add it. First, the guard: if the deadline is actually shorter than the time one batch takes to finish, we raise. Batching simply cannot meet that deadline, so the right answer is to fall back to the real-time API.

And here is the part that is easy to get wrong. The denominator is the head room, plus the batch time — not just the deadline on its own. Right at the boundary where your deadline equals the batch time, those two happen to match, but a few hours apart they drift, and dividing by the deadline alone gives you a frequency that is too loose, so your last batch of the day misses its window.

Now the main flow, the process_with_resubmission function. It submits everything as one batch and then gives the recoverable failures exactly one more retry. Let me add it.

In the first round, we build one request per policy and submit them all as one batch. Then we walk the results — and here is the careful part. We validate every item that comes back as succeeded. Because in batch world, "succeeded" only means the API call returned a tool block. It says nothing about whether the values make sense. So we run the same validator from last time on each one. A clean result becomes a record, a missing field escalates, and a recoverable error goes into a queue for one more try.

Notice we line everything up by its custom_id, never by position. The batch can come back in a different order or drop an item, so the ID is the only safe way to match a result to its policy.

Then the second round takes just that queue and resubmits it, this time carrying the prior value and the error so the model can correct itself. And round two is the end of the line. Anything still failing escalates to a human. There is no round three, because a batch cannot hold a multi-turn conversation.

Now let's run the tests. All 26 passed. On top of the last exercise's tests, these confirm the SLA math, the per-item validation, the custom_id matching, and the single resubmission round.

Let's step back. We turned a one-at-a-time extractor into a batch pipeline that is correlated, validated, and self-correcting, at half the API cost.

Next, we add a second, independent reader that double-checks every extraction with a stronger model.

#### Step-by-Step Solution

Let's walk through the three pieces you built, in the order they run.

##### Step 1. submission_frequency

The function is pure math with one guard. The guard rejects negative inputs, then rejects SLAs that are shorter than the batch's own ETA (the batch cannot finish in time no matter how often you submit). Otherwise it computes head_room = sla_hours - batch_eta_hours and returns max(1, ceil(24 / head_room)).

The denominator is head_room, not sla_hours. A batch takes batch_eta_hours to come back, so each request must be submitted at least that long before the deadline. Divide by sla_hours and you ignore that turnaround: you submit too rarely, and the last request in a window misses its SLA. At the boundary sla_hours == batch_eta_hours, head_room is zero. You cannot divide by zero, so the helper falls back to 24 / batch_eta_hours — one submission per batch cycle.

##### Step 2. process_with_resubmission round 1

You build one request per (policy_id, document) pair via _build_request and submit the batch via batch_client.submit. Then you collect the results.

Notice that the per-item walk is the core of the LO. For each BatchItemResult, you read the status and the tool_input. A succeeded item with a tool_input is the path where you have to be careful: you call validate_extraction(tool_input) and branch on the result. Clean → build_extraction(...) into final. missing_source → RetryFutileEscalation. format or consistency → record the error in history and append the policy to the retry queue with prior-attempts carrying the offending value verbatim. Errored, expired, and canceled items go to the queue without prior-attempts feedback.

Here's why every succeeded item still gets validated: "succeeded" in batch land means only "the API call returned a tool_use block." It says nothing about whether the model's output is sensible. If you skip the validation, you ship malformed extractions to the next layer.

##### Step 3. process_with_resubmission round 2

If anything is queued, you build a second batch with `_build_request(pid, docs_by_id[pid], model=model, prior_attempts=prior or None)` and submit it. The prior_attempts argument is what threads the round-1 error feedback into the round-2 prompt, so the model sees what it produced last time and what was wrong.

Round 2's per-item walk is the same shape as round 1, but every failure path is terminal. There is no round 3. Succeeded + valid → final record. Succeeded + missing_source → escalate. Succeeded + format/consistency on second try → escalate with detected_pattern prefixed by retries_exhausted__. Non-succeeded → escalate with batch_item_{status}.

#### Solution Code

Compare your work to the full solution in 02-batch-and-sla/solution/. The interesting file is policy_extractor/batch.py.

#### How the Solution Demonstrates Batch Processing

Take a step back and look at what you built. You wrote the batch processing layer with three properties that production systems need. Correlation by custom_id, so reordering and partial failures don't break the mapping. Per-item validation after the batch ends, so malformed extractions don't sneak through on a "succeeded" status. A single resubmission round with prior-attempts feedback, so recoverable failures self-correct. And on top of that you wrote a small pure helper that does the SLA math up front, so the team knows when batching is the right tool and when to fall back to the real-time API.

#### Common Mistakes to Avoid (Optional)

A few traps tend to catch people on this layer. Here's what to watch for.

- **Correlating by index instead of custom_id.** This works on a test set with no failures, then breaks the first time the API reorders a response or drops an item. Always use item.custom_id.
- **Treating status="succeeded" as the final answer.** Run the validator on every succeeded item. The "succeeded" status only says the API call returned a tool_use block; the model's output can still be malformed.
- **Putting retry logic inside the per-item batch params.** The Batch API does not support multi-turn tool conversations inside one batch request. Format and consistency retries must be a follow-up batch.
- **Dividing 24 by the SLA in submission_frequency.** The right denominator is head_room, which leaves room for the batch's own ETA. Dividing by sla_hours ignores that turnaround, so you submit too rarely and the last request in a window misses its SLA.

---

### Independent Review Without Context Contamination

#### When "Just Ask Claude to Check It" Goes Wrong

Here's a trap that looks like a feature. You finish your extractor. You add a review step: "ask Claude to double-check the extraction." So you pass the extractor's full message history to a second messages.create call, append a "now verify this" message, and call it independent review. Six weeks later, your review layer is rubber-stamping bad extractions because the second call inherited the first call's reasoning. The "independent" reviewer is reading the extractor's own justification for the answer and nodding along.

Independence in this pattern is not an SDK feature. There is no messages.create(independent=True) flag. Independence is enforced by what you do not put in the prompt. The reviewer receives only two things: the original source document, and the proposed extraction. Nothing from the extractor's prompts, scratchpad, tool-call history, or chain of thought flows into the reviewer's context. If you find yourself passing [messages_from_extractor, new_user_msg] to the reviewer for "context," stop. That defeats the entire pattern.

#### Why a Stronger Model for Review

Model choice here is a deliberate decision. The extractor uses Haiku because it is fast and cheap and good enough for the 90% of policies where the document is clean. The reviewer uses Sonnet because the 10% where the document is messy is exactly where Haiku might cut a corner and Sonnet might catch it. This is a cost-quality split: cheap extractor, stronger reviewer. The pipeline writes both per-field confidence scores into the routing decision so the human reviewer can see "the extractor was 0.95 confident, but the reviewer disagreed on this field."

#### Why You Also Need an Integration Pass

The reviewer alone can't close one gap. Per-field independent review catches errors where the extractor read the wrong value from the source document. It does not catch errors where every individual field is fine but the fields contradict each other. Consider a policy where the extractor read coverage_limit = 250000 and read three endorsements each with limit = 100000. Per-field, the reviewer might agree with every value. As a system, the policy is broken: the endorsements together promise more coverage than the primary limit can pay out.

That is what the integration pass catches. It runs pure cross-field consistency checks within one policy: coverage_limit >= sum(endorsements.limit), endorsements vs exclusions non-contradiction, premium-vs-components match. Each check emits an IntegrationFinding with a status and a detail string. The findings join the reviewer's disagreements as inputs to the routing layer.

#### Key Steps

1. **Build the reviewer's messages from only the source and the extraction.** The user message wraps `<source_document>` and `<proposed_extraction>` in two XML blocks. The system prompt explicitly tells the model "you have no access to the extractor's reasoning, tool-call history, or scratchpad." There is no message history from the extractor anywhere in this call.
2. **Force the reviewer into a structured tool call.** Use tool_choice={"type": "tool", "name": "review_extraction"} so the reviewer always returns the same per-field shape. Each field_review carries an agreement ("agree" or "disagree") and a review_confidence in [0.0, 1.0].
3. **Use a stronger model for the reviewer than for the extractor.** This is a cost-quality decision. Haiku extracts cheaply on the easy cases; Sonnet catches what Haiku might miss on the messy ones.
4. **Run the integration pass right after the reviewer.** It is a pure function over the extracted record (no API call). The three minimum checks: coverage limit vs endorsement sum, endorsements vs exclusions non-contradiction, premium vs components match.
5. **Match endorsements to exclusions with a fuzzy bigram overlap, not an exact string match.** "Roadside Assistance Coverage" and "Loss while using vehicle for roadside towing" never match exactly, but they share content-word bigrams. Bigrams plus a stopword list is the cheapest workable middle ground.

#### A Representative Snippet

Here is the reviewer's user content. Notice what is not in it: no extractor_messages, no thinking_block, no tool_use_id references.

```python
extraction_json = json.dumps(extracted_record, indent=2, sort_keys=True)
user_content = (
    "<source_document>\n"
    f"{source_document.strip()}\n"
    "</source_document>\n\n"
    "<proposed_extraction>\n"
    f"{extraction_json}\n"
    "</proposed_extraction>"
)
```

This is (source_document, extracted_record) and nothing else.

---

### Exercise: Independent Reviewer and Within-Policy Integration Pass

Picking up from Exercise 2, you've got extraction with retry and batch processing working. In this exercise you add the second-pass QA layer: an independent Claude reviewer (a stronger model, with no access to the extractor's prompts) plus a within-policy integration pass that catches contradictions the per-field reviewer cannot see.

#### What You're Learning Here

In this exercise you build a reviewer that is independent by construction, paired with a pure cross-field check that catches systemic errors a per-field reviewer cannot.

The mental model has two parts. First, independence is enforced by what you do not put in the prompt, not by any SDK feature. The reviewer receives only the source document and the proposed extraction. No extractor messages, no scratchpad, no `<thinking>` blocks, no tool-call ids. If your reviewer's messages list contains anything from the extractor's call, the reviewer is no longer independent. Second, per-field review catches misreads, but it does not catch field-level facts that are individually plausible and together impossible. A coverage_limit of 250000 and three endorsements each promising 100000 are each fine on their own. As a system, the policy is broken. That is what the integration pass is for.

Here is one concrete case. When an extraction has coverage_limit = 250000 and endorsements = [{"name": "Comprehensive", "limit": 150000}, {"name": "Collision", "limit": 150000}], the per-field reviewer might agree with every field. The integration check coverage_limit >= sum(endorsements.limit) returns status="fail" because 250000 < 300000. That finding becomes an input to the routing layer.

#### Now Apply It to the Policy Extraction Pipeline

Now you'll wire up the review path of the pipeline. Make independent_review(...) and integration_pass(...) work together over an extracted record, so the downstream routing layer has reviewer-disagreement and integration-failure signals to act on.

#### What You'll Build

Five functions in policy_extractor/reviewer.py. The reviewer call (build_review_messages plus independent_review), the integration orchestrator (integration_pass), and two of the three integration checks (_check_coverage_limit_vs_endorsements and _check_endorsements_vs_exclusions). The third check, _check_premium_vs_components, is given because it parallels the consistency check you wrote in Exercise 1.

#### Requirements

- build_review_messages(source_document, extracted_record) returns (messages, system) built from only those two inputs. No extractor inputs of any kind flow into the prompt.
- independent_review(...) calls the reviewer model with REVIEW_TOOL forced and parses the response into a ReviewResult whose agreements dict maps field name to a FieldAgreement with agreement, reason, and review_confidence.
- The default reviewer model (claude-sonnet-4-6) is stronger than the default extractor model (claude-haiku-4-5-20251001).
- integration_pass(extraction) runs the three cross-field checks in order and returns a list of IntegrationFindings. Skip _check_premium_vs_components when it returns None (no components or no stated premium).
- _check_coverage_limit_vs_endorsements returns a pass finding when the check is skipped or satisfied, and fail when coverage_limit < sum(endorsement.limit for endorsement in endorsements if endorsement.limit is not None).
- _check_endorsements_vs_exclusions returns fail when any endorsement name shares a content-word bigram with any exclusion clause (using the pre-built _bigrams and _STOPWORDS helpers).

#### How This Exercises Independent Review

You write the reviewer call from scratch, and you write two of the three integration checks. Your choice of what to include in the prompt is what keeps the reviewer independent. The integration checks are pure cross-field logic over the extracted record.

#### Resources

- Starter code: 03-independent-review/starter/
- REVIEW_TOOL schema, REVIEWER_SYSTEM_PROMPT, _bigrams, and _STOPWORDS are all pre-built in policy_extractor/reviewer.py. Read them before you start.
- Anthropic Messages API reference (opens in a new tab)

#### Verify

```bash
.venv/bin/pytest tests/test_us01_retry.py tests/test_us02_batch.py tests/test_us03_review.py -v
```

Target: 36 passed, 3 skipped.

#### Troubleshooting

- **The independence test fails: it finds extractor tokens in the reviewer's user content.** You are passing something from the extractor into the reviewer call. Strip the prompt down to `<source_document>` and `<proposed_extraction>` only.
- **_check_endorsements_vs_exclusions reports false positives on common words like "the" and "and".** You are not using the stopword list. Call _bigrams(...) instead of building your own token set; the helper already filters stopwords and requires content-word bigrams (pairs of adjacent non-stopword tokens longer than two characters).
- **_check_endorsements_vs_exclusions misses real contradictions.** You are doing an exact string match. The wording in real endorsements and exclusions never lines up perfectly. Use the bigram-overlap approach.
- **_check_coverage_limit_vs_endorsements is failing the "no numeric limits" test case.** When all endorsement limits are None, the sum is zero. Return pass in that case, not fail. The check skips because there is nothing to compare.

#### Stretch Challenges (Optional)

- Add a fourth integration check that verifies the deductible is less than the coverage limit. Decide what to do when either is null.
- Extend integration_pass to optionally accept a list of (check_name, check_fn) pairs, so a future module can add domain-specific checks without modifying this file.

---

### Solution: Independent Reviewer and Within-Policy Integration Pass

#### Video Transcript

By now we can extract a policy and validate it, even at batch scale. But one reading is still just one opinion. In this video, we add a second independent reader, plus a set of within-policy checks that catch contradictions a field-by-field reader would never see.

It all lives in the reviewer.py file, so let's start with the reviewer's prompt. The build_review_messages function is small on purpose, because the whole point is what we leave out. Let me add it. The reviewer sees exactly two things: the original document, and the extraction we are checking. Nothing from the extractor's prompt, its reasoning, or its tool calls comes anywhere near here — and that is what makes the review independent. The moment you add extractor context to be helpful, you have broken it.

Now the call itself, in the independent_review function. Let me add it. We build those two blocks, make one tool call, and read back a per-field judgment. For each field: does the reviewer agree or disagree? How confident is it?

Here is a deliberate choice. The reviewer runs on a stronger model than the extractor — Opus checking Sonnet's work, or Sonnet checking Haiku's work. If you used the same model for both, they would tend to make the same mistakes, and the second opinion would not really be independent.

Alongside the reviewer, we run a set of structural checks inside a single policy. Let me add the integration_pass function. This runs three checks and collects their findings. Now let me add the remaining ones.

This check makes sure the main coverage limit is at least as big as everything the endorsements promise. If the coverage is smaller, that is a contradiction.

This check looks for an endorsement and an exclusion that describe the same thing, which would mean the policy both adds and removes the same coverage. The trick is how we match them. Exact text never lines up in real policy wording. Matching any single word fires on fillers like the word "the." We compare bigrams — pairs of meaningful words — which is the cheapest match that actually works.

Let's check it now. All checks have passed. They confirm the reviewer prompt carries only the document and the extraction, the reviewer runs on the stronger model, and each integration check fires when it should.

Let's step back. We turned one model opinion into two independent ones, plus a structural check across the fields. This is what makes the next layer's decision trustworthy.

Next, we take all of these signals — the confidence, the reviewer, and the integration checks — and route each policy to auto-approve, to a human, or to a spot check.

#### Step-by-Step Solution

Let's walk through each piece in the order you built it.

##### Step 1. build_review_messages

The function returns (messages, system) where the user message is exactly two XML-style blocks: `<source_document>` and `<proposed_extraction>`. The system prompt is the pre-built REVIEWER_SYSTEM_PROMPT, which tells the model in plain English that it has no access to the extractor's reasoning.

That is the whole function. What makes this independent is what is missing: no extractor messages, no scratchpad, no tool-call ids, no `<thinking>` blocks. If you found yourself adding extractor context "for the reviewer's benefit," you broke the pattern.

##### Step 2. independent_review

You build the messages via build_review_messages, call client.create with the default reviewer model (claude-sonnet-4-6, deliberately stronger than the extractor's Haiku), tools=[REVIEW_TOOL], and tool_choice={"type": "tool", "name": "review_extraction"}. The helper _parse_field_reviews already handles the response shape; you walk its output and build a ReviewResult whose agreements dict maps field name to FieldAgreement.

##### Step 3. _check_coverage_limit_vs_endorsements

Three early returns and one comparison. If coverage_limit is None or endorsements is None, the check is skipped (returns pass with a "missing inputs" detail). If the sum of endorsement limits is zero (no numeric limits anywhere), the check is also skipped. Otherwise: coverage_limit >= endorsement_total returns pass, anything else returns fail with the comparison in the detail so a reader can see the math.

##### Step 4. _check_endorsements_vs_exclusions

You walk every (endorsement, exclusion) pair and compute `_bigrams(endorsement.name) & _bigrams(exclusion)`. Any non-empty intersection is a contradiction. Collect them; if the list is empty return pass, otherwise return fail with a detail listing each contradicting pair.

The match strategy matters. Exact string match misses almost every real contradiction because endorsement and exclusion wording never lines up. Full-text any-token overlap fires false positives on common words like "the." Bigrams of content words (with stopwords removed) is the cheapest workable middle ground. The _bigrams helper already handles the tokenization and stopword filter; you just call it.

##### Step 5. integration_pass

You run the three checks in order: coverage-vs-endorsements first, then endorsements-vs-exclusions, then premium-vs-components (which is given). Append each finding. The premium-vs-components check can return None when the data is missing, so guard that with an if.

#### Solution Code

Compare your work to the full solution in 03-independent-review/solution/. The interesting file is policy_extractor/reviewer.py.

#### How the Solution Demonstrates Independent Review

You wrote a reviewer that is independent by construction. The prompt contains only the source document and the proposed extraction, in that order, in two XML blocks. Nothing from the extractor's call leaks in. You paired it with a within-policy integration pass that catches the contradictions a per-field reviewer would never see. Together, those two layers turn the model's output from "one opinion" into "two independent opinions plus a structural check," which is what makes the routing layer's decisions trustworthy in production.

#### Common Mistakes to Avoid (Optional)

- **Passing extractor messages to the reviewer "for context."** This is the canonical way to break independence. The reviewer should never see what the extractor said about the document.
- **Using exact string match for the endorsements-vs-exclusions check.** Real policy wording never lines up perfectly. You will miss almost every real contradiction.
- **Using full-text any-token overlap.** Now you fire false positives on filler words. Bigrams of content words (with stopwords removed) is the right granularity.
- **Calling the same model for the reviewer as for the extractor.** It is technically still independent (no context leaks), but it makes correlated errors. The cost-quality split (cheap extractor, stronger reviewer) is what gives the pattern teeth.

---

### Deterministic Routing on Three Signals

#### When Confidence-Only Routing Lets the Wrong Things Through

Here's a failure that looks like success. You have an extractor with per-field confidence scores. You write a routing function: if every field is at or above 0.90 confidence, auto-approve. If anything is below, send to human review. You ship it. Three months later you find a stack of auto-approved policies where every field is at 0.99 confidence and the values are nonsense. The model hallucinated cleanly. Your reviewer caught it on the test set, but the router never asked the reviewer.

The fix is not "raise the confidence threshold." Hallucinated extractions can come out at 0.99 too. The fix is to treat the model's self-rated confidence as one signal among three. You have two others sitting right there: the reviewer's agreement and the integration pass's findings. The routing decision should be deterministic on all three together.

#### The Three Signals

The router takes three independent inputs.

**The first is field-level extractor confidence below the threshold.** Each extracted field has a self-rated confidence score. Any field below 0.90 (the default threshold) flags the extraction for human review.

**The second is reviewer disagreement.** The independent reviewer (Exercise 3) returns a per-field agreement of "agree" or "disagree". Any field marked "disagree" triggers human review, regardless of the extractor's confidence. This is the safety net against hallucinated all-0.99 extractions.

**The third is integration findings.** The integration pass (Exercise 3) returns a list of IntegrationFinding objects. Any one with status="fail" triggers human review. This is the safety net against per-field-plausible-but-structurally-broken extractions.

Routing is the conjunction of all three, not a rule over confidence alone. It is tempting to write `auto_approve if all_high_confidence else human_review` and call it done. That silently throws away the reviewer and integration signals. The deterministic rule is: auto_approve only when all three signals are clean. Any one of them flips the decision to human_review.

#### Stratified Spot-Check for Drift Detection

The auto-approve queue has a problem of its own. If the model is silently getting worse over time on umbrella.exclusions, you would not see it from the routing decisions. Everything looks "auto-approved." You need a way to spot-check the auto-approve band.

The fix is a stratified sampler. You bucket the auto-approve decisions by policy_type (auto, home, umbrella, other). From each bucket, you promote max(1, ceil(sample_pct * n)) decisions to spot_check. The max(1, ...) is important: with 2 umbrella policies and a 20% sample rate, int(0.4) gives you zero spot-checks for umbrella, and umbrella drift goes undetected. max(1, ceil(0.4)) = 1 guarantees that every stratum with at least one eligible record gets at least one spot-check.

#### Why the Calibration Report Is Sliced

You also want to know whether the model's self-rated confidence is calibrated. If the model says it is 0.95 confident, is it actually right 95% of the time? You compute that on a labeled validation set with the Brier score: the mean squared error between predicted confidence and the binary correct-or-not outcome.

An overall Brier score is useful, but it hides where things are going wrong. A model can be well-calibrated on auto.premium_amount and a disaster on umbrella.exclusions and the overall Brier looks fine. The fix is a sliced report: a 2D table of policy_type × field, each cell carrying samples, mean predicted confidence, observed accuracy, and per-cell Brier. The bad cells show up. The spot-check sampler then prioritizes those cells in the next cycle.

#### Key Steps

1. **Build a deterministic route_extraction function.** Compute fields_below, disagreements, integration_failures as three sorted lists. If any one is non-empty, the decision is human_review with a reason string listing which fired. Otherwise the decision is auto_approve.
2. **Carry all three signal sources on the RoutingDecision record.** Downstream consumers (the human reviewer UI, the spot-check sampler) need to see which signal triggered.
3. **Bucket auto-approves by policy_type for the stratified sampler.** From each bucket, promote max(1, ceil(sample_pct * len(bucket))) decisions. Use random.Random(seed) so the sample is reproducible.
4. **Build the calibration report from a (policy_type, field) bucket.** Per cell: mean predicted confidence, observed accuracy, Brier. Also report the overall Brier.

#### A Representative Snippet

Here is the route_extraction branch. The decision is the conjunction of three independent sources, not "all confidence high."

```python
if fields_below or disagreements or integration_failures:
    decision = "human_review"
else:
    decision = "auto_approve"
```

The naive "all_high_confidence" check is what the test test_ac_04_06_extractor_high_confidence_with_reviewer_disagreement catches: extractor self-rates 0.99, reviewer disagrees on one field, expect human_review. If your code returns auto_approve there, you wrote the disjunction.

---

### Exercise: Deterministic HITL Routing With Stratified Sampling and Calibration

Picking up from Exercise 3: you have extraction, batch processing, the reviewer, and the integration pass all working. This final exercise wires those signals into a deterministic routing decision and adds the drift-detection plumbing. After this, the pipeline runs end-to-end.

#### What You're Learning Here

In this exercise you make the routing decision a pure function of three independent signals: the extractor's confidence threshold, the reviewer's agreement, and the integration pass's findings. Get that right and the result is a queue an operations team can trust.

The mental model has one load-bearing rule. Routing is deterministic on the conjunction of three signals, not on confidence alone. Any one of (low confidence, reviewer disagreement, integration failure) flips the decision to human_review. The naive "auto_approve if all field confidences are high" check silently throws away the reviewer and integration signals. A hallucinated all-0.99 extraction would then sail through, which is the exact bug the routing layer exists to prevent.

On top of auto_approve, you also need to catch drift in the high-confidence band. The stratified sampler promotes a fraction of auto-approve decisions to spot_check, bucketed by policy_type. The math is max(1, math.ceil(sample_pct * n)), never round(...) or int(...). With small strata (2 umbrella policies at 20%), int(0.4) is zero and the stratum vanishes from the drift-detection net. Umbrella drift then goes undetected.

The calibration report is sliced by (policy_type, field) for the same reason an overall accuracy number can lie: a model can be well-calibrated on auto.premium_amount and a disaster on umbrella.exclusions, and the overall Brier hides it.

#### Now Apply It to the Pipeline's Routing Layer

Now you'll wire up the routing path of the pipeline. Make `policy-extractor pipeline data/policies/ --routing-out out.json` run end-to-end: extract → review → integration → route, producing one routing record per policy.

#### What You'll Build

Three functions in policy_extractor/routing.py: route_extraction, apply_stratified_spot_check, and calibration_report.

#### Requirements

- route_extraction(...) returns a RoutingDecision with decision equal to "human_review" when any of (fields_below_threshold, reviewer_disagreements, integration_failures) is non-empty, and "auto_approve" otherwise.
- The reason string lists which signal(s) fired in a deterministic order, so downstream consumers can read the trigger.
- apply_stratified_spot_check(decisions, sample_pct, seed=None) bucketed by policy_type, promotes max(1, math.ceil(sample_pct * n)) auto-approve decisions to spot_check per stratum. The random.Random(seed) keeps the sample reproducible.
- A stratum with at least one eligible record always gets at least one spot-check. No stratum is silently dropped.
- calibration_report(labels) produces a CalibrationReport with one CalibrationCell per (policy_type, field) bucket (samples, mean predicted confidence, observed accuracy, Brier) plus an overall_brier across all samples.

#### How This Exercises Deterministic HITL Routing

You write the three-signal deterministic router, the stratified sampler with the max(1, ceil(...)) clamp, and the sliced calibration report. Together they form the routing layer the rest of the pipeline feeds into.

#### Resources

- Starter code: 04-hitl-routing/starter/
- RoutingDecision, CalibrationLabel, CalibrationCell, CalibrationReport, DEFAULT_CONFIDENCE_THRESHOLD, and write_routing_decisions are pre-built.
- Brier score on Wikipedia (opens in a new tab)

#### Verify

```bash
.venv/bin/pytest tests/ -v
```

Target: 45 passed, 3 skipped.

#### Troubleshooting

- **test_ac_04_06_extractor_high_confidence_with_reviewer_disagreement fails: the test expects human_review and you returned auto_approve.** You wrote `auto_approve if all_high_confidence else human_review`. The right rule is "any one of three signals fired → human review." Confidence is one signal of three.
- **test_stratified_sampler_never_drops_small_strata fails: a stratum has zero promotions.** You used round() or int() instead of max(1, math.ceil(...)). With 2 records at 20% sample rate, int(0.4) is 0 and the stratum disappears. The fix is the max(1, ...) clamp.
- **The output order from apply_stratified_spot_check is shuffled.** You are iterating the decisions in arbitrary order. Rebuild the output list by walking the input indices in order, replacing each promoted index with a spot_check decision and passing every other index through unchanged.
- **The overall Brier is nan or behaves weirdly.** You divided by zero. Guard against an empty labels input with an early return of CalibrationReport() (already done in the stub).

#### Stretch Challenges (Optional)

- Add a per-stratum drift alert that fires when a stratum's observed accuracy drops more than 10 percentage points below its mean predicted confidence. Decide what "drift" means for your team and where the alert surfaces.
- Replace the Brier score with the log-loss formula. Compare the two reports on the same calibration set and decide which is easier to act on.

---

### Solution: Deterministic HITL Routing With Stratified Sampling and Calibration

#### Video Transcript

By now, we have an extraction, a confidence score, an independent reviewer, and a set of integration checks. In this final exercise, we turn all of that into one clear decision per policy: auto-approve, send to a human, or spot check. We add a calibration report that shows where the model's confidence can and cannot be trusted.

It all lives in the routing.py file, so let's start with that decision itself. The route_extraction function takes three signals: the per-field confidence, the reviewer's agreement, and the integration findings. Let me complete this.

Here is the whole rule in one line. If any of the three signals fires — a low confidence, a reviewer disagreement, or a failed integration check — the policy goes to a human. Otherwise, it is auto-approved. The common shortcut is to only look at confidence and approve when every field is high. But that lets a confidently wrong extraction sail straight through, even when the reviewer flagged it. All three signals get a vote.

Now the spot-check sampler, in the apply_stratified_spot_check function. Even the auto-approved pile needs a little auditing to catch drift. Let me add it. We group the auto-approved policies by type and sample a small percentage from each group. This line is the one that matters: we take the ceiling, and we floor it at one. If you used plain truncation instead, a small group — say two umbrella policies at 10% — would round down to zero, and that whole type would drop out of the audit. The max of one guarantees every type gets at least one spot check.

The last piece is the calibration_report function. It answers a sharper question: where is the model's confidence actually trustworthy? Let me add it. Here, we slice the result by policy type and field. For each cell, we compute the model's average confidence, its real accuracy, and a Brier score, which is just the squared error between the two. And the slicing is the whole point. An overall score can look great while hiding one terrible cell, like exclusions on umbrella policies. Splitting it by type and field makes that bad cell visible, which is exactly the drift the spot-check sampler is there to catch.

Let's run the whole test suite now, because this is the last piece. All checks have passed. The entire pipeline is now complete.

If you want to see it all working together, you can run the full pipeline on the bundled policies with an Anthropic API key. Now this is extracting and validating each renewal. This gets a second opinion, runs the integration checks, and writes one routing decision per policy into a single JSON file, ready to hand to the operations team. The execution has completed, and you can see the summary here. The output JSON file is also available in the same directory with further details.

Let's step back and look at the whole thing. We built a pipeline that takes messy document text, pulls out structured data, retries the recoverable mistakes, and escalates the impossible ones. It runs a whole month through batching at half the cost. It gets an independent second reading, and routes every policy to the right queue with a recorded reason.

You now have a production-shaped pipeline that an operations team could actually run.

#### Step-by-Step Solution

Let's walk the three functions in order.

##### Step 1. route_extraction

The function takes the extraction, the review result, the integration findings, and a confidence threshold. It computes three sorted lists: fields_below, disagreements, integration_failures. The decision rule is one line: if any of those three is non-empty, the result is human_review; otherwise auto_approve.

The reason string lists which signal(s) fired in a deterministic order (fields_below first, then reviewer, then integration), so downstream consumers can read the trigger without parsing free text. The RoutingDecision carries all three signal sources plus a confidence_summary copy of the extractor's per-field confidence.

The model's self-rated confidence is just one of three independent signals. A hallucinated all-0.99 extraction with a reviewer disagreement should still land in human review. The "any one fires → human review" rule is what makes that determinism explicit.

##### Step 2. apply_stratified_spot_check

The function takes a list of routing decisions and a sample percentage. It buckets the auto-approve decisions by policy_type, keeping the original index so the output list can be rebuilt in order. For each non-empty bucket: `k = max(1, math.ceil(sample_pct * n))`, then `rng.sample(indices, min(k, n))` to pick the spot-check indices.

The clamp max(1, math.ceil(...)) is the key. With int(), a stratum of two umbrella policies at 20% gives you int(0.4) = 0 and the stratum disappears from the drift-detection sample. Umbrella drift then goes undetected. max(1, math.ceil(...)) guarantees that every stratum with at least one eligible record gets at least one spot-check.

The output walk is straightforward: for each index, either pass through the original decision or build a new RoutingDecision with decision="spot_check" and reason="stratified drift-detection sample" (preserving the other fields).

##### Step 3. calibration_report

You bucket the labels by (policy_type, field). Per bucket: sample count, mean predicted confidence, observed accuracy, Brier score (mean squared error between predicted confidence and the 0/1 outcome). Per CalibrationReport: the bucket dict plus an overall_brier across all samples.

The reason the report is sliced is the same reason an overall accuracy can lie. A model can be well-calibrated on auto.premium_amount and a disaster on umbrella.exclusions, and the overall Brier hides it. The sliced cells make the bad ones visible.

#### Solution Code

Compare your work to the full solution in 04-hitl-routing/solution/. The interesting file is policy_extractor/routing.py.

#### How the Solution Demonstrates Deterministic HITL Routing

You wrote a deterministic router that takes three independent signals and produces one of three decisions, with a reason string that names the trigger. You wrote a stratified sampler with the max(1, ceil(...)) clamp that protects small strata from disappearing. And you wrote a sliced calibration report that catches per-cell mis-calibration the overall number would hide. Together those three components turn the model's self-rated confidence from "one number to trust or not" into "an input alongside reviewer agreement, integration findings, and a drift-detection sample." That is what makes the operations queue trustworthy.

#### Common Mistakes to Avoid (Optional)

- **`auto_approve if all_high_confidence else human_review`.** The shortcut that silently ignores the reviewer and integration signals. A hallucinated all-0.99 extraction sails through. The right rule is "any one of three signals fired → human review."
- **Using int() or round() for the stratum sample size.** Small strata silently zero out and drift in those buckets goes undetected. Use max(1, math.ceil(sample_pct * n)).
- **Using log-loss or confidence intervals instead of the Brier score.** Both are valid choices and both will pass the calibration test on a normal dataset, but they produce numbers that are harder to read at a glance. Brier is squared error against the 0/1 outcome; a Brier of 0.04 reads directly as 0.04 mean squared error in confidence space, comparable across cells. Log-loss and CIs need extra interpretive work and they will not jump out at a reviewer as "this cell is much worse than the overall number."
- **Writing the calibration report as a single overall number.** Slicing by (policy_type, field) is what makes a bad cell visible. An overall-good Brier can hide a 60%-accuracy umbrella.exclusions bucket.

---

## LESSON 8: Investigating Supply Chain Risk with Multi-Source Synthesis

### Introduction to Investigating Supply Chain Risk

#### Your Job

A procurement lead at Meridian Components asks you a simple question: is our key supplier slipping? You go looking and find a mess. The supplier's own audit report says on-time delivery is 95%. Your shipping logistics extract says 78% for the same quarter. Internal quality records show a defect spike, and a news article mentions a port strike.

Your job as the platform engineer is not to pick a number. It is to hand the procurement lead a briefing they can act on: what the evidence agrees on, where it disagrees, and what is missing. In this project you build that system. You walk away with a working evidence-synthesis tool, the kind data and platform teams reach for whenever they have to combine vendor self-reports, internal telemetry, and outside news into one decision-ready document.

#### In this project, you'll learn how to:

- Capture every source, whatever its format, as a dated claim that carries where it came from.
- Turn a pile of claims into an honest briefing that retrieves related evidence, annotates conflicts without picking a winner, and escalates on explicit criteria.
- Keep the investigation running when a source fails by propagating structured errors and annotating the gap instead of aborting.

By the end, you'll be able to build a production-ready multi-source synthesis pipeline, and carry the same habits into any setting where evidence disagrees and a wrong call does real damage: vendor risk, fraud review, incident triage, market intelligence.

#### What You'll Build

A Python command-line tool, supply-chain-investigate, that reads four differently-formatted evidence sources about a supplier, stores every finding with its provenance, and produces an executive briefing split into three honest sections: Well-Established, Contested, and Incomplete. When a source is unavailable, the tool degrades gracefully and flags high-impact gaps for a human to look at.

#### How the Project Unfolds

You build the system across three exercises. Each exercise picks up where the exercise before it left off, and each leaves the project runnable with its tests passing.

| Exercise | What you add |
|----------|--------------|
| 1. One Claim Format for Every Source | The Claim model and the four readers that turn JSON, CSV, SQLite, and news prose into one dated, provenance-carrying format. |
| 2. From Claims to an Honest Briefing | The shared vector store and the synthesis step: cross-source retrieval, conflict annotation, coverage sections, and explicit escalation. |
| 3. When a Source Goes Dark | The structured-failure path and the coordinator that recovers locally, so one unreachable source degrades the briefing instead of aborting it. |

By the end of Exercise 3 you have the full project: the same system you saw in the video.

#### What You'll Have at the End

- A runnable supply-chain-investigate CLI that prints a briefing for a supplier.
- A provenance-preserving claim model and four source readers that all converge on it.
- A shared vector store, a conflict-annotating synthesis step, and a resilient coordinator, all covered by passing tests.

#### Resources

- Starter code for Exercise 1: 01-claim-readers/starter/
- The Meridian source corpus and recorded news fixtures ship with the starter, so everything runs offline with no API key.

---

### Developing Your Intuition About Conflicting Evidence

Start with the moment that makes this project interesting.

You have two credible sources reporting the same thing. The supplier's audit says 95% on-time delivery. The shipping logistics say 78%. Same supplier, same quarter. What should your system do?

The tempting move is to resolve it. Average the two into 86.5%. Or decide the logistics data is "more objective" and throw the audit away. Both moves feel like progress, because they hand back a single clean number. But both moves quietly destroy information. The procurement lead never learns that the supplier's self-reported number is rosier than the shipping record. That gap is often the most useful thing in the room.

So the rule this project is built on is: **annotate, don't arbitrate.** When sources disagree, you keep every value, attach its source and its date, and present the disagreement plainly. You are not the judge. You are the analyst who lays the evidence out so a human can judge well.

The same rule shows up everywhere in the system. When a news article mentions a supplier name that could match two different companies, you do not guess which one. You flag it and ask for an identifier. When a source is unreachable, you do not pretend it returned nothing. You say it was unavailable. Honest about agreement, honest about disagreement, honest about gaps.

---

### One Claim Format for Every Source

Your evidence arrives in four different formats. The audit is structured JSON. The logistics extract is a CSV of shipment rows. The quality records live in a small SQLite table. The news is plain prose. If you let each format flow downstream as-is, every later step has to know about every source format, and provenance gets lost in the handoffs.

The fix is one shared format that every source converges on. Here that format is a Claim: a single finding that carries its own provenance. A claim knows what it says, what evidence backs it, which source it came from, what date that source is good as of, and how confident the reader was. A claim also carries a metric_id so that claims about the same quantity can be grouped later, even when they come from different sources.

Two design choices make this format trustworthy:

- **Provenance is required, not optional.** A claim cannot exist without a source and a valid source_date. If you make the date optional, an undated claim eventually slips through and the briefing loses its temporal context. So the model enforces it: construct a claim without a real date and it raises before it can do any damage.
- **The reader reports outcomes as values, not exceptions.** Each reader returns a ReaderResult that says whether the read succeeded. A readable source that simply had nothing to report returns ok=True with an empty claim list. That is different from a source you could not open at all, which you'll handle later. An empty result is not a failure.

One more habit to name early: when a source is ambiguous, the reader does not guess. If a news article names a supplier that could be two different companies, the reader flags the claim with a needs_identifier marker and lists the candidates, rather than silently picking one.

#### The Claim Model

Here is the format every reader produces. Notice that source_date is a real date type with no default, so it is mandatory, and confidence is constrained to the range 0.0 to 1.0.

```python
class Claim(BaseModel):
    model_config = ConfigDict(frozen=True)

    claim: str
    evidence: str
    source: str
    source_date: date
    confidence: float = Field(ge=0.0, le=1.0)
    metric_id: str
    value: float | None = None
    unit: str | None = None
    needs_identifier: bool = False
    candidates: tuple[str, ...] = ()
```

And here is the pattern a reader follows: open the source, map its contents into Claims, and wrap them in a ReaderResult. This is the JSON audit reader, the simplest of the four.

```python
def read_audit(path: str | Path) -> ReaderResult:
    doc = json.loads(Path(path).read_text())
    report_date = date.fromisoformat(doc["report_date"])
    claims = [
        Claim(
            claim=m["statement"],
            evidence=f"{m['label']}: {m['value']} {m['unit']} ({doc['period']})",
            source="supplier_audit",
            source_date=report_date,
            confidence=0.9,
            metric_id=m["metric_id"],
            value=float(m["value"]),
            unit=m["unit"],
        )
        for m in doc["metrics"]
    ]
    return ReaderResult(source="supplier_audit", ok=True, claims=claims)
```

The CSV, SQLite, and news readers do the same job over different inputs. The news reader is the only one that calls a language model: it hands the article prose to an extractor that returns structured claim dicts, using a prompt that states the goal and the output format rather than step-by-step parsing rules.

---

### Exercise: One Claim Format for Every Source

Starting point: the bootstrap scaffold gives you the project skeleton, the Meridian source files under data/meridian/, the recorded news fixtures so you can run offline, and the CSV, JSON, and SQLite parsing helpers. You write the claim model and the readers.

You are the platform engineer at Meridian Components. Before you can compare or synthesize anything, every source has to speak the same language. In this exercise you build that language: the Claim model and the four readers that turn the audit JSON, the logistics CSV, the quality SQLite table, and the news prose into claims.

#### What You'll Build

A Claim model that carries its own provenance, and four readers (read_audit, read_logistics, read_quality, read_news) that all return ReaderResults of those claims.

#### Requirements

- A Claim carries claim, evidence, source, source_date (a required, valid date), confidence (validated to the range 0.0–1.0), and a metric_id. Constructing a claim without a valid date or with an out-of-range confidence raises.
- All four readers return a ReaderResult and converge on list[Claim]. The audit reader carries the report date, the logistics reader derives its metrics and date from the shipment rows, the quality reader reads the SQLite table, and the news reader extracts claims from prose via the provided extractor.
- A source that is readable but has no relevant content returns ok=True with claims == []. This valid empty result is not an error.
- When the news extraction surfaces an ambiguous supplier match, the resulting claim is flagged with needs_identifier=True and carries the candidate names. The reader does not pick one.

#### What This Proves

Meeting these requirements proves you can design one provenance-carrying intermediate representation that decouples every downstream step from the format of the original source.

#### Resources

- Starter code: 01-claim-readers/starter/
- The `# TODO:` markers in models.py, readers.py, and news_extraction.py show you every place to write code.

> Code is displayed in the workspace for learning purposes only. Due to the resources required for this exercise, please git-clone the course exercise repo into the Vocareum Claude Code Workspace to run the code for this exercise.

#### Verify

From the project root:

```bash
.venv/bin/pytest tests/test_readers.py -q
```

All reader tests should pass, including the checks that every claim carries a source and a valid date, and that the ambiguous article sets needs_identifier.

#### Troubleshooting

- **A Claim you expected to build raises a validation error.** Check the source_date. The reader must parse the source's raw date string into a real date (for example with date.fromisoformat(...)) before passing it in. A missing or malformed date is meant to raise.
- **The news reader returns nothing for the unrelated article.** That is correct. The extractor returns an empty list for an off-topic article, and the reader passes that through as a valid empty ReaderResult.

#### Going further (optional)

The four readers repeat a similar try-to-read-then-wrap pattern. Without breaking the tests, see if you can factor the shared "file not found" handling so each reader focuses only on mapping its own source into claims.

---

### Solution: One Claim Format for Every Source

#### Step-by-Step Solution

Start with the model, because everything converges on it. The Claim is a frozen Pydantic model. Two fields do the load-bearing work: source_date is typed as a date with no default, so it is required, and confidence is constrained with Field(ge=0.0, le=1.0). Together they guarantee that an undated or impossibly-confident claim cannot exist. The candidates field is a tuple rather than a list, because a frozen model has to be hashable and a list is not.

```python
class Claim(BaseModel):
    model_config = ConfigDict(frozen=True)
    claim: str
    evidence: str
    source: str
    source_date: date
    confidence: float = Field(ge=0.0, le=1.0)
    metric_id: str
    value: float | None = None
    unit: str | None = None
    needs_identifier: bool = False
    candidates: tuple[str, ...] = ()
```

Then the readers, one per source format. Each reader parses its input and maps it into claims. The logistics reader is the interesting one: it does not have pre-computed metrics, it derives them from the shipment rows.

```python
on_time = sum(1 for r in rows if r["on_time"].strip().lower() == "true")
on_time_rate = round(100.0 * on_time / len(rows), 1)
```

This is where the 78% comes from, and it is why it can honestly disagree with the audit's self-reported 95% later.

The news reader flags ambiguity instead of resolving it. It calls the extractor, then builds claims that carry the extractor's needs_identifier flag and candidate list straight through:

```python
needs_identifier=bool(d.get("needs_identifier", False)),
candidates=tuple(d.get("candidates", []) or ()),
```

And every reader returns a ReaderResult. A readable-but-empty source returns ok=True, claims=[]. The reader never raises to signal "nothing found".

Compare your work to the full solution in 01-claim-readers/solution/.

> Code is displayed in the workspace for learning purposes only. Due to the resources required for this exercise, please git-clone the course exercise repo into the Vocareum Claude Code Workspace to run the code for this exercise.

#### What You Just Proved

You built one intermediate representation every later step can rely on: whether a fact started as JSON, CSV, a database row, or a sentence in an article, it now carries its own source, date, and groupable metric. Because provenance is attached at the reader boundary and enforced by the model, provenance cannot get lost downstream — the same move you make any time you combine messy real-world sources.

---

### From Claims to an Honest Briefing

You now have a pile of claims from four sources. A briefing turns that pile into something a procurement lead can act on. It does three jobs: find claims that are about the same thing, classify how well-supported each one is, and present conflicts honestly.

Finding related claims needs more than string matching. One source calls a metric defect_rate and another calls it defect_rate_ppm. A plain dictionary keyed on the exact string would file those as two unrelated metrics. So claims go into a shared vector store first. A vector store holds each claim as a list of numbers that stands for its meaning. Each claim is embedded from its text, and semantic search retrieves near-neighbours across sources. Semantic search finds claims with similar meaning, not just matching words. That is how the grouping step catches near-duplicate metric names that mean the same thing.

Classifying is where you hold the line on annotate, don't arbitrate. Group the claims by metric, then look at the values:

- Two or more sources that agree within a tolerance: **Well-Established**.
- Two or more sources that disagree: **Contested**, and you keep every value with its source and date. No average, no preferred source.
- A metric you expected to assess but no usable source covers: **Incomplete**.

Here is the case from your earlier reflection. A metric that only one source reports is not Incomplete and not Contested. Nothing contradicts it, so it lands in Well-Established, but it carries a "single source only" coverage badge so the reader sees at a glance that it is not backed up. A lone source is not a gap. It is a finding with thin support, and the badge is how you say that honestly.

Escalation runs on explicit rules, never on a vibe. A finding gets flagged for human review when a high-impact metric is Contested, when a high-impact metric is Incomplete, or when a claim has the needs_identifier flag from an ambiguous match. Notice what is not on that list: the model's confidence score and the sentiment of the news. A low-confidence single-source finding does not escalate. Escalation is a policy decision you can defend, so you write it as criteria, not read from a number.

#### Annotate, Don't Arbitrate, in Code

Conflict detection is a simple relative-tolerance check. Values within 10% of each other are treated as agreeing; beyond that, the metric is contested.

```python
REL_TOL = 0.10  # values within 10% are treated as agreeing

def _disagree(values: list[float]) -> bool:
    lo, hi = min(values), max(values)
    denom = max(abs(lo), abs(hi), 1e-9)
    return (hi - lo) / denom > REL_TOL
```

When a group is contested, the renderer lists every value with its source. It never collapses the values.

```python
out.append("- Reported values by source:")
for c in numeric:
    unit = f" {c.unit}" if c.unit else ""
    out.append(f"    - {c.value}{unit} — {c.source} (as of {c.source_date})")
```

That is how both 95% and 78% end up in the briefing, each dated and attributed, and 86.5% never appears.

---

### Exercise: From Claims to an Honest Briefing

Picking up from Exercise 1: your four readers now produce uniform, provenance-carrying claims. This exercise turns that pile of claims into the briefing itself.

The procurement lead does not want a list of claims. They want a briefing that separates what is solid from what is contested from what is missing, and that tells them where to look first. In this exercise you build the shared memory and the synthesis step that produce the briefing.

#### What You'll Build

A SharedMemory vector store with semantic retrieval, and the synthesis functions that group claims by metric, classify each group, annotate conflicts, and assemble a three-section Briefing with escalation flags.

#### Requirements

- SharedMemory.add_claims embeds each claim and stores its full provenance, so a retrieved claim round-trips back with its source, date, and confidence intact. search and related_to return claims ranked by semantic similarity.
- group_by_metric clusters claims that share a metric, and uses retrieval to merge near-duplicate metric names that mean the same thing.
- Classification produces exactly three sections. A contested group keeps every conflicting value with its source and date and emits no averaged or single resolved value. A single-source finding is Well-Established with a "single source only" badge.
- Content renders appropriately: logistics as a Markdown table, news as prose, metric comparisons as a structured list.
- Escalation fires only on the explicit criteria (high-impact Contested, high-impact Incomplete, or needs_identifier), never on confidence or sentiment.

#### What This Proves

Meeting these requirements proves you can synthesize disagreeing evidence into a coverage-honest briefing without ever crossing the line into arbitrating the answer.

#### Resources

- Starter code: 02-memory-briefing/starter/
- The `# TODO:` markers in memory.py and synthesis.py mark every spot to write code.

> Code is displayed in the workspace for learning purposes only. Due to the resources required for this exercise, please git-clone the course exercise repo into the Vocareum Claude Code Workspace to run the code for this exercise.

#### Verify

From the project root:

```bash
.venv/bin/pytest tests/test_memory.py tests/test_synthesis.py -q
```

These confirm that retrieval surfaces cross-source claims, that both 95% and 78% appear under Contested with no average, and that escalation ignores the confidence score.

#### Troubleshooting

- **The first run hangs for a while before any test passes.** The first time you construct a SharedMemory, the local embedding model (all-MiniLM-L6-v2, about 90 MB) downloads to your machine. "Local" does not mean instant on the first run. It is cached afterward, so later runs are fast. Let the first one finish.
- **A second SharedMemory raises "Collection already exists".** The in-process Chroma client keeps one system per process, so two stores that share a fixed collection name collide. Give each store instance a unique collection name.
- **A retrieved claim comes back missing its date or confidence.** Store the full claim in metadata as JSON and rehydrate it on retrieval. Chroma metadata values can only be simple scalars, so the date has to be stored as a string, not a date object.

#### Going further (optional)

The 10% relative tolerance for "agreement" is a policy choice. Try a stricter and a looser tolerance and watch which metrics move between Well-Established and Contested. Where would you set it for a real procurement decision, and why?

---

### Solution: From Claims to an Honest Briefing

#### Step-by-Step Solution

**Shared memory stores provenance, not just text.** add_claims embeds each claim's text for semantic search, but it also serializes the whole claim into metadata as JSON. Chroma metadata only accepts simple scalars, so the date is stored as an ISO string. On retrieval the claim is rehydrated from that JSON, so source, date, and confidence come back intact.

```python
metas.append({
    "source": c.source,
    "metric_id": c.metric_id,
    "source_date": c.source_date.isoformat(),
    "confidence": c.confidence,
    "claim_json": c.model_dump_json(),
})
```

Each store also uses a unique collection name per instance, because the in-process client keeps one system per process and a fixed name would collide.

**Grouping leans on retrieval for the hard cases.** Exact metric matches always group. Then, for each claim, related_to pulls its semantic neighbours, and two claims merge when their metric names share at least two tokens. That is what unifies defect_rate and defect_rate_ppm without hard-coding either name.

**Classification keeps disagreement visible.** A group with two or more disagreeing numeric values is Contested and every value is rendered with its attribution. A single source is Well-Established with a "single source only" badge. Tracked metrics with no source become Incomplete.

**Escalation is a short, explicit rule set:**

```python
if any(c.needs_identifier for c in claims):
    return True, "ambiguous supplier identity — request an identifier"
if metric_id in HIGH_IMPACT and classification == CONTESTED:
    return True, "high-impact metric is contested across sources"
if metric_id in HIGH_IMPACT and classification == INCOMPLETE:
    return True, "high-impact metric has no usable source"
return False, ""
```

Nowhere does it read confidence. Compare your work to the full solution in 02-memory-briefing/solution/.

> Code is displayed in the workspace for learning purposes only. Due to the resources required for this exercise, please git-clone the course exercise repo into the Vocareum Claude Code Workspace to run the code for this exercise.

#### What You Just Proved

You turned disagreeing evidence into a briefing that is honest three ways at once: it corroborates with semantic retrieval rather than string matching, keeps every conflicting value instead of resolving it, and escalates on rules a human can audit instead of a model's confidence. That is what makes the output decision-ready — a procurement lead can trust both what the briefing asserts and what it admits it does not know.

---

### When a Source Goes Dark

Real investigations run on imperfect inputs. The logistics extract times out. The quality database is locked. A news URL stops resolving. The question is what your system does when that happens. The wrong answer is to let one unreachable source throw an exception that aborts the whole run, so the procurement lead gets nothing instead of a partial picture.

The principle here is **errors are values, not exceptions at the source boundary.** A reader that hits trouble does not raise. It returns a ReaderResult with ok=False and a structured FailureContext that records the failure type, what was attempted, any partial results gathered before the failure, and alternative approaches. The coordinator reads that result and recovers locally: it proceeds on the sources that did work, annotates the gap in the briefing, and only ever vectorizes successful claims so the store never fills with non-findings.

One point surprises people. When the logistics source times out, not every logistics metric vanishes from the briefing. A metric that only logistics reports, like the late shipment count, becomes an Incomplete gap that cites the timeout. But a metric that the audit also reports, like on-time delivery, does not disappear. It simply degrades to single-source coverage. The gap is scoped to what the failed source alone provided, not to everything it touched.

This is also where the empty-versus-failure distinction from Exercise 1 pays off. A source that was readable but had nothing to say does not create a gap. A source that could not be read does. Treating those two the same would either invent gaps that are not real or hide gaps that are.

#### Recovery in Code

The logistics reader simulates a timeout by returning partial results inside a FailureContext, rather than raising.

```python
if fail_after is not None and fail_after < len(rows):
    partial = _logistics_claims(rows[:fail_after]) if fail_after > 0 else []
    return ReaderResult(
        source=LOGISTICS,
        ok=False,
        error=FailureContext(
            failure_type="timeout",
            attempted=f"read {len(rows)} shipment rows from {path}",
            partial_results=partial,
            alternatives=["retry the 3PL extract",
                          "proceed with available sources and annotate the gap"],
        ),
    )
```

The coordinator then keeps only successful claims, records which sources were unavailable, and maps a failed source's exclusive metrics to gaps:

```python
ok_claims = [c for r in results if r.ok for c in r.claims]
for r in results:
    if r.ok or r.error is None:
        continue
    unavailable_sources.append(f"{r.source} unavailable ({r.error.failure_type})")
    for metric_id in EXCLUSIVE_METRICS.get(r.source, ()):
        if metric_id not in present:
            unavailable[metric_id] = f"{r.error.failure_type} reading {r.source}"
```

---

### Exercise: When a Source Goes Dark

Picking up from Exercise 2: you can build the briefing when every source cooperates. This exercise makes the investigation survive a source that does not, and wires the whole pipeline together.

A source will fail in production. Your final job is to make that a managed event instead of a crash. In this exercise you give the logistics reader a structured failure path and write the coordinator that runs every reader, recovers from failures locally, and builds the briefing either way.

#### What You'll Build

The timeout path in read_logistics that returns partial results inside a FailureContext, and the investigate coordinator that sequences the readers, recovers from failures, annotates gaps, and writes only successful claims to shared memory.

#### Requirements

- When the logistics source times out, the reader returns ok=False with a populated FailureContext (failure type, what was attempted, partial results, alternatives). It does not raise.
- A single source failure never aborts the run. The coordinator still executes the other readers and produces a briefing.
- A failed source's exclusive metric is reported under Incomplete, citing the failure. A metric another source also reports degrades to single-source instead of vanishing.
- Only successful claims are written to shared memory. Partial results from a failed read are not vectorized.
- The briefing states which sources were unavailable.

#### What This Proves

Meeting these requirements proves you can propagate structured errors and recover locally, so one unreachable source degrades the briefing instead of destroying it.

#### Resources

- Starter code: 03-resilient-coordinator/starter/
- The `# TODO:` markers in readers.py (the timeout path) and coordinator.py mark every spot to write code.

> Code is displayed in the workspace for learning purposes only. Due to the resources required for this exercise, please git-clone the course exercise repo into the Vocareum Claude Code Workspace to run the code for this exercise.

#### Verify

From the project root, run the full suite, since this exercise completes the project:

```bash
.venv/bin/pytest tests/ -q
```

Then watch the recovery happen end to end:

```bash
.venv/bin/supply-chain-investigate meridian --offline --simulate-timeout
```

The briefing should still print, with the logistics-only metric under Incomplete and a note that logistics was unavailable.

#### Troubleshooting

- **A timeout aborts the run instead of degrading it.** The reader must return a ReaderResult with ok=False, not raise. The coordinator recovers from a value it receives, not from an exception it has to catch.
- **A metric you expected to keep disappears after the timeout.** Only metrics the failed source alone provides should become gaps. Check that you build the gap set from the source's exclusive metrics, and only for metrics no surviving source reported.

#### Going further (optional)

The coordinator runs the readers in sequence. If these were real network sources, which parts could run concurrently, and what would you have to be careful about when writing their results into the one shared store?

---

### Solution: When a Source Goes Dark

#### Step-by-Step Solution

**The reader returns its failure as a value.** When fail_after is set and the row count exceeds it, read_logistics computes whatever partial results it managed to gather and packs them into a FailureContext alongside the failure type and alternatives. It returns ok=False. It never raises, so nothing upstream has to wrap it in a try/except.

**The coordinator recovers locally.** It runs all four readers, then keeps only the claims from successful reads:

```python
ok_claims = [c for r in results if r.ok for c in r.claims]
```

For each failed reader it records an "unavailable" note, and it maps the source's exclusive metrics to gaps, but only for metrics no surviving source reported. That is the rule that keeps on-time delivery alive (the audit still has it) while turning the late shipment count into an Incomplete gap.

```python
for metric_id in EXCLUSIVE_METRICS.get(r.source, ()):
    if metric_id not in present:
        unavailable[metric_id] = f"{r.error.failure_type} reading {r.source}"
```

**Only successful claims reach the store.** mem.add_claims(ok_claims) runs on the filtered list, so partial results from a failed read are never vectorized and the store stays clean.

Compare your work to the full solution in 03-resilient-coordinator/solution/. This is the complete project: running pytest tests/ should now pass the whole suite.

> Code is displayed in the workspace for learning purposes only. Due to the resources required for this exercise, please git-clone the course exercise repo into the Vocareum Claude Code Workspace to run the code for this exercise.

#### What You Just Proved

You made failure a structured value instead of a crash: a source can go dark and the procurement lead still gets a briefing, one explicit about what it could not reach and careful not to invent gaps that are not real. Treating errors as values, recovering locally, and scoping gaps to exactly what was lost is what separates a demo from a tool people can rely on when the inputs break.

---

### Supply Chain Risk Investigation Review

You started with four sources that disagreed and a procurement lead who needed an answer. You finished with a working system that gives them an honest one. Look back at what you built and proved you can do:

- **One claim format for every source.** You designed a provenance-carrying claim with a required date, and wrote four readers that converge on it, so no source-specific format leaks downstream and an empty read is never confused with a failure.
- **An honest briefing from a pile of claims.** You stood up a vector store for cross-source retrieval, then synthesized a three-section briefing that annotates conflicts instead of arbitrating them and escalates on explicit criteria rather than a confidence score.
- **Resilience when a source goes dark.** You made failure a structured value and wrote a coordinator that recovers locally, scoping each gap to exactly what was lost so one unreachable source degrades the briefing instead of destroying it.

The through-line is restraint. The system is most useful exactly where it refuses to overstep: it does not average away a disagreement, it does not guess an ambiguous identity, and it does not hide a gap. That is the habit to carry into any system that has to act on messy, partial, real-world evidence.

---

## LESSON 9: Project — Agent Evaluation and Observability with Claude

### Project Overview

In this course you built three systems that give Claude work that must be right:

- a validated, routed insurance-policy extraction pipeline
- a resilient two-pass mortgage-document extraction system
- a provenance-preserving supply-chain risk investigation

In this project you set up all three systems, run them, break them on purpose, and explain why they behave the way they do. You write no new code. You run the systems and back up their design with your own evidence.

#### What You'll Do

- **Reproduce** — install each system and run its full test suite and static checks
- **Run** — execute each system end to end on its bundled data and save what it produces
- **Perturb** — break one input per system and record what the safeguard does
- **Reflect** — answer a short brief, grounding every answer in your own run

#### What You'll Submit

- An **evidence pack** — test output, static-check output, and end-to-end runs for all three systems, plus the artifacts they generate (routing decisions, structured extractions, an executive briefing)
- A **perturbation log** — one experiment per system
- A completed **reflection brief**

#### Graded On

- Evidence that all three systems build, run, and pass their checks
- A reflection where every answer cites a real artifact from your run, not a general description

#### Resources

- The three reference systems (each with a README, spec/, and tests)
- The reflection brief and evidence-pack layout in starter/
- Messages API (opens in a new tab) · Message Batches API

---

### Environment Setup

#### Prerequisites

- Python 3.11+ (`python3 --version`)
- A terminal and git
- ~300 MB free disk (the supply-chain system downloads a ~90 MB embedding model on first run)

#### API Access

Most work runs offline with no key:

- All three test suites replay recorded responses
- Mortgage runs offline with `--mode replay`
- Supply chain runs offline with `--offline`
- The calibration report is pure Python

One run uses the live API — the policy pipeline command. The course workspace gives you access. Set up your key by following the course's API-key guidance.

⚠️ **No API access?** Use the offline fallback in the Instructions — the policy test suite demonstrates the same routing behavior.

#### Local Machine Instructions

Set up each project in its own virtual environment. Run from inside each project folder:

```bash
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"
```

Verify each one:

```bash
# policy pipeline
.venv/bin/pytest tests/ -v

# mortgage
.venv/bin/pytest tests/ -v
.venv/bin/mypy mortgage_extractor/
.venv/bin/ruff check mortgage_extractor/ tests/

# supply chain
.venv/bin/pytest tests/ -q
.venv/bin/mypy supply_chain_risk/
.venv/bin/ruff check supply_chain_risk/ tests/
```

**Windows:** drop the `.venv/bin/` prefix and use `.venv\Scripts\`.

Optional live runs only:

```bash
export ANTHROPIC_API_KEY=sk-ant-...
```

#### Workspace Instructions

The three project folders and Python 3.11+ are already here. Still create a venv per project.

- **Offline first** — run the suites and the `--offline` investigation with no key
- First supply-chain run downloads the embedding model; let it finish
- **Capture as you go** — tee each run into your evidence pack:

```bash
.venv/bin/pytest tests/ -v | tee 01-policy-pipeline/tests.txt
```

#### Verify Your Setup

From each project folder:

```bash
.venv/bin/pytest tests/ -q
```

All suites should pass (the policy pipeline reports 45). Without a key, one live test is skipped. Skipped is not failed.

---

### Instructions

Do four phases for all three systems: reproduce, run, perturb, reflect. Capture each run into your evidence pack (`| tee <path>`). Run from each project folder using its `.venv`. Windows: use `.venv\Scripts\`.

#### System 1 — validated, routed pipeline

```bash
.venv/bin/pytest tests/ -v
.venv/bin/mypy policy_extractor/
.venv/bin/ruff check policy_extractor/ tests/
.venv/bin/policy-extractor pipeline data/policies/ --routing-out routing_decisions.json --seed 42
```

**No API access?** Capture `.venv/bin/pytest tests/test_us04_routing.py -v` instead of the live run.

#### System 2 — schema-enforced two-pass extraction

```bash
.venv/bin/pytest tests/ -v
.venv/bin/mypy mortgage_extractor/
.venv/bin/ruff check mortgage_extractor/ tests/
.venv/bin/mortgage-extract fixtures/documents/appraisal_informal_sqft.txt --mode replay
.venv/bin/mortgage-extract fixtures/documents/income_missing_bonus.txt --mode replay
.venv/bin/mortgage-extract fixtures/documents/income_sum_mismatch.txt  --mode replay
```

Each fixture exercises one safeguard: unit normalization, a missing field returned as null, and a line-item sum that fails the consistency check.

#### System 3 — multi-source synthesis

```bash
.venv/bin/pytest tests/ -q
.venv/bin/mypy supply_chain_risk/
.venv/bin/ruff check supply_chain_risk/ tests/
.venv/bin/supply-chain-investigate meridian --offline
.venv/bin/supply-chain-investigate meridian --offline --simulate-timeout
```

The first run produces the briefing; the second forces a source to fail.

#### Verify Your Runs

**System 1.** Test suite: 45 passing. The pipeline run writes routing_decisions.json and prints auto_approve / human_review / spot_check counts.

Generate the calibration report (pure Python, no API):

```bash
.venv/bin/python - <<'PY'
from policy_extractor.routing import CalibrationLabel, calibration_report
labels = [
    CalibrationLabel(policy_id="POL-1", policy_type="auto",     field="premium_amount", predicted_confidence=0.95, correct=True),
    CalibrationLabel(policy_id="POL-2", policy_type="auto",     field="premium_amount", predicted_confidence=0.95, correct=True),
    CalibrationLabel(policy_id="POL-3", policy_type="auto",     field="premium_amount", predicted_confidence=0.95, correct=True),
    CalibrationLabel(policy_id="POL-4", policy_type="umbrella",  field="exclusions",     predicted_confidence=0.93, correct=False),
    CalibrationLabel(policy_id="POL-5", policy_type="umbrella",  field="exclusions",     predicted_confidence=0.93, correct=False),
    CalibrationLabel(policy_id="POL-6", policy_type="home",     field="deductible",     predicted_confidence=0.90, correct=True),
]
report = calibration_report(labels)
for (ptype, fname), cell in sorted(report.cells.items()):
    print(f"{ptype:9} {fname:15} n={cell.samples} conf={cell.mean_predicted_confidence:.2f} "
          f"acc={cell.observed_accuracy:.2f} brier={cell.brier_score:.3f}")
print(f"OVERALL brier={report.overall_brier:.3f}")
PY
```

Expect the umbrella / exclusions cell at acc=0.00 despite conf=0.93, while the overall number stays moderate. The overall number hides the bad cell.

**System 2.** Each run prints the document type and the extraction:

- `income_sum_mismatch.txt` → consistency discrepancy reported
- `income_missing_bonus.txt` → missing field returns null, not invented
- `appraisal_informal_sqft.txt` → "about 2,400 sq ft" normalized to an integer

**System 3.** The briefing has three sections (Well-Established / Contested / Incomplete) and lists the logistics. The on-time-delivery conflict (~95% vs ~78%) appears with both values attributed and dated. `--simulate-timeout` completes with the failed source marked Incomplete.

#### Perturbation Starters

One per system (or design your own — your own experiment earns more credit):

- **System 1** — run `.venv/bin/pytest tests/test_us01_retry.py -v` and find the test where a null required field escalates with exactly one API call. With API access: blank a required field in a copied document and run `policy-extractor extract`.
- **System 2** — contrast `income_sum_mismatch.txt` (flagged) with `appraisal_informal_sqft.txt` (clean). With API access: edit a stated total and re-run with `--mode record`.
- **System 3** — run with and without `--simulate-timeout` and compare the Incomplete section.

#### Submission Instructions

Put everything in one folder (or .zip) following the starter README.md layout. Text captures and screenshots both work. One rule: a reviewer must be able to open any artifact you cite and find the value you quoted.

#### Checklist

- [ ] `environment.txt` — Python version and OS
- [ ] Each system: full `pytest` output + `mypy` / `ruff` output
- [ ] System 1: `routing_decisions.json` (or offline `test_us04_routing.py` run) + calibration output
- [ ] System 2: the three `mortgage-extract` runs
- [ ] System 3: the briefing + the `--simulate-timeout` run
- [ ] `perturbation-log.md` — one experiment per system
- [ ] `reflection-brief.md` — every answer grounded in a named artifact
- [ ] At least one screenshot per system

Self-check against the rubric before submitting.

#### Summary

- **Reproduce** — prove the systems are healthy
- **Run** — produce the artifacts
- **Perturb** — show the safeguards firing
- **Reflect** — tie each behavior to the decision behind it, in your own words

Submit when your evidence pack and brief tell one story: what you ran, what it did, and why it was built that way.

---

### Project Rubric

Use this project rubric to understand and assess the project criteria.

#### Reproduce & Verify

| Criteria | Submission Requirements |
|----------|------------------------|
| Reproduce and verify reference systems from source | Evidence pack contains the full test-suite output for all three systems, each showing the passing test count.<br><br>Evidence pack contains the static-analysis output (mypy and ruff) for all three systems with no reported errors.<br><br>A short environment note records the Python version and operating system used for the runs. |

#### Demonstrate Behavior

| Criteria | Submission Requirements |
|----------|------------------------|
| Demonstrate validation-driven retry, batch processing, and deterministic human-in-the-loop routing | Evidence pack contains a full end-to-end pipeline run over the bundled document set and the generated routing-decision output file.<br><br>Evidence pack contains a sliced (policy-type × field) calibration report, produced by running the provided calibration snippet or the routing test that exercises it.<br><br>The reflection identifies, from the learner's own routing output, at least one record routed for human review and names which independent signal drove that decision. |
| Demonstrate schema-enforced two-pass structured extraction with arithmetic-consistency validation | Evidence pack contains a run of the extraction tool over at least one document, showing the classified document type and the structured extraction result.<br><br>Evidence pack contains a run in which the consistency validator reports a discrepancy between a line-item sum and a stated total.<br><br>The reflection explains, from the learner's own output, why a missing field returned an empty or null value rather than a fabricated one. |
| Demonstrate provenance-preserving multi-source synthesis under conflict and source failure | Evidence pack contains a full investigation run and the generated briefing showing the Well-Established, Contested, and Incomplete sections.<br><br>Evidence pack contains a run executed with the source-failure simulation, showing the run completing with the failed source annotated rather than aborting.<br><br>The reflection quotes one conflicting-metric pair from the learner's own briefing and explains why both values are retained with attribution instead of being reconciled into one. |

#### Stress-Test & Reflect

| Criteria | Submission Requirements |
|----------|------------------------|
| Trigger and document targeted edge-case behavior through controlled input perturbation | A perturbation log records, for each of the three systems, one deliberate change the learner made to an input or configuration, the command run, and the observed result.<br><br>Each perturbation log entry contrasts the observed behavior with what the system does on unperturbed input. |
| Analyze evaluation, reliability, and observability tradeoffs grounded in observed evidence | The reflection answers every prompt in the brief, and each answer references a specific artifact from the learner's own evidence pack (a quoted value, a file name, a screenshot, or a log line).<br><br>The reflection includes the synthesis section connecting the three systems to a reliability principle the learner would apply to their own work. |

#### Suggestions to Make Your Project Stand Out

- **Regenerate live fixtures.** Run one system against the live Anthropic API (set ANTHROPIC_API_KEY, regenerate recorded responses) and compare a live extraction to the recorded one. Note any drift and what it implies for observability over time.
- **Add your own evaluation slice.** Extend the calibration report with a new breakdown dimension, or add a stratum to the spot-check sampler, and show the new cell surfacing a weakness an aggregate number hid.
- **Adapt one system to your domain.** Swap in a small set of documents or sources from a field you know (your own invoices, tickets, reports — no sensitive data) and report where the schema, prompts, or conflict rules held up and where they broke.
- **Write the on-call note.** For one system, write the half-page runbook you would hand a teammate who has to triage its output at 2 a.m.: what to check first, which signal lies, and what a healthy run looks like.

---

## VIDEO TRANSCRIPTS — STATUS

All written course materials (concept pages, demos, exercises, and solutions) for **Lessons 1–9** are complete in this file, including the final project (Project Overview, Environment Setup, Instructions, and Project Rubric).

The project's **Checklist** section renders in the classroom as unchecked HTML checkboxes, which copy out of the page as empty text. It was recovered from a screenshot of the live page and is reproduced here as a Markdown task list.

**16 video transcripts are inserted**, each under a `#### Video Transcript` heading at the exact point in the lesson where it belongs. They were reflowed from spoken text into readable paragraphs, with obvious speech-to-text garbles lightly corrected (e.g. "clawed agent SDK" → "Claude Agent SDK", "a bar field judgment" → "a per-field judgment", "deny someone alone" → "deny someone a loan", "plane truncation" → "plain truncation", "a brier score" → "a Brier score").

### ✅ Inserted (16)

| Lesson | Video |
|--------|-------|
| 2 | Structured Outputs in Claude Agent SDK |
| 3 | Demo: Product Review Analyzer |
| 3 | Solution: Meeting Notes Analyzer |
| 4 | Project intro: Mortgage Document Extraction |
| 4 | Solution: Design the Resilient Extraction Schema |
| 4 | Solution: Orchestrate Two-Pass Tool Choice |
| 4 | Solution: Write the Extractor System Prompt |
| 4 | Solution: Validate Mathematical Consistency |
| 5 | Agent Evaluation & Metrics |
| 6 | Demo: Tip Calculator |
| 6 | Solution: Sentiment Analysis |
| 7 | Project intro: Insurance Policy Pipeline |
| 7 | Solution: Retry With Error Feedback |
| 7 | Solution: Batch Processing With SLA |
| 7 | Solution: Independent Reviewer + Integration Pass |
| 7 | Solution: Deterministic HITL Routing |

### Pages with no transcript

These pages carry no video transcript in the course. Each one introduces its demo in prose and then moves straight to the next section, so there is nothing to insert. They are complete as written.

| Lesson | Page |
|--------|------|
| 4 | Designing a Schema That Refuses to Fabricate |
| 4 | Forced and Any Tool Choice for a Two-Pass Pipeline |
| 4 | Contrastive Few-Shot Prompts With Inline Reasoning |
| 4 | Redundant-Field Validation for Arithmetic Consistency |
| 7 | Retry With Error Feedback |
| 7 | Batch Processing and the SLA Helper |
| 7 | Independent Review Without Context Contamination |
| 7 | Deterministic Routing on Three Signals |
| 8 | Investigating Supply Chain Risk (entire module) |
| 9 | Project Overview, Environment Setup, Project Rubric |

### One page with a video and no transcript

The project's **Instructions** page embeds a video player (visible in the classroom, unplayed at 0:00), but no transcript was supplied for it. Unlike the pages in the table above — which have no video at all — this one does. If you can pull that transcript, send it and it will be inserted under a `#### Video Transcript` heading at the top of the Instructions section.

### One page not captured

The project has a **Project Workspace** page between Environment Setup and Instructions. It was not included in the source paste. Based on the equivalent pages elsewhere in this program it is a workspace-launcher widget rather than instructional content, so nothing was written for it rather than guessing at its wording.

### Inconsistencies in the source, flagged not fixed

**1. The SLA denominator (Lesson 7, batch-processing solution).** The speaker says the denominator is "the head room, plus the batch time, not just the deadline on its own." Every written page in that same lesson — the demo, the exercise requirements, and the step-by-step solution — states the denominator is `head_room` alone (`head_room = sla_hours - batch_eta_hours`). `head_room + batch_eta_hours` equals `sla_hours`, which contradicts the written rule. The transcript is reproduced as spoken; treat the written pages and the code snippet as authoritative.

**2. The batch test count (Lesson 7, Exercise 2).** The exercise's Verify block says `Target: 24 passed, 2 skipped`. The solution transcript for the same exercise says "All 26 passed." Both are reproduced as written/spoken. 24 + 2 = 26, so the speaker is most likely counting collected tests while the written target separates passed from skipped.

### Adding a transcript later

If a transcript for any of the pages above turns up, send it with the lesson and page name and it will be inserted under a `#### Video Transcript` heading in the same position the other 16 use — after the page's opening prose, before the first sub-heading.

