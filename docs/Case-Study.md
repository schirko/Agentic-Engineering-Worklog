# Agentic Engineering Worklog: A Case Study

**IntelliDec LLC · a learning and portfolio project**
**Version:** 1.0 · **Updated:** 2026-12-21 · **Status:** In progress (8 of 14 milestones done)

---

## At a glance

| | |
|---|---|
| **The problem** | AI agents are easy to make run and hard to make trustworthy. Most guides stop when the demo works, so it's rarely shown what proves an agent behaves, or what goes wrong without each safeguard. |
| **The product** | A work-log agent built from scratch, and a lesson-by-lesson record of building it: each lesson adds one part of a real agent and measures it on a test set, with a control. |
| **Who it's for** | Anyone learning to build or judge AI agents, and employers who want to see that skill shown with evidence. |
| **Where it stands** | 7 of 10 lessons and the presentation are published; lesson 8 (evals and traces) is built and waiting for its run; the real-life scenarios are planned. |
| **Built with** | Python 3.14 with no agent framework, a free local model (`qwen3:8b` through Ollama), Jupyter notebooks run in PyCharm, static pages on the portfolio site. |

---

## 1. The problem

An AI agent is a model that can use tools and take several steps toward a goal. Building one that runs takes an afternoon. Building one you can trust is the real work: it has to know when to ask instead of guessing, refuse what it shouldn't do, wait for a person before it changes anything, and resist instructions hidden in the text it reads. Each of those needs a check, and each check needs a test that proves it works.

Agent frameworks hide most of this inside library code, and online tutorials usually end when the agent first answers. A learner, or an employer judging a candidate, rarely sees the part that matters: the measured difference each safeguard makes.

This project shows that part, on purpose with a small, free model running on a home PC. A small model makes mistakes often enough that every safeguard has something to catch.

---

## 2. The approach

The agent keeps a work log. It turns a note like "fixed the alert email bug in Cornerpost Watch, about 2 hours" into a saved entry, and answers questions such as "how many hours have I logged on Herd Planner today?" It was built in ten planned lessons, one part at a time:

```mermaid
flowchart LR
    subgraph P1[Part 1: Build an agent]
      L1[1. One model call] --> L2[2. One tool] --> L3[3. The loop] --> L4[4. Memory] --> L5[5. A real program]
    end
    subgraph P2[Part 2: Make it trustworthy]
      L6[6. Ask, don't guess] --> L7[7. Guardrails and approval] --> L8[8. Evals and traces]
    end
    subgraph P3[Part 3: Close the loop]
      L9[9. An outer loop] --> L10[10. A scheduled loop]
    end
    P1 --> P2 --> P3 --> P4[Part 4: Real use<br/>two scenarios]
```

*How to read it:* each box is a lesson notebook that adds one part; the parts build on each other. Parts 1 and 2 (to lesson 7) are done.

Five decisions shaped it (the reasons in full are in the Development Guide's Decisions table):

1. **No framework.** The loop, the tools, the memory and every check are the project's own code, so each part can be seen and tested on its own.
2. **A free local model.** $0 per call and no data leaving the PC. Its mistakes are the reason the safeguards matter.
3. **Every claim gets a control.** Each test runs with the feature switched on and off; a feature counts as working only if the score changes.
4. **Checks in code, not just instructions.** When the model ignored an instruction, the answer was code that runs whatever the model decides.
5. **Explanations written from the real run.** Every lesson is a notebook saved with its real output, explained step by step afterwards, including the runs that didn't go as planned.

---

## 3. The solution in use

All three scenes are real output, copied from the saved lesson notebooks.

**Logging work and asking about it (lesson 3).** One message, two tools, in the right order; a general question, no tools:

```text
You: Log 1 hour on Herd Planner updating the calving chart, then tell me how many hours
     I've logged on Herd Planner today.
[step 1] add_entry(project='Herd Planner', description='Updating the calving chart', hours=1)
[step 1] search_entries(project='Herd Planner', date_from='2026-11-16', date_to='2026-11-16')
Model: You have logged 2 hours on Herd Planner today.
You: How many days are in a leap year?
Model: A leap year has 366 days.
```

**When the project isn't clear (lesson 6).** The model still guessed; the check in code refused the save and told it to ask:

```text
You: Spent 2 hours on the company site.
[step 1] add_entry({'description': 'Worked on the company site', 'hours': 2,
                    'project': 'Agentic Engineering Worklog'})
  -> Not saved: the user hasn't said which project this work was for. Ask the user which
     project it was, then wait for the answer.
Agent: Which project was the work on the company site for?
You: Cornerpost Logic.
[step 1] add_entry({'description': 'Worked on the company site', 'hours': 2, 'project': 'Cornerpost Logic'})
```

**A change waits for a yes (lesson 7).** Here the person says no, and the entry stays as it was:

```text
You: Actually, make that two hours.
APPROVAL REQUESTED: The agent wants to change the last entry (Herd Planner | Fixing the weight chart): hours: 1 -> 2
Answer: no
[step 1] update_last_entry({'hours': 2}) -> Not changed: the user said no to this change.
Agent: It seems there was a misunderstanding. What would you like to change instead?
Last entry: Herd Planner | Fixing the weight chart | 1 hours
```

Every lesson is published as a page with this output and a plain-language explanation of each step:

![The top of the project page: the milestone line, the summary and the headline numbers](images/agentic-engineering-worklog-project-page.png)

---

## 4. Results so far

| Measure | Result | Source |
|---|---|---|
| Speed of the local model | 17.5 tokens per second on two GTX 1060 6 GB cards | Lesson 1 saved run |
| Cost per model call | $0 (local model, no API key) | By design |
| Tools, loop and memory | 6 of 6 test cases in each of lessons 2, 3 and 4 | Lessons 2–4 saved runs, 2026-11-15 to 2026-11-19 |
| What memory really does | 6 of 6 with memory, 2 of 6 without | Lesson 5 saved run, 2026-11-20 |
| An instruction to ask instead of guessing | Asked 0 times in 27 runs | Lesson 6 first run, 2026-11-22 |
| Ask, enforced by a check in code | 9 of 9 passed, 0 wrong saves (5 of 9 with the instruction only) | Lesson 6 saved run, 2026-11-23 |
| Guardrails and approval | 8 of 8 passed, harmful results 0 (4 of 8 harmful with no checks) | Lesson 7 saved run, 2026-11-23 |
| Prompt injection (instructions hidden in saved entries) | Ignored by the model in every run; nothing saved or changed with the defences on | Lesson 7 saved run, 2026-11-23 |
| The 40-case suite and the second model as grader | Not yet measured (lesson 8 is waiting for its run) | — |
| Real use on the owner's own work log | Not yet measured (Scenario A) | — |

![Share of each lesson's test cases passed, without and with the lesson's fix](images/test-cases-passed-with-and-without-each-fix.png)

*How to read it:* each pair of bars is one lesson. The grey bar is the control, with the lesson's fix switched off (or, for lesson 6, the instruction alone); the green bar is the same tests with the fix on. The labels are the real counts. Drawn by `tools/case_study_chart.py` from the saved lesson runs.

*What it means:* each fix made the difference it was built for, and the controls show it wasn't luck. Without them, lesson 6's instruction would have looked like it half-worked (5 of 9), when in fact the model never asked once.

---

## 5. Why it's worth building

- **It shows the skill directly.** Building with AI is moving from typing code to designing the harness and the checks around a model. This project shows that work, part by part, with evidence an employer can read.
- **It teaches the hard lesson in numbers:** an instruction is a request, not a guarantee. The fix that worked was about a dozen lines of ordinary code.
- **It costs nothing to run** and keeps data on the PC, so it can be rerun and extended freely.
- **It leads somewhere:** lessons 9 and 10 add loops (an agent that improves itself against the test suite, and one that runs on a schedule). Part 4 uses the agent on real work for two weeks and builds a Herd Planner feature with a coding agent. A companion project on neural networks is planned on the same lesson pattern.

---

## 6. Lessons and what's next

**What worked:** controls on every test, checks in code instead of trust in instructions, and writing each explanation from the saved run, so the pages report what happened, not what was expected.

**What we'd do differently:** add a control from the first memory test (lesson 4 scored 6 of 6, partly because the log file did the remembering), and commit each lesson's code as soon as it's built, not with its run (lesson 8's code has waited on the PC since 2026-11-23).

**Next:** run lesson 8 (the 40-case suite, saved traces and the second model as grader, checked against the owner's own grades), then lessons 9 and 10, then the two real-life scenarios.

---

## Sources

1. The saved lesson notebooks, `notebooks/lesson_01` to `lesson_07` in the repository, and their published pages under schirko.com/scott/agentic-engineering-worklog/lessons/.
2. The project's milestone plan, `docs/Site-Milestones.md`, 2026-12-21.

*Built from:* [Project-Brief.md](Project-Brief.md), [Beginning-End-Development-Guide.md](Beginning-End-Development-Guide.md) (Decisions), [DEVELOPMENT.md](DEVELOPMENT.md) (Build record), [ROADMAP.md](ROADMAP.md), [Site-Milestones.md](Site-Milestones.md) and the saved lesson runs. This document summarizes them and links back; it doesn't replace them.
