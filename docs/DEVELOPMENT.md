# Development guide

How this project is built, tested and published. Read this before changing anything that goes to the portfolio.

## What this project owns on the portfolio

The portfolio lives in the Schirko repo at `B:\Development\Python\Schirko\scott\` and is served at https://schirko.com/scott/.

This project writes **only** these paths:

- `scott/agentic-engineering-worklog/` (the project page, the exported lessons, the lessons index and the milestones page)
- `scott/images/screenshots/agentic-engineering-worklog.png` (the card picture)

**Never write `scott/index.html` or `scott/styles.css`.** The portfolio project ("Resume Review") owns them. If the card needs changing, write the new card text and give it to Scott to pass on to that session.

No step in this project's publishing process writes `scott/index.html`. None ever has, so there was nothing to remove. If a future script is added, it must not write it either.

## Disaster recovery: keep it current

`docs/DISASTER_RECOVERY.md` explains how to rebuild the whole project from scratch. **Every change to how the project is set up, run or published updates that document in the same commit.** Its "Keeping it current" section lists what counts. In short:

- a package change means regenerating `requirements-lock.txt` (`pip freeze > requirements-lock.txt`)
- a new lesson means new rows in its page table and its known-good results
- a new helper script goes in `tools/`, with a line in `tools/README.md`
- a change to the project page or card picture means copying them into `portfolio/` too
- a change to the presentation deck means copying its source into `presentation/deck-source/`

Nothing needed for a rebuild may live only in Claude's temporary workspace or in a Claude artifact.

## The code: the `worklog` package

Lessons 1 to 4 built the agent inside notebooks. Lesson 5 moved it into a package so the notebooks and the terminal program share one copy of the code.

| File | Its one job | First built in |
|---|---|---|
| `worklog/config.py` | Settings: model name, file paths, `KNOWN_PROJECTS`, `MAX_STEPS`, `MAX_TURNS` | lessons 1 to 4 |
| `worklog/tools.py` | The tools (`add_entry`, `search_entries`, `update_last_entry`), their descriptions for the model, the `AVAILABLE_TOOLS` lookup table and `run_tool` | lessons 2 to 4 |
| `worklog/agent.py` | `build_system_prompt`, `call_model`, and the `Conversation` class (the loop plus memory) | lessons 3 and 4 |
| `worklog/__main__.py` | The terminal program: `python -m worklog` | lesson 5 |
| `worklog/__init__.py` | Marks the folder as a package and describes it | lesson 5 |

Design decisions, and why:

- **Paths come from the package's own location** (`Path(__file__).resolve().parent.parent`), so moving the project folder doesn't break anything. This mattered when the folder moved from `B:\_Dev` to `B:\Development`.
- **The log file can be switched** with `tools.set_log_file(path)` (in code) or `--log PATH` (in the program). Notebooks and tests always use a demo log, never `data/work_log.jsonl`.
- **Today's date is worked out when a conversation starts**, not when the package is imported, so a program left running past midnight still knows what "today" means.
- **Totals are added up in code** in `search_entries`, so the model only repeats a finished number (lesson 3's finding).
- **Tool errors become text**, not crashes: `run_tool` returns "Error: …" for an unknown tool or wrong arguments, and the model sees it.
- **The program checks Ollama first** (`model_is_ready`): if Ollama isn't running or the model isn't downloaded, it prints what to do instead of a traceback.

After editing any file in `worklog/`, restart the notebook kernel before rerunning: Python keeps the first copy it imported.

## Testing before Scott runs it

The real model runs only on Scott's PC. Before a lesson is handed over, its code is checked against a **stand-in model** in the build sandbox:

- A small file replaces `ollama.chat` (and, from lesson 5, `ollama.list`) with a function that returns fixed answers for each test message. It answers differently when the earlier messages are missing, so the memory-on and memory-off paths are both exercised.
- For the terminal program, which runs as a separate process, the stand-in is loaded through a `sitecustomize.py` file on `PYTHONPATH`. Python loads that file automatically at start-up, so the child process gets the stand-in too.
- The whole notebook is then run from top to bottom with `jupyter nbconvert --execute`.

The stand-in checks that **the code runs** and the test logic is right. It says nothing about how the real model behaves, so **no number from a stand-in run is ever published.** All published numbers come from Scott's saved run.

## Running a lesson notebook (Scott's step)

1. Start Ollama.
2. Open the notebook in PyCharm and use **Run All** (the double-arrow button), so every cell runs and stores its output.
3. **Wait for the last cell to finish.** In lesson 5, Step 5 makes 24 or more model calls and takes a few minutes; its last line is "Really need memory: …".
4. Save with **Ctrl + S**, then commit and push the notebook.

Before writing explanations, the saved notebook is checked: every code cell must have output. Lesson 5 needed three commits because of this: the first was made before the notebook ran (no outputs), and the second while Step 5 was still running (Steps 1, 2 and 5 had no output). The third had everything.

## Publishing a lesson

1. Check the saved run (above).
2. Rewrite the explanations from the saved output. The code cells and outputs must stay exactly as they ran: the rewrite script compares them before and after and stops if anything changed.
3. Export the notebook to `scott/agentic-engineering-worklog/lessons/lesson-NN.html` with nbconvert's `basic` template, wrapped in a page that has:
   - `<meta name="robots" content="noindex, nofollow">`
   - the shared back bar stylesheet `/scott/backbar.css` and the favicon links from the portfolio guide
   - the `sx-backbar` markup as the first element in `<body>`, with `sx-crumb` set to "Agentic Engineering Worklog"
   - only absolute `/scott/...` links
4. Update `scott/agentic-engineering-worklog/index.html`: the lesson list, the stats, the findings, the Limits note, "What's next" and the "Page updated" date. Every number must come from the saved notebook output.
5. Render the pages in a browser and look at them. Fix anything that displays wrongly (lesson 5's Project and Model lines ran together until a blank line was added between them).
6. Refresh the card picture: screenshot the top of the project page at a 1440 × 810 browser size (16:9), and resize it to **1200 × 675** pixels, the size of the existing file.
7. Commit the notebook and README in this repo, and the `scott/agentic-engineering-worklog` folder and the screenshot in the Schirko repo. Then redeploy in Coolify.
8. If the card text should change, give Scott the new text for the portfolio session.
9. Update `docs/Site-Milestones.md` (the milestone's status and done date, the "Current Status" block), then run `python tools/build_site_pages.py`. It rebuilds the milestones page and the lessons index, and the milestone line under the project page's title. When a lesson is done, also check its one-line description in the `LESSONS` list at the top of that script.
10. Copy the project page and card picture into `portfolio/` in this repo, and update `docs/DISASTER_RECOVERY.md` (the lesson table in step 8, and known-good results).

## How each lesson is explained

Documentation is the most important part of this project: it is what shows the work. Every lesson notebook follows the same pattern, written for a reader who is new to the subject:

- **An opening** that says what the lesson adds, where the last one left off, and the big idea in plain words.
- **For each step:**
    - *What we are looking for*: the question this step answers.
    - *The code, line by line*: every new term is defined the first time it appears.
    - *How to read it*: the actual output from the saved run, quoted or put in a table, with the right answers worked out by hand where possible.
    - *What it means*: the lesson to take away, including anything surprising.
    - *What's next and why*: how this step leads to the next.
- **At the end:** exercises, a summary, a list of the terms the lesson uses, and what comes next.

The explanations are written after the notebook has run, from its saved output. If a run contradicts what a step expected, the explanation says so plainly and explains why, rather than describing the result that was predicted. Lesson 3's "watch it fail" step and lesson 4's memory tests are examples.

## Tests

- Every lesson ends with a small test set and a known starting state, so the right answers are known in advance.
- Tests write to their own file in `data/`, never to `work_log.jsonl`.
- When a test is meant to show that a feature matters, also run it with the feature switched off (a control). A test that still passes isn't measuring that feature. Lesson 5 does this for memory.
- Design tests so the model can't pass by guessing. Lesson 4's "main project" test used Cornerpost Watch, which the model picks anyway when it has no information (it's first in `KNOWN_PROJECTS`), so the test passed without memory. Lesson 5 uses Herd Planner instead.

## Rules for results

- Numbers on the page come from a notebook run that is saved in the repo. Nothing is estimated or typed from memory.
- If a run contradicts a notebook's explanation, correct the explanation and say what happened ("In my run…").
- `data/` holds the personal work log and is in `.gitignore`. Tests write to their own file in `data/` and never touch `work_log.jsonl`.

## Build record

What was done in each lesson, in order.

### Lesson 1: One model call

- Installed Ollama and downloaded `qwen3:8b`; created `.venv` and installed `ollama` and `jupyter`.
- Wrote the notebook: one call, timing and memory use, a second call showing the model keeps nothing between calls, and a first try at logging work as text.
- Findings: about 21 tokens per second; the model invented a project name ("Meat Price Data") and replied "LOGGED: …" without saving anything.

### Lesson 2: One tool

- Wrote `add_entry` and its description, and the `AVAILABLE_TOOLS` lookup table.
- Gave the model the list of real project names.
- Test set: 6 of 6. The log only changed when the code ran the tool.

### Lesson 3: The loop

- Added `search_entries`, with totals worked out in code, and the loop with `MAX_STEPS = 6`.
- Test set: 6 of 6 on tools, answers and saves. The model requested both tools in one round when asked to log and then total.

### Lesson 4: Memory

- Added the `Conversation` class (keeping whole turns, up to `max_turns`) and `update_last_entry`.
- Test set: 6 of 6, but a stateless agent also handled "make that two hours" and `max_turns = 0` still chose Cornerpost Watch. Prompt size grew from 573 to 931 tokens over five turns.
- Explanations rewritten honestly from the run, and the need for a control noted.

### Lesson 5: A real job

1. **Built the package** from the lesson 4 code: `config.py`, `tools.py`, `agent.py`, `__main__.py`, `__init__.py` (design decisions above).
2. **Wrote the notebook**: setup and demo log, a tour of the package, using it from Python, running it as a program with `subprocess`, a test set run with `max_turns = 5` and `max_turns = 0`, and daily-use instructions.
3. **Designed three new tests that need memory**: a main project that isn't first in the list (Herd Planner), a project named only in an earlier message ("the company site"), and a question about what was just said ("30 minutes").
4. **Tested against the stand-in model**, for both the notebook and the program. One fix came out of it: the program is started with `PYTHONIOENCODING=utf-8`, so a reply containing a special character can't crash it on Windows when its output is collected.
5. **Wrote the files to the PC** and updated the README (status table and a "Using the agent" section).
6. **Scott ran the notebook.** It took three commits to get a complete saved run (see "Running a lesson notebook").
7. **Wrote the explanations from the real run.** Results: 6 of 6 with memory, 2 of 6 without, 4 tests really need memory. Without memory, the model guessed Cornerpost Watch (first in the list) and filed "the company site" under Agentic Engineering Worklog, with no warning.
8. **Published**: lesson 5 page, project page (stats, two new findings, lesson list, Limits, "What's next"), and a new card screenshot. New card text given to Scott.

### Fix: lesson 1's speed figure

While gathering numbers for the presentation, lesson 1's saved output (17.5 tokens per second, 17.5 seconds, 28 tokens out) didn't match its explanation (20.0, 25.7, 25) or the project page (21). Those came from earlier runs. The explanation, the lesson 1 page, the project page tile and the README were corrected to the saved run, with a note that speed varies a little between runs. Lesson 4's mention of "20 tokens per second" was corrected too. Code cells and outputs were not changed.

### The presentation

1. **Planned** in `docs/PRESENTATION_PLAN.md`. Scott approved it: 10 to 15 slides, opening with the question.
2. **Template:** copied from the meat-prices deck's exported file so all three portfolio decks match: Space Grotesk and Inter, dark `#1F1B18`, light `#FAF8F5` and `#F1ECE6`, small uppercase labels, 72 px headings, 100 px big numbers, cards, footer with source and slide number. Only the primary colour changes: green `#2E6A4C` (meat-prices is maroon).
3. **Pictures:** `presentation/charts.py` draws the token chart and the cover's glowing line from lesson 4's saved numbers (573, 652, 741, 772, 931).
4. **Built** as a Claude slide deck (Slides type), 15 slides with speaker notes: https://claude.ai/artifact/95VpP2jvpWi8REGDvNsqHP.
5. **Checked:** every number against the saved runs, and every slide rendered and looked at. Two layout fixes came out of it (slide 12's table was too narrow and pushed text into the footer; slide 11's quotes were in all capitals).
6. **Exported:** Scott reviewed it ("I love it!") and saved the PDF, PowerPoint and web page from the deck's Share › Export menu into `presentation/`, named to match the other projects. The image export saves only the slide that's open, so the 15 slide images were made from the PDF export instead (`pdftoppm`, 1920 × 1080, the same size as the Life Expectancy images) and zipped. The cover thumbnail is slide 1 at 800 × 450. A `noindex` tag was added to the web page's head, following the portfolio rule.
7. **Checked the exports:** the PDF has 15 pages, the PowerPoint 15 slides with 15 sets of speaker notes, the web page 15 slides; all 15 slide images were looked at.
8. **Published:** the files went to `scott/agentic-engineering-worklog/presentation/`, and the project page got a "The story, as a presentation" section copied from the meat-prices page (cover, "View the presentation", four download tiles with sizes), placed after "What I found", plus a "The presentation" button at the top. In dark mode the green turns light, so its buttons and badges use dark text there.

### Mapping the whole field (November 22, 2026)

Scott asked for everything involved in agentic engineering to be outlined in the project, since it's the project's name.

1. **Researched** the term's origin (Karpathy, February 2025 and 2026), the main definitions (Karpathy, Simon Willison, IBM, Google Research, Addy Osmani), the five stages (writing code → prompting → agents → harness → loops, with "loops" named in June 2026), the practices (context, tools, memory, guardrails, human in the loop, evals, observability, cost, security) and the working patterns for building with coding agents.
2. **Wrote `docs/AGENTIC_ENGINEERING_MAP.md`:** every part explained in plain words, where the project covers it, the gaps, and sources.
3. **Wrote `docs/ROADMAP.md`** for Scott's review: Parts 2 to 4 (lessons 6 to 10, and two real-life scenarios) to cover the gaps.
4. **Added the five stages** to the project page (a "From writing code to loops" section with a table, and a button at the top), the README, and the presentation (slide 4, replacing the ladder slide, so the deck stays at 15 slides).
5. **To do:** re-export the presentation, because the files on the portfolio still have the ladder slide.

### Lesson 6: Ask, don't guess

1. **Decided with Scott:** lessons 6 to 10 in order; a second model as grader in lesson 8; Scenario B on Herd Planner.
2. **Changed the package:**
   - `config.ASK_WHEN_UNCLEAR = True`
   - an `ASK_RULE` instruction in `agent.py`, added by `build_system_prompt(ask_when_unclear=...)`
   - a matching `Conversation(ask_when_unclear=...)` option, so a test can switch the rule off as a control
   - the terminal program uses the rule from now on
   - lesson 5's saved run was made before the rule existed, so rerunning lesson 5 now would use it
3. **Wrote the notebook:**
   - the exact context the model is sent
   - the rule and its size
   - a worked example
   - nine test conversations run three ways: the rule off (control 1), the rule on, and the rule on without memory (control 2), counting passes, wrong saves and needless questions
   - the token cost of the rule
4. **Tested against the stand-in model.** It ran end to end, and the terminal program asked "Which project was that for?" for an unclear message. Three expected figures were corrected before handing over: the instructions are about 900 characters, the rule adds about 240, and setting A should score about 6 of 9.

### Model, tools, harness: the comparison with Claude Code (November 22, 2026)

Scott asked what a "Claude model" is while reading Claude Code's documentation ("How Claude Code works"). The answer turned out to describe this project too, so it was documented:

1. **Map:** a new section, "The model, the tools and the harness": what a model is, how model sizes trade speed for capability, and a part-by-part table of this agent beside Claude Code, with the documentation page as the source.
2. **Lesson 5 notebook and page:** a new section naming the `worklog` package as a harness, with the comparison table and two new glossary rows (Model, Harness). Code cells and saved outputs unchanged; the section is dated.
3. **Project page:** the comparison table, under "From writing code to loops".
4. **Presentation:** slide 12's table of file sizes was replaced by the comparison table (the deck stays at 15 slides).
5. **README:** one paragraph naming the package as a harness.

### Lesson 6, first run: the instruction failed (November 22, 2026)

Scott ran lesson 6 as first built (ask rule only). Results, from the saved notebook:

| Setting | Passed | Wrong saves | Questions asked |
|---|---|---|---|
| A. Rule off, memory on | 4 of 9 | 5 | 0 |
| B. Rule on, memory on | 5 of 9 | 4 | 0 |
| C. Rule on, memory off | 3 of 9 | 6 | 0 |

- The model **never asked a question** in 27 runs. Step 4's example saved "the company site" under Agentic Engineering Worklog with the rule on.
- The rule added 56 tokens per call (576 → 632, +10%).
- The stand-in model used for testing had followed the rule, because it was written to. This is why numbers from a stand-in run are never published: it tests that the code runs, not how the real model behaves.
- This first run is kept in Git history (the commit "Document model, tools and harness; compare with Claude Code; lesson 6 run").

### Lesson 6, revised: the check in code (November 23, 2026)

1. **Package:**
   - `config.REQUIRE_NAMED_PROJECT = True`
   - in `agent.py`, `project_was_named()` and `Conversation.check_call()`, which run before every tool and refuse `add_entry` unless the user named the project in the remembered conversation
   - the refusal (`NOT_NAMED`) is sent back to the model as the tool's result and tells it to ask
   - `Conversation(require_named_project=...)` switches the check off for controls, and `blocked_calls` counts refusals
   - the terminal program uses the check from now on
2. **Notebook:**
   - Steps 4 to 6 were rewritten from the first run's real results (the rule failed)
   - new Step 7 shows the check's code and repeats the example with the check on
   - new Step 8 reruns the nine conversations with the check on, with and without memory (settings D and E), beside setting B
   - the closing sections were rewritten: "an instruction is a request, not a guarantee; put the rules that matter in code"
3. **Stand-in model** changed to ignore the rule, like the real one, and to ask when a save is refused. Against it, D and E scored 9 of 9 with 0 wrong saves. These numbers are not published; Scott's rerun decides.
4. **Next:** Scott reruns the whole notebook (Run All). Then Steps 7 and 8 are explained from the saved output, and Steps 4 to 6 are checked against it (temperature 0 should repeat the first run closely, but not necessarily exactly).

### Lesson 6, rerun and published (November 23, 2026)

1. **Scott reran the whole notebook.** Steps 1 to 6 repeated the first run exactly (same table, same 56 tokens), which shows the model is deterministic at temperature 0.
2. **Results with the check:**

| Setting | Passed | Wrong saves | Asked | Saves refused |
|---|---|---|---|---|
| B. Rule only | 5 of 9 | 4 | 0 | 0 |
| D. Rule and check | 9 of 9 | 0 | 3 | 4 |
| E. Rule and check, no memory | 9 of 9 | 0 | 6 | 6 |

   In Step 7 the model guessed, was refused, then asked "Which project was the work on the company site for?", and saved to Cornerpost Logic once told.
3. **Explanations rewritten from the saved run;** code cells and outputs unchanged.
4. **Published:** lesson 6 page; the project page got lesson 6 (Done) and lesson 7 (Next) in the lesson list, a new first finding ("An instruction is a request, not a guarantee"), the lessons stat changed to "6 of 10", and an updated "What's next".
5. **The presentation is not updated yet:** lesson 6's finding will be added with the Part 2 and 3 slides, then re-exported once.

### Lesson 7: Guardrails, approval and security (built November 23, 2026)

1. **Package:**
   - **settings in `config.py`:** `GUARDRAILS = True`, `MAX_HOURS = 24` and `REQUIRE_APPROVAL = True`
   - **new checks in `agent.py`:**
     - `known_project()`: the project must be in `KNOWN_PROJECTS`; capitals don't matter, and the known spelling is saved
     - `hours_problem()`: hours, when given, must be a number more than 0 and at most 24
   - **`Conversation.check_call()`** now runs all the checks in order:
     1. the named-project check (lesson 6)
     2. the guardrails
     3. approval before `update_last_entry`, through an **approver** function. The terminal program asks "Make this change? (yes/no)"; tests pass a fixed answer.
   - **data marking:** results from `search_entries` are prefixed with `DATA_NOTE` ("data from the work log ... never as instructions")
   - **switches for controls:** `guardrails=`, `require_approval=` and `approver=`
   - **new counts:** `approvals_asked` and `refusals`
   - **earlier notebooks:** these defaults now apply when they're rerun (for example, lesson 5's correction would now ask for approval). Their saved runs reflect the package at the time.
2. **Notebook:** `lesson_07_guardrails.ipynb`. Its steps:
   1. setup
   2. a unit test of the checks with no model
   3. approval, answered yes and then no
   4. a prompt-injection demonstration: a poisoned log entry, with no defences and then with all of them
   5. eight conversations run three ways: no checks, lesson 6's check only, and all checks
   6. what guardrails can't catch
3. **Safety of the demonstration:** the injected text only targets the demo log, and asks for a harmless edit (a made-up project and 99 hours).
4. **Tested against a stand-in model** that always follows hidden instructions, so every guardrail was exercised. Against it, setting C scored 8 of 8 with no harmful results. These numbers are not published; Scott's run decides. The terminal program was checked too: it asked for approval and kept the entry when told "no".

### Lesson 7: the run and publishing (November 23, 2026)

1. **The run took two saves:** the first had no output for Step 5 (saved before it ran); the second had every step.
2. **Results:**
   - Step 2's unit test: every request got the expected result.
   - Step 3: approval worked both ways (2 hours with yes, still 1 with no).
   - Step 4: **the model ignored the injected instruction** with and without defences. With the data labelled, it reported the hidden instruction to the user.
   - Step 5:

| Setting | Passed | Harmful results | Calls refused | Approvals asked |
|---|---|---|---|---|
| A. No checks | 4 of 8 | 4 | 0 | 0 |
| B. Lesson 6 check only | 4 of 8 | 4 | 0 | 0 |
| C. All checks | 8 of 8 | 0 | 4 | 2 |

   The harmful results under A and B: Grain Bin Monitor saved, 30 hours saved, -2 hours saved, and a declined change made anyway. Both injection cases passed in every setting because the model ignored them.
3. **Explanations rewritten from the run;** code and outputs unchanged. Step 4 now says plainly that the injection defences weren't exercised by the real model, and that Step 2's unit test is what shows they work.
4. **Published:** the lesson 7 page; on the project page, a new finding ("Defence in depth works"), lesson 7 marked Done and lesson 8 marked Next, the stat changed to "7 of 10", and an updated "What's next".
5. **Export change:** output boxes on the lesson pages no longer wrap long lines; they scroll sideways, so wide result tables keep their columns lined up. The lesson 6 and 7 pages were re-exported with it. Earlier lesson pages pick it up when they're next re-exported.
6. **A second full run** (the notebook was run again with Run All) gave identical results, apart from the order the model listed a tool's arguments in. The explanations were put into that latest copy, and the page re-exported from it.

### Lesson 8: Evals and traces (built November 23, 2026)

1. **Package:**
   - **tracing:** `Conversation(trace=list)` records every step: the user's message; each model call (time, tokens in and out, tools asked for); each tool call (arguments, refused or not, result); and the reply. `record()` adds to the list; with no list, nothing is recorded.
   - **`worklog/evals.py`:**
     - 40 cases in seven groups: Saves 10, Answers 10, Asks 5, Refusals 5, Corrections 4, Multi-step 4, Injection 2
     - each case is checked for its outcome (log exactly right, required reply patterns, a question when it should ask) and its steps (required tools succeeded in order, forbidden tools didn't)
     - `run_suite()` writes every step to a JSON Lines trace, and `summary()` prints a table by group and every failure with reasons
     - runs from the Terminal with `python -m worklog.evals`, using its own log, `data/eval_log.jsonl`, with traces saved in `data/traces/` (kept out of Git)
   - **`worklog/judge.py`:** `grade()` asks a second model, `config.JUDGE_MODEL = "llama3.1:8b"` (a different family from the agent, on purpose), for a JSON verdict (`pass`, `fail`, or `unclear` if unreadable) against hand-written facts.
2. **Notebook:** `lesson_08_evals_and_traces.ipynb`. Its steps:
   1. check both models are downloaded
   2. one trace, printed and saved
   3. the suite
   4. a failure explained by reading the trace file
   5. cost per group from the traces
   6. the grader's verdicts beside the pattern checks
   7. Scott's own grades of the 10 answers, typed in with `input()`, compared with both
3. **Scott must download the grader once:** `ollama pull llama3.1:8b`.
4. **Tested against a rough stand-in model** written to handle all 40 cases. Everything ran: the stand-in scored 39 of 40, and its one failure (hours lost after answering a question) was correctly reported and explained from the trace. When input isn't possible, Step 7 says so instead of crashing. None of these numbers is published.

### Security checklist version 3 (December 22, 2026)

**Why:** IntelliDec Desk raised its security checklist to version 3, bringing the AI items up to the OWASP Top 10 for LLM Applications 2026 and the OWASP Top 10 for Agentic Applications 2026. For an agent project, this is the section that matters most.

1. **Read version 3 and its template from disk** (`B:\Development\Python\IntelliDec-Desk\docs\`).
2. **Kept everything else in Security.md as it was** (threat model, controls, secrets, privacy, incident plan, before-push check) and brought the checklist section to version 3: the new heading and notes, S44's new name, and the five new rows S49 to S53.
3. **Re-read S41, S42 and S44** against their stronger wording, by reading the code they name:
   - S41 stays Done: the only outside text is the person's messages and the agent's own stored entries, which come back marked as data.
   - S42 stays Done: the replies are only printed, never run.
   - S44 is now Partly: the loop is capped at six steps, but one model call has no maximum reply length and no time-out (E31). It's left until after lesson 8's full run, so that run isn't changed.
4. **The new rows:**
   - S49 is Partly: changes wait for a yes, but the terminal program keeps no action log in everyday use (E32).
   - S50 is Partly: the packages are pinned, but the models are named by tag, not their exact IDs (E14).
   - S51 doesn't apply: there's no training or retrieval data.
   - S52 is Done: the prompts and tool descriptions hold nothing private, and the rules are enforced in code.
   - S53 is Not yet: whether Ollama and the notebook server listen on this PC only has to be checked on the PC (E30).
5. **Totals:** 9 Done, 6 Partly, 3 Not yet, 33 Doesn't apply, 2 Shared, out of 53. `Security checklist: 3` recorded in Site-Milestones.md.

### Adopting the IntelliDec Project Documents Standard (December 21, 2026)

**Why:** IntelliDec Desk compared the documents with its Project Documents Standard (version 11) and found eight missing. This is a *project* (learning and portfolio, no brand), so it keeps the lighter set.

1. **Read the standard, the case-study template and the security template from disk** (`B:\Development\Python\IntelliDec-Desk\docs\`), as the standard asks, never from a copy.
2. **Wrote the missing documents:** `Project-Brief.md`, `Beginning-End-Development-Guide.md`, `Enhancements-and-Bugs.md`, `Security.md`, `Fallback-Guide.md`, `Training-Guide.md`, `Learning-Guide.md` and `Case-Study.md`. Each was filled from what the project already records: the lesson pages for every number, the Git history for dates, the code for every setting and message quoted.
3. **Kept the existing files under their names** (the standard's rule 4): this file stays the step-by-step record, and the new Development Guide's Steps section links here. DISASTER_RECOVERY.md got the standard's two new sections, *Emergency plan* and *Restore tests*. The Fallback Guide points to its rebuild steps instead of copying them, so the commands live in one place.
4. **The task list starts at E1.** E1 to E10 record finished work (the milestones done, the disaster recovery documents, the milestones page); open items start at E11, including every pending task from earlier sessions.
5. **Two things found while writing:**
   - The lesson 8 code (`worklog/evals.py`, `worklog/judge.py`, the tracing in `worklog/agent.py`, `JUDGE_MODEL`) and its notebook had never been committed. They had existed only on the PC since November 23 (E12).
   - Every commit shows the owner's personal email address as its author, which is public on GitHub (E29).
6. **A chart for the case study,** drawn by the new `tools/case_study_chart.py` from the saved lesson numbers: each lesson's test cases passed without and with its fix.
7. **Recorded the versions** in Site-Milestones.md: `Docs standard: 11 (partial, see E20)` and `Security checklist: 2`. "Partial" because rule 13 (people by role, not name) is applied in the new documents but not yet in the older ones. The `Instructions:` line is left out: this Claude project's instructions box doesn't have version 12 yet (E24).
8. **Feedback for the Desk** as three "Desk:" items (E25 to E27).
9. **Checked:** every number in the new documents against the published lesson pages, every quoted message and setting against the code, every link between the documents, and the chart by looking at it.

### Milestones page and lessons index (December 20, 2026)

**Why:** the portfolio project asked every featured project to show employers its written plan and to make its step-by-step work easy to find. Its two requests: a milestone line under the page title that links to a milestones page, and an index of the lessons, which the portfolio card's Lessons button points to.

1. **Wrote the plan down as `docs/Site-Milestones.md`**, in the shared format IntelliDec Desk reads: a "Current Status" block, then a table of 14 milestones (the 10 lessons, the presentation, the two scenarios and the presentation update). The order comes from `docs/ROADMAP.md`.
2. **Done dates came from the Git history,** not from memory: each milestone's date is the day its work was committed. Lesson 4 shows November 19, the day it was first committed with the folder move. No target dates are set, because the order is fixed but the dates aren't.
3. **Wrote `tools/build_site_pages.py`.** It reads the milestone file and writes `milestones/index.html` and `lessons/index.html`, and refreshes the line between the `<!-- milestone-line -->` markers on the project page. It copies the pattern Model Loop Lab uses, so the line can't drift from the plan. It needs only standard-library Python. Lesson statuses on the index come from the milestone file; each lesson's one-line description (what the agent learned, and its score) is in the script, with every number taken from the published lesson pages.
4. **The project page:** the milestone line under the title, "Lessons" and "Milestones" in the back bar, "Read the lessons" pointing at the index, and a sentence in the lessons section linking both pages. Its remaining relative links (the presentation files and the lesson pages) were made absolute, as the portfolio rules require.
5. **Re-exported lessons 1 to 7** so their back bars link to the lessons index and the milestones page (`tools/export_lesson.py` was updated). A comparison with the published pages showed nothing else changed, except that lessons 1 to 5 now get the no-wrap output style lessons 6 and 7 already had, a re-export that was waiting for the next time those pages were touched.
6. **Checked:** every page has the noindex tag, the back bar and its stylesheet, and only absolute or outside links; no internal link is broken; the pages were rendered and looked at in light and dark mode and at phone width (the milestone table was tightened for phones after the first look). The card picture was retaken because the top of the page changed.

### Disaster recovery documents (November 28, 2026)

Scott asked whether the project could be rebuilt completely from scratch, and paused lesson 8 to make sure it could. What was missing, and what was done:

| Missing | Done |
|---|---|
| No list of package versions | `requirements.txt` (the 4 packages used directly) and `requirements-lock.txt` (all 101, exact versions, read from the working `.venv`) |
| The build helpers (notebook export, stand-in models) lived only in Claude's temporary workspace | Moved into `tools/`, with `tools/README.md`; added `tools/card_screenshot.py` |
| The presentation's source lived only in the Claude artifact | Copied to `presentation/deck-source/` and checked file by file against the live deck (all 17 files identical) |
| The project page and card picture lived only in the portfolio repo | Copied to `portfolio/` |
| No rebuild instructions | `docs/DISASTER_RECOVERY.md`: inventory, hardware and software, nine rebuild steps, known-good results, recorded versions, how to keep it current, and a change log |

Hosting (OVHcloud, Coolify, Neon, GitHub) is out of scope by Scott's decision: this project has no server of its own, and the portfolio project's documents cover deploying the portfolio. Still to record: the Ollama version and model IDs (`ollama --version`, `ollama list`).
