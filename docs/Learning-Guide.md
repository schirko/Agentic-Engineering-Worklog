# Learning Guide — Agentic Engineering Worklog

A plain-language account of what was built, why, what was learned, and what the next developer or Claude session needs to know to carry on. The reasons for each choice are in the Decisions table of [Beginning-End-Development-Guide.md](Beginning-End-Development-Guide.md); this guide doesn't repeat them.

## What was built

An AI agent, built one part at a time, in plain Python. An **agent** is a model that can use tools and take several steps toward a goal, inside a program that controls what it sees and what it's allowed to do. That program is the **harness**. This project's harness is the `worklog` package:

```mermaid
flowchart LR
    U[The person types a note<br/>or a question] --> C[Conversation<br/>agent.py]
    C -->|instructions, memory,<br/>tool list| M[Local model<br/>qwen3:8b through Ollama]
    M -->|asks for a tool| K{Checks in code<br/>named project, known project,<br/>hours, approval}
    K -->|refused: the reason<br/>goes back to the model| M
    K -->|allowed| T[Tools<br/>tools.py: add, search,<br/>correct the last entry]
    T --> L[(Work log<br/>data/work_log.jsonl)]
    T -->|result, marked as data| M
    M -->|final reply| U
```

*How to read it:* the person's message goes to the model with the instructions, the recent conversation and the list of tools. When the model asks for a tool, code checks the request before anything runs. A refused request goes back to the model as the tool's answer, so it can ask the person instead. *What it means:* the model decides what to try; the code decides what's allowed.

| Part | File | Lesson |
|---|---|---|
| One call to the model | (the notebook) | 1 |
| Tools the model can ask for | `worklog/tools.py` | 2 |
| The loop: call tools until the job is done | `worklog/agent.py`, `Conversation.send()` | 3 |
| Memory of the conversation; correcting the last entry | `Conversation`, `update_last_entry` | 4 |
| A real program with settings in one place | `worklog/__main__.py`, `worklog/config.py` | 5 |
| Asking instead of guessing (context engineering), enforced in code | `project_was_named()`, `check_call()` | 6 |
| Guardrails, approval, prompt-injection defences | `known_project()`, `hours_problem()`, the approver, `DATA_NOTE` | 7 |
| One test suite, traces, a second model as grader | `worklog/evals.py`, `worklog/judge.py` | 8 (built, not yet run) |

The five stages of AI-assisted software (writing code → prompting → agents → harness → loops) and where each appears are in the README and [AGENTIC_ENGINEERING_MAP.md](AGENTIC_ENGINEERING_MAP.md).

## What was learned

1. **Measure with a control.** A test that still passes with the feature switched off isn't testing that feature. Lesson 4 scored 6 of 6, but the log file did much of the remembering. Lesson 5 ran its tests with memory switched off as well: 2 of 6 still passed, so only 4 of them really tested memory.
2. **An instruction is a request, not a guarantee.** Told to ask when the project wasn't clear, `qwen3:8b` asked 0 times in 27 runs. A check in code, about a dozen lines, made it 9 of 9.
3. **Each check catches its own problem.** Lesson 6's named-project check caught none of lesson 7's bad values, because the owner had named each project. Unknown projects and impossible hours needed their own checks.
4. **Defence in depth.** In lesson 7 the model ignored the injected instructions every time, so the defences weren't needed in those runs. They were proven by a direct test instead, and the checks in code stop an injected request whether the model follows it or not.
5. **Work out numbers in code.** Totals come from the tools, not from the model's arithmetic.
6. **Small local models are slow but free.** 17.5 tokens per second on two GTX 1060 cards, $0 per call; a job of three or four model calls takes seconds, not milliseconds.
7. **Write the explanation after the run.** Several lessons didn't go as expected (lesson 3's planned failure, lesson 6's ignored instruction). The pages say what happened, not what was predicted.

## Where things are

- **Code:** `worklog\`. **Notebooks:** `notebooks\` (one per lesson, saved with real output). **Real log and traces:** `data\` (never committed).
- **Documents:** `docs\`, listed in the Development Guide's Overview. Files beyond the standard set:
  - [AGENTIC_ENGINEERING_MAP.md](AGENTIC_ENGINEERING_MAP.md): every part of agentic engineering and where the project covers it
  - [ROADMAP.md](ROADMAP.md): the four-part plan and the companion neural networks project
  - [PRESENTATION_PLAN.md](PRESENTATION_PLAN.md): the presentation's plan and build
  - [Plain-Code-Model-Call-or-Agent.md](Plain-Code-Model-Call-or-Agent.md): when to use plain code, one model call, or an agent
  - [DEVELOPMENT.md](DEVELOPMENT.md): the build record and how lessons are written, tested and published
- **Build tools:** `tools\` (lesson export, the milestones and lessons pages, the card picture, the case-study chart, and the stand-in models for testing), described in `tools\README.md`.
- **Presentation:** `presentation\`, with its source in `presentation\deck-source\`.
- **Copies of the portfolio page and card picture:** `portfolio\`.

## Carrying on: where the work stands

- **Next:** lesson 8. The notebook is built and Steps 1 to 6 ran on 2026-11-24; Step 6 stopped because `llama3.1:8b` wasn't downloaded. The owner pulls the model, runs the whole notebook (Step 7 asks for ten y/n grades) and pushes; then the explanations are rewritten from that run and the page is published (E11). The lesson 8 code hasn't been committed yet (E12).
- **Then:** lessons 9 and 10, then the two scenarios ([ROADMAP.md](ROADMAP.md)). The task list is [Enhancements-and-Bugs.md](Enhancements-and-Bugs.md).
- **Hardware changed:** the PC now has an RTX 3060 12 GB in place of the two GTX 1060s, so speeds from lesson 8 on won't match the earlier lessons. Say so on the page.

## Rules for working on this project

Each rule applies to this project only, with the reason. This is the one place they live.

1. **Every number on a page or in a document comes from a run saved on the PC.** Never from memory, an estimate, or a stand-in model run. *Why:* the project's whole claim is that progress is measured.
2. **Explanations are rewritten after each run, from the saved output, including failures.** *Why:* the run often disagrees with the prediction, and that's the lesson.
3. **Every lesson step has:** what we are looking for, the code line by line, how to read it, what it means, and what's next and why; every lesson ends with exercises, a summary and a glossary. *Why:* the reader is new to the subject; this is the owner's standard.
4. **Code cells and outputs are never changed when explanations are rewritten;** the rewrite script compares them and stops if anything changed. *Why:* the outputs are the evidence.
5. **Save a notebook only after its last cell has finished.** *Why:* lesson 5 needed three commits because outputs were missing.
6. **Tests write to their own log files, never to `data\work_log.jsonl`, and `data\` is never committed.** *Why:* the real log is private.
7. **Claim a feature works only with a control** (the same test with the feature off). *Why:* without one, lesson 4 couldn't tell memory's work from the log file's.
8. **On the portfolio, this project writes only `scott\agentic-engineering-worklog\` and `scott\images\screenshots\agentic-engineering-worklog.png`.** Never `scott\index.html` or `scott\styles.css`; card text goes to the portfolio project. Leave other projects' files alone. *Why:* the portfolio project owns the shared files.
9. **Every portfolio page has** the noindex tag, `/scott/backbar.css`, the favicons, the `sx-backbar` and only absolute `/scott/` links (the portfolio's `ADD-A-PROJECT.md`). *Why:* the portfolio is for employers, not search engines, and pages move.
10. **After any milestone change, update `docs\Site-Milestones.md` and run `tools\build_site_pages.py`.** *Why:* the milestones page, lessons index and milestone line are built from it.
11. **Update DISASTER_RECOVERY.md in the same change** as any new package, model, tool, file type, publishing step or hardware change. *Why:* the owner wants to be able to rebuild everything.
12. **The owner runs git.** Give the commands in one or two copy-ready blocks that start with `cd` into the project folder and the venv activation. *Why:* the owner's standing preference.
13. **Notebook steps are given for PyCharm** (Run All, Ctrl + S), not the browser. *Why:* the owner runs notebooks in PyCharm.
14. **No helper agents** unless the owner asks. *Why:* the owner watches usage.
15. **Free, local models only; no paid APIs.** *Why:* a project constraint ([Project-Brief.md](Project-Brief.md)).
16. **Leave the checks switched on in real use;** turn them off only inside a test, as a control. *Why:* lessons 5 to 7 show what goes wrong without them.
