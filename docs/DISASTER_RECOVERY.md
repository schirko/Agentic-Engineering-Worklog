# Disaster recovery: rebuilding the project from scratch

How to rebuild the Agentic Engineering Worklog, and everything it produces, on a new or wiped PC, using only this repository and the local backups.

**Last checked against the working project:** November 28, 2026 (lessons 1 to 7 done, lesson 8 built and part-way through its run).

**Keep this document current.** Any change to how the project is set up, run or published must be reflected here in the same commit. The rule is in `docs/DEVELOPMENT.md`, and the change log is at the end of this file.

## Scope

**Covered here:** the PC setup, the code, the models, the notebooks, the data, the portfolio pages this project produces, and the presentation.

**Not covered here:** the hosting accounts and services (OVHcloud, Coolify, Neon, GitHub). This project has **no server or site of its own**: its pages are static files that live inside the portfolio site (the Schirko repo at `B:\Development\Python\Schirko\scott\`), which the portfolio project deploys to the VPS. The shared parts (the VPS, the Coolify install, its firewall and backups, and the GitHub account) are recovered once for every project, in IntelliDec Desk's `B:\Development\Python\IntelliDec-Desk\docs\Shared-Infrastructure-Recovery.md`; deploying the portfolio belongs to the portfolio project's own recovery documents. This guide stops at putting this project's files in the right place in that repo.

## What makes up the project

| Part | Where it lives | In Git? | How it's recreated |
|---|---|---|---|
| The agent (`worklog` package) | `worklog/` | Yes | Clone the repo |
| Lesson notebooks, with their saved results | `notebooks/` | Yes | Clone the repo. The saved outputs are the record of each run; they're not re-created by rerunning |
| Documentation | `README.md`, `docs/` (the IntelliDec standard set and the project's own documents; the list is in `docs/Beginning-End-Development-Guide.md`, Overview) | Yes | Clone the repo |
| Document pictures | `docs/images/` | Yes | Clone the repo; the results chart is redrawn by `tools/case_study_chart.py` |
| Python packages | `.venv/` | No | Rebuilt from `requirements-lock.txt` (step 3) |
| Local models | Ollama's model store | No | Downloaded again with `ollama pull` (step 4) |
| Real work log | `data/work_log.jsonl` | **No** (personal) | **Restore from the local backup** (step 5) |
| Test logs and traces | `data/demo_log_*.jsonl`, `data/eval_log.jsonl`, `data/traces/` | No | Re-created automatically when the notebooks or the suite run. Old traces only come back from the backup |
| PyCharm settings | `.idea/` | No | Recreated by opening the folder in PyCharm (step 7) |
| Build helpers | `tools/` | Yes | Clone the repo |
| The milestone plan | `docs/Site-Milestones.md` | Yes | Clone the repo. The portfolio's milestones page, lessons index and milestone line are built from it (step 8) |
| Portfolio pages | Schirko repo, `scott/agentic-engineering-worklog/` | In the Schirko repo; a copy of the project page is kept here in `portfolio/` | Step 8 |
| Card picture | Schirko repo, `scott/images/screenshots/agentic-engineering-worklog.png` | In the Schirko repo; a copy is kept here in `portfolio/` | Step 8 |
| Presentation exports (PDF, PowerPoint, web page, slide images, cover) | `presentation/` | Yes | Clone the repo |
| Presentation source (the Claude slide deck) | Claude artifact: https://claude.ai/artifact/95VpP2jvpWi8REGDvNsqHP | A full copy is in `presentation/deck-source/` | Step 9 |
| Presentation pictures | `presentation/tokens.png`, `presentation/cover_backdrop.png` | Yes | `presentation/charts.py` redraws them |

## What you need

### Hardware

- **A PC running Windows**, with about **15 GB of free disk space**: about 5.2 GB for `qwen3:8b`, 4.9 GB for `llama3.1:8b`, and room for Python packages.
- **An NVIDIA graphics card with about 12 GB of video memory in total** for good speed. The project was built on **two GTX 1060 6 GB cards**, where `qwen3:8b` used 5.9 GB and wrote about 17.5 tokens per second (lesson 1). A single **RTX 3060 12 GB** works as well or better; the PC has one now (December 2026), so runs from lesson 8 on are faster and their speeds aren't comparable with lessons 1 to 7. Without a suitable card, Ollama falls back to the main processor, which works but is several times slower.

### Software

| Software | Version used | Notes |
|---|---|---|
| Windows | 10 or 11, 64-bit | |
| NVIDIA graphics driver | Current | Needed for Ollama to use the video card |
| Python | **3.14.7** | Installed per user, at `C:\Users\<you>\AppData\Local\Programs\Python\Python314\` |
| Git | Current | |
| PyCharm | Current | Runs the notebooks (Jupyter support is built in) |
| Ollama | Record with `ollama --version` (see "Recorded versions") | Runs the local models |

## Rebuild, step by step

### 1. Install the software

Install the NVIDIA driver, Python 3.14, Git, PyCharm and Ollama, in that order. Start Ollama once from the Start menu; it then runs in the background (a llama icon near the clock).

### 2. Get the code

```powershell
mkdir B:\Development\Python
cd B:\Development\Python
git clone https://github.com/schirko/Agentic-Engineering-Worklog.git
```

The folder can live anywhere: the package works out its own paths. The documentation assumes `B:\Development\Python\Agentic-Engineering-Worklog`.

### 3. Rebuild the Python environment

```powershell
cd B:\Development\Python\Agentic-Engineering-Worklog
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-lock.txt
```

`requirements-lock.txt` has the exact version of all 101 packages from the working environment. If an exact version is ever unavailable, `pip install -r requirements.txt` installs just the four packages the project uses directly, and pip chooses the rest.

### 4. Download the models

```powershell
ollama pull qwen3:8b
ollama pull llama3.1:8b
```

`qwen3:8b` is the agent's model (all lessons). `llama3.1:8b` is the grader (lesson 8). `ollama list` should then show both.

### 5. Restore the data from the backup

Copy the `data` folder from the local backup into the project folder. The file that matters is **`data\work_log.jsonl`**, the real work log; everything else in `data` is test logs and traces that are re-created as needed.

If there's no backup, the agent starts with an empty log, and nothing else is affected.

### 6. Check that it works

```powershell
.venv\Scripts\activate
python -m worklog --log data\recovery_check.jsonl --once "Spent 2 hours on Herd Planner fixing the calving chart."
python -m worklog.evals
del data\recovery_check.jsonl
```

- The first command should save the entry and reply that it's saved. It uses a throwaway log, so the real one isn't touched.
- The second runs the full test suite (40 cases, about 10 minutes) and prints a score table. Compare it with "Known-good results" below. The model gives the same answers to the same input at temperature 0, so the score should match closely.

### 7. Open it in PyCharm

1. **File › Open**, and choose the project folder.
2. Set the interpreter to the project's `.venv`: **Settings › Project › Python Interpreter › Add Interpreter › Existing**, then choose `.venv\Scripts\python.exe`.
3. Open any notebook in `notebooks\`. The saved results are already in it; a notebook only needs to be run again to check it, or after a change.

### 8. Rebuild the portfolio pages

The pages are static files copied into the portfolio repo. To recreate them in `B:\Development\Python\Schirko\scott\agentic-engineering-worklog\`:

1. **Lesson pages:** export each notebook with `tools/export_lesson.py`, into `lessons\lesson-01.html` to `lesson-NN.html`. The titles used are:

| Notebook | Page | Title |
|---|---|---|
| `lesson_01_one_model_call.ipynb` | `lesson-01.html` | Lesson 1: One call to the model |
| `lesson_02_one_tool.ipynb` | `lesson-02.html` | Lesson 2: One tool |
| `lesson_03_the_loop.ipynb` | `lesson-03.html` | Lesson 3: The loop |
| `lesson_04_memory.ipynb` | `lesson-04.html` | Lesson 4: Memory |
| `lesson_05_a_real_job.ipynb` | `lesson-05.html` | Lesson 5: A real job |
| `lesson_06_ask_dont_guess.ipynb` | `lesson-06.html` | Lesson 6: Ask, don't guess |
| `lesson_07_guardrails.ipynb` | `lesson-07.html` | Lesson 7: Guardrails, approval and security |

   For example, from the project folder:

   ```powershell
   .venv\Scripts\activate
   $out = "B:\Development\Python\Schirko\scott\agentic-engineering-worklog\lessons"
   python tools\export_lesson.py notebooks\lesson_01_one_model_call.ipynb $out\lesson-01.html "Lesson 1: One call to the model" "Agentic Engineering Worklog"
   ```

   Repeat for each lesson, with the page name and title from the table.

2. **The project page:** copy `portfolio\index.html` to `scott\agentic-engineering-worklog\index.html`.
2a. **The milestones page and lessons index:** run `python tools\build_site_pages.py`. It writes `milestones\index.html` and `lessons\index.html` from `docs\Site-Milestones.md`, and refreshes the milestone line on the project page. Run it after step 2, so the copied page gets the current line.
3. **The presentation:** copy these from `presentation\` to `scott\agentic-engineering-worklog\presentation\`:
   - `agentic-engineering-worklog-story.html`
   - `agentic-engineering-worklog-story.pdf`
   - `agentic-engineering-worklog-story.pptx`
   - `agentic-engineering-worklog-story-slides.zip`
   - `cover.png`
4. **The card picture:** copy `portfolio\agentic-engineering-worklog.png` to `scott\images\screenshots\`, or make a fresh one with `tools\card_screenshot.py`.
5. **The portfolio card text** on the main portfolio page is owned by the portfolio project, not this one (see `docs/DEVELOPMENT.md`). The latest text this project gave for it is in "Recorded versions" below.

Every page must keep the portfolio rules: the noindex tag, the shared back bar, the favicons, and only `/scott/...` links. `export_lesson.py` adds all of these to the lesson pages. **This project never writes `scott/index.html` or `scott/styles.css`.**

Then commit and push the Schirko repo, and deploy as the portfolio project's own documents describe.

### 9. Rebuild the presentation, if the Claude deck is lost

The downloadable files in `presentation\` are complete on their own, so the presentation can be published without the deck. The deck only matters for editing it.

`presentation\deck-source\` is an exact copy of the deck's source files (checked against the live deck on November 28, 2026):
- `deck.json`: the slide order and fonts
- `deck.css`: the shared look, the same template as the meat-prices deck with green `#2E6A4C`
- `slides\*.html`: one file per slide, with the speaker notes

To rebuild it, ask Claude to create a new slide deck from these files. The two pictures, `presentation\tokens.png` and `presentation\cover_backdrop.png`, are uploaded again and their new addresses replace the `/_blob/...` links in `slides\memory.html` and `slides\cover.html`. Then export the PDF, PowerPoint and web page again from the deck's **Share › Export** menu. The slide images are made from the PDF, and `cover.png` is slide 1 at 800 × 450 (see the presentation section of `docs/DEVELOPMENT.md`).

## Known-good results

After a rebuild, rerunning a notebook should give the same results, because the model is deterministic at temperature 0. Lesson 6 was run twice on different days and gave identical tables; lesson 7 was run twice and gave identical results. Small differences, such as the order a model lists a tool's arguments in, don't matter.

| Lesson | Key results from the saved run |
|---|---|
| 1 | 17.5 tokens per second; 5.9 GB on the video cards |
| 2 | 6 of 6 |
| 3 | 6 of 6 |
| 4 | 6 of 6; prompt size 573 → 931 tokens over five turns |
| 5 | 6 of 6 with memory, 2 of 6 without |
| 6 | Ask rule alone: 5 of 9, 0 questions asked; with the named-project check: 9 of 9, 0 wrong saves |
| 7 | Harmful results: 4 of 8 with no checks, 0 of 8 with all checks |
| 8 | Not yet recorded: the run is in progress |

Rerunning lessons 1 to 5 today uses the current package, which now has the checks added in lessons 6 and 7. Their results can differ from the saved ones. For example, lesson 5's correction now asks for approval. The saved outputs are the record of each lesson as it was.

## Recorded versions

| Item | Value |
|---|---|
| Python | 3.14.7 |
| Python packages | `requirements-lock.txt` (101 packages, November 28, 2026) |
| `ollama` Python package | 0.6.3 |
| Agent model | `qwen3:8b` (about 5.2 GB download) |
| Grader model | `llama3.1:8b` (about 4.9 GB download) |
| Ollama program | *To record:* run `ollama --version` |
| Model IDs | *To record:* run `ollama list` and copy the ID column for both models |
| Portfolio card text | Sent December 20, 2026: "An AI agent built from scratch in Python, with no framework, on a free model running on my own PC. Seven lessons take it from one model call to a tested program with guardrails, each scored on a test set. The clearest result: an instruction to ask instead of guessing was ignored in all 27 runs, and a dozen lines of code fixed it." Status: In progress. Tools: Python, Ollama, Local LLMs, Jupyter |

## Emergency plan

This project has nothing online of its own, so "emergencies" are about losing something:

| What happened | What to do |
|---|---|
| The PC is lost or the drive fails | Rebuild from the Fallback Guide and steps 1 to 7 above; the work log comes back from the local backup (step 5) |
| The GitHub repository is lost or damaged | The PC's project folder is a full copy, with its history; push it to a new repository. If the PC is lost too, the local backup holds the folder |
| A model is withdrawn from the Ollama library | Look for the same model under its full tag (see "Recorded versions"); otherwise choose a replacement, change `MODEL` or `JUDGE_MODEL` in `worklog/config.py`, rerun the eval suite, and say in the lessons that later runs use a different model |
| An update changes how the agent behaves | Go back to the pinned versions in `requirements-lock.txt` and the recorded Ollama version, then rerun the eval suite and compare with "Known-good results" |
| The portfolio page is down or wrong | The portfolio project owns the site: tell it. This project can rebuild its own folder from step 8 |
| Something private is committed | See Security.md, "Incident plan" |

**Who to contact:** there's no host, registrar or paid service. GitHub support for the repository; the portfolio project for the public page.

## Restore tests

| Date | What was restored | Result |
|---|---|---|
| — | Not yet run. The first test is task E22 in Enhancements-and-Bugs.md: clone into a clean folder, rebuild the environment, run the checks, rebuild the pages into a test folder and compare | — |

Aim for one test a quarter, as the Project Documents Standard asks, and after any hardware change.

## Keeping it current

Update this document in the same commit whenever any of these change:

- a package is added, removed or upgraded: regenerate `requirements-lock.txt` with `pip freeze > requirements-lock.txt` and update the table above
- a model, or the Ollama version, changes
- a lesson is added, which means a new row in the page table in step 8 and in "Known-good results"
- a new kind of file is produced, or something moves
- the way pages or the presentation are published changes
- a helper script is added to `tools/`
- the hardware changes in a way that affects speed, such as the planned move to an RTX 3060

**Each quarter, or after a hardware change,** do a test recovery: clone the repo into a new folder and follow steps 2 to 6. The project folder can be anywhere, so this doesn't disturb the working copy. Record the date in "Restore tests" and the change log.

## Change log

| Date | Change |
|---|---|
| December 23, 2026 | Scope now links to the shared `Shared-Infrastructure-Recovery.md` for the VPS, Coolify and the GitHub account (instructions version 15). |
| December 21, 2026 | Added the Emergency plan and Restore tests sections (Project Documents Standard 11, section 3.7); restore tests moved from twice a year to each quarter; noted the RTX 3060. The new Fallback Guide points to steps 1 to 7 here rather than copying them. |
| December 20, 2026 | Added `docs/Site-Milestones.md` and `tools/build_site_pages.py`, which build the milestones page, the lessons index and the milestone line (step 8, part 2a). Lesson pages 1 to 7 re-exported with the new back bar. |
| November 28, 2026 | Written. Added `requirements.txt`, `requirements-lock.txt`, `tools/` (export, card screenshot, stand-in models), `presentation/deck-source/` and the `portfolio/` copy of the project page and card picture. |
