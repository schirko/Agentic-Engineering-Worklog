# Training Guide — Agentic Engineering Worklog

How to set up, configure and run the project from a known-good state: the PC already has the project folder, its `.venv` and the models (if not, start with [Fallback-Guide.md](Fallback-Guide.md)). Written for someone who is new to the project.

## 1. Before anything: start Ollama

Ollama runs the models. Start it from the Windows Start menu; a llama icon appears near the clock. Nothing else needs doing once it opens. Check it in PyCharm's Terminal:

```powershell
ollama list
```

Both `qwen3:8b` (the agent) and `llama3.1:8b` (the grader for lesson 8) should be listed. If one is missing: `ollama pull qwen3:8b` or `ollama pull llama3.1:8b`.

## 2. Using the agent

From the project folder, in PyCharm's Terminal:

```powershell
cd B:\Development\Python\Agentic-Engineering-Worklog
.venv\Scripts\activate
python -m worklog
```

- **Logging work:** type it the way you'd say it: "Spent 2 hours on Herd Planner fixing the calving chart." The agent saves an entry and says so.
- **Asking about work:** "How many hours have I logged on Herd Planner today?" Totals are worked out in code, not by the model.
- **Correcting the last entry:** "Actually that was 3 hours." The agent shows the change and asks "Make this change? (yes/no)". Nothing changes until you type yes.
- **When the project isn't clear,** the agent asks which project instead of guessing.
- **To stop:** type `quit`, or press Ctrl + C.

Options:

| Option | What it does | Example |
|---|---|---|
| `--once "message"` | Handle one message and exit | `python -m worklog --once "1 hour on Cornerpost Watch alerts"` |
| `--log PATH` | Use another log file, such as a demo or test log | `python -m worklog --log data\demo.jsonl` |
| `--quiet` | Hide the tool steps; show only the replies | `python -m worklog --quiet` |

The real log is `data\work_log.jsonl`. It's never committed to Git.

## 3. Configuration

Every setting is in `worklog\config.py`. The ones you're likely to change:

| Setting | What it does | Default |
|---|---|---|
| `KNOWN_PROJECTS` | The project names the agent may save under. A new project must be added here first, or saves to it are refused | Cornerpost Watch, Cornerpost Logic, Herd Planner, Agentic Engineering Worklog |
| `MODEL` | The agent's model | `qwen3:8b` |
| `JUDGE_MODEL` | The grader's model (lesson 8) | `llama3.1:8b` |
| `MAX_HOURS` | The most hours one entry may have | 24 |
| `MAX_STEPS` | The most rounds of tool use per message | 6 |
| `MAX_TURNS` | How many earlier turns the agent remembers | 5 |

The switches `ASK_WHEN_UNCLEAR`, `REQUIRE_NAMED_PROJECT`, `GUARDRAILS` and `REQUIRE_APPROVAL` are all on. The lessons turn them off only inside their tests, as controls. Leave them on for real use: lessons 6 and 7 show what goes wrong without them.

## 4. Running a lesson notebook

1. Start Ollama.
2. In PyCharm, open the notebook from `notebooks\` and click **Run All** (the double-arrow button at the top).
3. Wait for the last cell to finish. Some lessons make dozens of model calls; lesson 8's suite takes about 10 minutes, and its Step 7 asks you to grade ten answers with `y` or `n`.
4. Save with **Ctrl + S**.
5. Commit and push the notebook (the commands come with each lesson).

Every number in a lesson's explanations is taken from this saved run, so save only after the last cell has finished.

## 5. Running the test suite

Once lesson 8 is committed:

```powershell
cd B:\Development\Python\Agentic-Engineering-Worklog
.venv\Scripts\activate
python -m worklog.evals
```

It runs 40 test cases in seven groups (saves, answers, asking, refusals, corrections, multi-step, injection), prints a score table, and saves a trace of every step to `data\traces\`. It uses its own test logs, never the real one. Compare the scores with "Known-good results" in DISASTER_RECOVERY.md.

## 6. Publishing a lesson and rebuilding the portfolio pages

The steps are in DEVELOPMENT.md, "Publishing a lesson". In short: rewrite the explanations from the saved run, export the page with `tools\export_lesson.py`, update the project page, mark the milestone Done in `docs\Site-Milestones.md` and run:

```powershell
cd B:\Development\Python\Agentic-Engineering-Worklog
.venv\Scripts\activate
python tools\build_site_pages.py
```

That rebuilds the milestones page, the lessons index and the milestone line on the project page.

## 7. When something doesn't work

| What you see | Why | What to do |
|---|---|---|
| "Can't reach Ollama. Start it from the Windows Start menu" | Ollama isn't running | Start it, then try again |
| "The model qwen3:8b isn't downloaded" | The model is missing | `ollama pull qwen3:8b` |
| `ResponseError: model 'llama3.1:8b' not found (status code: 404)` | The grader model is missing (happened in lesson 8 on 2026-11-24) | `ollama pull llama3.1:8b`, then rerun |
| The agent says a project "isn't a known project" | A guardrail: the name isn't in `KNOWN_PROJECTS` | Add it to `KNOWN_PROJECTS` in `worklog\config.py` |
| The agent asks which project | It wasn't named in the conversation (the named-project check refused the save and told the model to ask) | Answer with the project's name |
| Replies are very slow, under about 5 tokens per second | The model is running on the processor, not the graphics card | Close other programs using the card; check with `ollama ps` |
| A notebook's explanations don't match its output | It was saved before the last cell finished | Run All again, wait for the end, save |

## Upkeep

| How often | Job | How |
|---|---|---|
| Monthly | Check for package and Ollama updates | In the venv, `pip list --outdated`; `ollama --version`. Update on purpose, one thing at a time, then rerun the eval suite and regenerate `requirements-lock.txt` (`pip freeze > requirements-lock.txt`). Tracked as E28 |
| Monthly | Check the backup has the work log | The local backup holds a recent `data\work_log.jsonl` |
| Monthly | A live call to each outside service | `ollama list` shows both models; `git fetch` reaches GitHub |
| Quarterly | Restore test | Clone into a clean folder and follow the Fallback Guide; record it in DISASTER_RECOVERY.md, "Restore tests" (first one: E22) |
| Quarterly | Link check of the portfolio pages | Open the project page, the lessons index and the milestones page; every link works |
| Yearly | Review the goals in the Project Brief | Is the agent still used? Is the plan still right? |

Each job done is logged in the change log of [Beginning-End-Development-Guide.md](Beginning-End-Development-Guide.md).
