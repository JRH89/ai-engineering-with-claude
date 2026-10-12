# AI Engineering with Claude — Local Course Workspace

Start with the [syllabus-ordered course index](COURSE_PLANS.md). It links to one lesson plan for each course and to a browser-rendered view of all four plans.

## Read Markdown in your browser

The local reader renders every `.md` file in this workspace, including course materials and README files inside the cloned repositories. Follow the [Markdown reader quick start](START_MARKDOWN_READER.md) to launch it and open it in your browser.

The reader follows your system color preference until you choose **Dark mode** or **Light mode**. Your choice is saved in the browser and shared across rendered pages.

## Workspace layout

The four numbered course folders follow the syllabus order:

| Folder | Course | Plan |
|---|---|---|
| [01-harness-engineering](courses/01-harness-engineering/) | Harness Engineering with Claude and Claude Code | [Course plan](courses/01-harness-engineering/01-harness-engineering.md) |
| [02-mcp-in-action](courses/02-mcp-in-action/) | MCP in Action | [Course plan](courses/02-mcp-in-action/02-mcp-in-action.md) |
| [03-agent-evaluation-and-observability](courses/03-agent-evaluation-and-observability/) | Agent Evaluation and Observability with Claude | [Course plan](courses/03-agent-evaluation-and-observability/03-agent-evaluation-and-observability.md) |
| [04-bounded-autonomy-and-guardrails](courses/04-bounded-autonomy-and-guardrails/) | Bounded Autonomy and Guardrails with Claude and Claude Code | [Course plan](courses/04-bounded-autonomy-and-guardrails/04-bounded-autonomy-and-guardrails.md) |

Each course folder contains its lesson plan, the complete course materials, lesson video archives, and local code repositories. The [syllabus PDF](courses/Syllabus.pdf) is at the top of the courses folder.

## How to use the workspace

1. Open the course plan and follow its lessons in order.
2. Open the linked course materials and find the matching LESSON heading. Watch a video from that course's videos folder when available.
3. Open the lesson's local code link. Read the project README, start with its starter folder, then run the documented verification command before looking at the solution.
4. Follow each exercise's own setup instructions. Python and Node projects may require different versions and dependencies.

The six public Udacity exercise repositories' source files are included under the numbered course folders so the lesson code links work from this branch. Their nested Git metadata is not published; the local checkouts retain their own Git state. The cd14715 classroom repository is shared by several courses and kept in Course 1; the other plans link to that single copy.

## API access

Vocareum is not required to read the materials or run the local code. Exercises that call Claude's API need Anthropic API access configured on your computer. Since the course-issued Vocareum key is available only in an enrolled course workspace, use your own key for live API calls. Follow each project's environment instructions and keep credentials out of source control. Exercises with tests, mocks, or recorded fixtures may work without an API key.

## Windows checkout note

The upstream cd15315 repository contains a project folder with a trailing space in its name, which Windows cannot check out. The included source snapshot uses the `workspace/windows-compatible` version, which removes that trailing space. Some course files also have deeply nested paths. On Windows, clone this branch with long-path support enabled:

```powershell
git clone -c core.longpaths=true --branch web-ui https://github.com/EsraaKamel11/ai-engineering-with-claude.git
```
