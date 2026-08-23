# AI Engineering with Claude

Consolidated materials from four **Udacity "Claude AI Engineer"** courses. Each course folder
here holds exactly one `*_Complete_Materials.md` file — the full course content gathered into a
single document.

The exercise code for every course lives in its own Udacity repository on GitHub. This repo
does not vendor that code; it maps to it. See [Upstream repositories](#upstream-repositories).

## Course map

| Course folder | Complete materials | Udacity code | Upstream repo(s) |
|---|---|---|---|
| **Agent Evaluation and Observability with Claude** | [materials](Agent%20Evaluation%20and%20Observability%20with%20Claude/Agent_Evaluation_and_Observability_Complete_Materials.md) | `cd15552` | [udacity/cd15552-Claude-AI-Engineer-Evaluation-and-Observability](https://github.com/udacity/cd15552-Claude-AI-Engineer-Evaluation-and-Observability) |
| **Bounded Autonomy and Guardrails with Claude and Claude Code** | [materials](Bounded%20Autonomy%20and%20Guardrails%20with%20Claude%20and%20Claude%20Code/Bounded_Autonomy_and_Guardrails_Complete_Materials.md) | `cd15827` | [udacity/cd15827-Claude-AI-Engineer-Bounded-Autonomy-Guardrails](https://github.com/udacity/cd15827-Claude-AI-Engineer-Bounded-Autonomy-Guardrails) |
| **Harness Engineering with Claude and Claude Code** | [materials](Harness%20Engineering%20with%20Claude%20and%20Claude%20Code/Harness_Engineering_Complete_Materials.md) | `cd15315`<br>`cd14715` | [udacity/cd15315-Claude-AI-Engineer-Harness-Engineering](https://github.com/udacity/cd15315-Claude-AI-Engineer-Harness-Engineering) *(exercises)*<br>[udacity/cd14715-claude-code-classroom](https://github.com/udacity/cd14715-claude-code-classroom) *(lesson demos)* |
| **MCP In Action** | [materials](MCP%20In%20Action/MCP_In_Action_Complete_Materials.md) | `cd15828`<br>`cd14712` | [udacity/cd15828-Claude-AI-MCP-in-Action](https://github.com/udacity/cd15828-Claude-AI-MCP-in-Action) *(exercises)*<br>[udacity/cd14712-exercises](https://github.com/udacity/cd14712-exercises) *(exercises, demos, project starter)* |

## The courses

### Agent Evaluation and Observability with Claude — `cd15552`

Building Claude-powered extraction and investigation pipelines you can *trust*: schemas that
distinguish "the document said so" from "the document was silent," retry loops that tell
recoverable failures from futile ones, independent review passes, deterministic
human-in-the-loop routing, and resilient multi-source synthesis.

**Repo:** [`udacity/cd15552-Claude-AI-Engineer-Evaluation-and-Observability`](https://github.com/udacity/cd15552-Claude-AI-Engineer-Evaluation-and-Observability) —
the source-of-truth repository for the course. Each top-level folder is a self-contained
project module built across cumulative, test-driven exercises; every exercise ships a
`starter/` and a `solution/`, with acceptance criteria pinned by pytest.

### Bounded Autonomy and Guardrails with Claude and Claude Code — `cd15827`

Keeping an autonomous agent inside its bounds — hub-and-spoke multi-agent systems and
deterministic hooks that enforce agent compliance.

**Repo:** [`udacity/cd15827-Claude-AI-Engineer-Bounded-Autonomy-Guardrails`](https://github.com/udacity/cd15827-Claude-AI-Engineer-Bounded-Autonomy-Guardrails) —
self-contained Python projects, each built step by step toward a complete reference
implementation. Every step ships a `starter/` with `# TODO:` markers and a matching
`solution/`, verified by a scoped pytest suite.

### Harness Engineering with Claude and Claude Code — `cd15315`

The engineering *around* a Claude agent: the loop that drives it, the state and context
strategies that keep it tractable over long runs, the orchestration that coordinates multiple
invocations, and the Claude Code configuration a team works inside.

This course maps to **two** repositories:

- [`udacity/cd15315-Claude-AI-Engineer-Harness-Engineering`](https://github.com/udacity/cd15315-Claude-AI-Engineer-Harness-Engineering) —
  the source-of-truth exercise repository. Self-contained courses/projects of hands-on,
  test-driven exercises, most with a `starter/` and `solution/` pair.
- [`udacity/cd14715-claude-code-classroom`](https://github.com/udacity/cd14715-claude-code-classroom) —
  the classroom workspace: an npm monorepo of per-lesson demos and exercises
  (`lesson-00-warm-up` through `lesson-13-computer-use`, plus a `project/`).

### MCP In Action — `cd15828`

Building and governing Model Context Protocol servers and clients — MCP tools behind a real
agent, and scoped configuration with an audited agent loop.

This course maps to **two** repositories:

- [`udacity/cd15828-Claude-AI-MCP-in-Action`](https://github.com/udacity/cd15828-Claude-AI-MCP-in-Action) —
  hands-on exercises grouped into two projects, each a self-contained Python codebase you
  build up one exercise at a time.
- [`udacity/cd14712-exercises`](https://github.com/udacity/cd14712-exercises) —
  a collection of MCP exercises, demos and a `Project-Starter` (MCP architecture, workflow
  analysis, an MCP agent, and a calculator server).

## Upstream repositories

The six Udacity repositories above are cloned locally alongside these course folders, but they
are **deliberately excluded from this repository**. [`.gitignore`](.gitignore) uses a whitelist
model — everything is ignored except the four materials files, each course's `Videos/` archives, and this README — which keeps the
nested course repos, a Python `.venv`, and the reference PDFs out of version control.

Clone any of them directly from the links above rather than expecting them in this tree.
