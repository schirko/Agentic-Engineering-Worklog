# Project Brief — Agentic Engineering Worklog

*Written after the fact (2026-12-21): records the project as it is, not as it was planned. The plan in detail is in [ROADMAP.md](ROADMAP.md); this brief links to it rather than copying it.*

**Kind of project:** a *project* in the Project Documents Standard's terms: learning and portfolio work, with no brand and no customers.

## 1. Purpose

To learn agentic engineering by doing it, and to show the result step by step. The project builds an AI agent from scratch in plain Python, with no agent framework, on a free model that runs on the owner's own PC. The agent turns plain-English notes ("fixed the alert email bug in Cornerpost Watch, about 2 hours") into saved work-log entries and answers questions about them. Each lesson adds one part of a real agent and measures it on a test set, so the project shows *what proves an agent works*, not just how to make one run.

## 2. Audience

- **The owner,** first: the project is how the owner learns to build and judge agents, the skill a development-engineer role that builds with AI needs.
- **Employers** reading the owner's portfolio: they see a complete, measured record of building an agent, with honest failures.
- **A future Claude session or developer** picking up the work: the lessons and documents are written so it can carry on without guessing.

They find it through the portfolio page (schirko.com/scott/agentic-engineering-worklog/) and the public GitHub repository (github.com/schirko/Agentic-Engineering-Worklog).

## 3. Goals and how we'll measure them

| Goal | Measure | Where it's recorded |
|---|---|---|
| Cover every part of agentic engineering with real code and real runs | Each part in [AGENTIC_ENGINEERING_MAP.md](AGENTIC_ENGINEERING_MAP.md) has a lesson or scenario showing it | The map's coverage table |
| Every claim backed by a measurement | Each lesson has a test set and, where it applies, a control (the feature switched off) | Each lesson's notebook and page |
| A working tool, not only a demo | The agent is used for the owner's real work log (Scenario A: two weeks of real use) | Site-Milestones.md, milestone 12 |
| Readable by an outsider | Every lesson explains what we're looking for, the code line by line, how to read the result, what it means and what's next | The lesson pages |

Measures after first use (Scenario A): at 3 months, the agent is still used for the owner's real log; at 6 months, Part 4 is published; at 12 months, the lessons are reused as the base for the planned neural networks companion project ([ROADMAP.md](ROADMAP.md), "After this project: a companion project on neural networks").

## 4. Competitors and alternatives

This isn't a product, so these are the alternatives a learner or employer would compare it with:

1. **Agent frameworks** (LangChain, LlamaIndex, the OpenAI and Anthropic agent SDKs): faster to build with, but they hide the loop. This project builds every part by hand so each one can be seen and tested.
2. **Online agent courses and tutorials:** usually stop when the agent runs. This project keeps going: guardrails, approval, evals, traces and loops, each with a control.
3. **Hosted models through a paid API:** better models, but a cost per call and data leaving the PC. This project uses a free local model ($0 per call) and shows where a small model falls short.
4. **Coding agents such as Claude Code:** professional harnesses. Lesson 5 and the map compare this project's small harness with Claude Code part by part.

## 5. Scope

**In:**
- ten lessons in four parts: build an agent; make it trustworthy; close the loop ([ROADMAP.md](ROADMAP.md), "The new shape of the project")
- two real-life scenarios: two weeks of real use, and a Herd Planner feature built with a coding agent
- a presentation, the portfolio page, the lessons index and the milestones page

**Out:**
- agent frameworks
- paid model APIs
- a web or desktop interface for the agent (it stays a terminal program)
- multi-user use, accounts or a server
- selling the agent or putting it in front of the public

## 6. Constraints

- **Cost:** free. Local models through Ollama only; no paid services.
- **Hardware:** the owner's PC. The lessons so far ran on two NVIDIA GTX 1060 6 GB cards; the PC now has an RTX 3060 12 GB, so later runs will be faster and their speeds aren't comparable with earlier ones.
- **Privacy:** the owner's real work log (`data/`) stays on the PC and out of Git.
- **Hosting:** the public page is a folder on the owner's portfolio site, which the portfolio project owns. This project writes only its own folder and its card picture.
- **No deadlines:** the order of the milestones is fixed, the dates aren't.

## 7. Assumptions and dependencies

- Ollama stays free and keeps serving `qwen3:8b` (the agent) and `llama3.1:8b` (the grader).
- Owner: runs every notebook in PyCharm and saves it; every number in the explanations comes from that saved run.
- Owner: runs git, and passes card text to the portfolio project.
- The portfolio project keeps the shared page rules (noindex, the back bar, absolute links) in its `ADD-A-PROJECT.md`.

## 8. Brand

None. It sits under IntelliDec LLC as a learning and portfolio project, shown on the owner's employer portfolio.
