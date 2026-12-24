# Beginning-End Development Guide — Agentic Engineering Worklog

The main record of the project, in the shape the IntelliDec Project Documents Standard asks for (section 3.3). The step-by-step history already lives in **[DEVELOPMENT.md](DEVELOPMENT.md)**, which keeps its name so its links keep working; the **Steps** section below links to it. This file adds what DEVELOPMENT.md didn't have: the overview, the tech stack, the decisions table and one change log.

*Started 2026-12-21, part-way through the project. The overview, tech stack and decisions record the project as it is; where a reason or the options weren't written down at the time, they say "Not recorded".*

## Overview

**What it is:** a lesson-by-lesson record of building an AI agent from scratch in plain Python, with no framework, on a free model running on the owner's PC. The agent keeps a work log: it turns plain-English notes into saved entries and answers questions about them. Each lesson adds one part of a real agent and measures it on a test set. See the [Project Brief](Project-Brief.md).

**Where it lives:**
- **Project folder:** `B:\Development\Python\Agentic-Engineering-Worklog`
- **Repository:** https://github.com/schirko/Agentic-Engineering-Worklog (public)
- **Public page:** https://schirko.com/scott/agentic-engineering-worklog/, a folder on the owner's portfolio site. The portfolio folder is `B:\Development\Python\Schirko\scott\agentic-engineering-worklog\`. This project owns that folder and `scott\images\screenshots\agentic-engineering-worklog.png`, nothing else on the portfolio (DEVELOPMENT.md, "What this project owns on the portfolio").

**The documents:**

| Document | What it holds |
|---|---|
| [Project-Brief.md](Project-Brief.md) | Why the project exists, its goals and its scope |
| [Site-Milestones.md](Site-Milestones.md) | The plan: 14 milestones with status and done date (the portfolio's milestones page is built from it) |
| [Enhancements-and-Bugs.md](Enhancements-and-Bugs.md) | The one task list |
| [DEVELOPMENT.md](DEVELOPMENT.md) | The step-by-step build record, how lessons are written, tested and published |
| [ROADMAP.md](ROADMAP.md) | The plan for all four parts, with the reasons for the order |
| [AGENTIC_ENGINEERING_MAP.md](AGENTIC_ENGINEERING_MAP.md) | Every part of agentic engineering and where the project covers it |
| [Learning-Guide.md](Learning-Guide.md) | Plain-language account of what was built and why, and the rules for working on the project |
| [Training-Guide.md](Training-Guide.md) | How to set it up and run it from a known-good state, and the upkeep |
| [Fallback-Guide.md](Fallback-Guide.md) | Rebuilding the code and local setup on a new PC |
| [DISASTER_RECOVERY.md](DISASTER_RECOVERY.md) | Rebuilding everything, including the outside parts (GitHub, model downloads, portfolio pages, the presentation) |
| [Security.md](Security.md) | Every protection and check, with the IntelliDec security checklist |
| [Case-Study.md](Case-Study.md) | The project's story for an outsider |
| [PRESENTATION_PLAN.md](PRESENTATION_PLAN.md) | The presentation's plan and build |
| [Plain-Code-Model-Call-or-Agent.md](Plain-Code-Model-Call-or-Agent.md) | When to use plain code, one model call, or an agent |

## Tech stack and outside services

- **Language:** Python 3.14.7 (the version in `requirements-lock.txt`), in a virtual environment `.venv` in the project folder.
- **Packages:** `ollama` 0.6.3, `jupyter` 1.1.1, `ipykernel` 7.4.0, `nbconvert` 7.17.2 (`requirements.txt`); every package pinned in `requirements-lock.txt` (101 packages). Build tools only: `playwright`, `pillow`, `matplotlib` (`tools/requirements-tools.txt`).
- **No agent framework.** The loop, tools, memory and checks are the project's own code in the `worklog` package (DEVELOPMENT.md, "The code").
- **Hosting:** none of its own. The public page is static HTML in the portfolio repository, which the portfolio project deploys.
- **Outside services:**

| Service | What it's for | Limits | Key |
|---|---|---|---|
| Ollama (runs locally) | Runs the models on the PC at `http://localhost:11434` | Free; limited by the graphics card | None |
| Ollama model library | Downloads `qwen3:8b` and `llama3.1:8b` | Free | None |
| GitHub | The public repository | Free | Signed in with the owner's account; no tokens stored in the project |

- **Local AI models:**

| Model | Used for | Why | How it was tested |
|---|---|---|---|
| `qwen3:8b` | The agent (`MODEL` in `worklog/config.py`) | Free, supports tool calling, fits the graphics cards; run with `think=False` and temperature 0, so reruns give the same output | Every lesson's test set; lesson 1 measured 17.5 tokens per second on two GTX 1060 6 GB cards |
| `llama3.1:8b` | The grader in lesson 8 (`JUDGE_MODEL`) | A different model family from the agent, so it doesn't share the agent's habits | Lesson 8 checks its grades against the owner's own grades on ten answers (not yet run) |

- **Hardware:** lessons 1 to 7 ran on two NVIDIA GTX 1060 6 GB cards. The PC now has an RTX 3060 12 GB, so speeds from lesson 8 on aren't comparable with the earlier lessons.

## Decisions

| Date | Decision | Options considered | Why | Revisit if |
|---|---|---|---|---|
| 2026-11-15 | Build the agent in plain Python with no agent framework | Not recorded | So every part of an agent (the call, tools, the loop, memory, checks) can be seen and tested on its own | The lessons are done and a framework comparison would teach something new |
| 2026-11-15 | Use a free local model (`qwen3:8b` through Ollama) | Not recorded | $0 per call, data stays on the PC, and a small model's mistakes make the need for checks visible | A lesson needs a skill the local model can't show |
| 2026-11-15 | Every lesson is scored on a known-answer test set | Not recorded | Progress is measured, not assumed | — |
| 2026-11-16 | Totals and sums are worked out in code, not by the model | Not recorded | A model can get arithmetic wrong; code can't (lesson 3) | — |
| 2026-11-20 | Run each test with the feature switched off as well (a control) | Not recorded | Shows what the feature really does: lesson 5's memory passed 6 of 6, and 2 of 6 without it | — |
| 2026-11-20 | Explanations are rewritten from the saved run, including failures | Not recorded | Every number on a page must come from a real run, never from a stand-in | — |
| 2026-11-20 | The presentation uses the meat-prices and Life Expectancy template, in green | The owner chose it | One look across the portfolio, a different main color per project | — |
| 2026-11-22 | Grow the project to cover all of agentic engineering: lessons 6 to 10 in order, then two real-life scenarios | ROADMAP.md, "Order and size" | The map showed what was missing; the owner asked for everything involved in agentic engineering | — |
| 2026-11-22 | Scenario B is a Herd Planner feature | The owner chose it from the roadmap's options | A real feature in a real app the owner maintains | Herd Planner work stops |
| 2026-11-22 | Lesson 8 uses a second model as a grader, checked against the owner's grades | No grader; same-family grader | A grader from another family (`llama3.1:8b`) doesn't share the agent's habits, and the owner's grades show whether it can be trusted | The grader disagrees with the owner on many answers |
| 2026-11-23 | Enforce "ask, don't guess" with a check in code, not only an instruction | Instruction only (tested first) | The model ignored the instruction: 0 questions in 27 runs. With the check, 9 of 9 | — |
| 2026-11-23 | Guardrails run in code before every tool; changes need the person's "yes" | Not recorded | Lesson 6's check alone caught none of lesson 7's bad values; with all checks, harmful results fell from 4 of 8 to 0 | — |
| 2026-11-30 | Disaster recovery covers the PC, GitHub copy and portfolio files; the hosting (VPS, Coolify, Neon, GitHub accounts) is out of scope | The owner decided | The owner backs up the files locally and manages hosting elsewhere | The project gets a server or a scheduled job (lesson 10) |
| 2026-12-08 | Keep the status "In progress" for now; the owner asked about switching to "Live" and hasn't changed it | Switch to "Live" now, with "Lessons 8–10 in progress" | The roadmap ties "Live" to the real-life scenarios; switching is one line in Site-Milestones.md and the card text | The owner decides to switch |
| 2026-12-20 | The milestone line, milestones page and lessons index are built from Site-Milestones.md by a script | Hand-edited pages | The pages can't drift from the plan | — |
| 2026-12-21 | Adopt the IntelliDec Project Documents Standard (version 11) as a *project*, keeping DEVELOPMENT.md and DISASTER_RECOVERY.md under their names | Rename them | The standard says not to rename existing files; the Desk matches DISASTER_RECOVERY.md already | — |

## Steps

The step-by-step history, each step with what was built, why and how it was checked, is in **[DEVELOPMENT.md](DEVELOPMENT.md)**, under "Build record". From now on, each new step is written there, and a row is added to the change log below.

## Change log

From the Git history. "How it was checked" summarizes the build record; the details are there.

| Date | What changed | How it was checked |
|---|---|---|
| 2026-11-15 | Project started: lessons 1 and 2 | Notebooks run on the PC; lesson 2 scored 6 of 6 |
| 2026-11-16 | Plain-language definition of agentic engineering; lesson 3 (the loop) and its corrected explanations; DEVELOPMENT.md with the portfolio ownership rules | Lesson 3 run: 6 of 6 on tools, answers and saves |
| 2026-11-17 | Lesson 1's explanations expanded | Read against the saved run |
| 2026-11-19 | Folder paths updated after the move to `B:\Development\Python`; lesson 4 (memory) first committed | Lesson 4 run: 6 of 6 |
| 2026-11-20 | Lesson 5: the `worklog` package and terminal program, its full run with the control, and its explanations | 6 of 6 with memory, 2 of 6 without; outputs checked complete before saving |
| 2026-11-20 | Every step documented; presentation plan; presentation exported (PDF, PowerPoint, web page, slide images) | Each export opened and every slide looked at |
| 2026-11-22 | The agentic engineering map, the growth roadmap, the five stages in the README; model, tools and harness compared with Claude Code; lesson 6's first run | Lesson 6 first run: the ask instruction was ignored (0 questions in 27 runs) |
| 2026-11-22 | Lesson 1's speed figure corrected to 17.5 tokens per second (commit `f5aa5b2`, whose message was copied from another project's commands by mistake; the change itself is this fix) | Checked against the saved run |
| 2026-11-23 | Lesson 6 revised with the named-project check in code; rerun and explanations | 9 of 9, no wrong saves |
| 2026-11-23 | Lesson 7: guardrails, approval and prompt injection; full run with controls; explanations | 8 of 8 with all checks, harmful results 4 of 8 to 0 |
| 2026-11-30 | Disaster recovery: the rebuild guide, `requirements-lock.txt`, build tools moved into the repository, deck source and copies of the portfolio files | Each helper run from its new place; pinned list taken from the PC's environment |
| 2026-12-20 | `docs/Site-Milestones.md` and `tools/build_site_pages.py`: the milestone line, milestones page and lessons index; lessons 1 to 7 re-exported with the new back bar | Portfolio rules checked on every page; no broken links; looked at in light, dark and phone width; re-exports compared line by line with the published pages |
| 2026-12-21 | Project Documents Standard 11 adopted (partly, see E20): Project Brief, this guide, the task list, Security, Fallback Guide, Training Guide, Learning Guide, Case Study and its chart; Disaster-Recovery's emergency plan and restore-tests sections; the standard and checklist versions in Site-Milestones.md | Every number in the new documents checked against the published lesson pages; links between the documents checked; the chart drawn from those numbers by `tools/case_study_chart.py` |
| 2026-12-22 | Security checklist brought from version 2 to 3: S41, S42 and S44 re-read against their stronger wording; S49 to S53 added (Security.md). Three new tasks: E30 (check the local model and notebook servers listen on this PC only), E31 (bound each model call), E32 (an action log for the terminal program) | Each new or re-read item checked by reading the code it names (`worklog/agent.py`, `tools.py`, `judge.py`, `__main__.py`); every Partly or Not yet has a task |
| 2026-12-22 | The lesson 8 code and notebook committed (`7b0fe78`), and commits now use GitHub's private noreply address; tasks E12 and E29 closed, Security.md S38 now Done | Both checked in the repository's history on GitHub after the push |
| 2026-12-22 | Security checklist S53: Ollama confirmed listening on this PC only; S53 now Partly until the Jupyter server is checked (E30) | `netstat` on the PC showed `127.0.0.1:11434` only |
| 2026-12-22 | Security checklist S53 Done: the Jupyter server is also local only; E30 closed | `Get-NetTCPConnection` on the PC with a notebook running: every Python listening port on `127.0.0.1` or `::1` |
| 2026-12-23 | Instructions version 15: `Instructions: 15` recorded (E24 closed); Disaster-Recovery's scope links to the shared `Shared-Infrastructure-Recovery.md`; new tasks E33 (unit tests that run without Ollama) and E34 (Ollama at 127.0.0.1) | Read against the instructions box and the Desk's letter of 2026-12-23 |
