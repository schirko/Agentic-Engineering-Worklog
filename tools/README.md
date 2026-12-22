# Tools

Helper scripts used to build and publish the project. None of them is needed to *use* the agent.

| File | What it does | How to run it |
|---|---|---|
| `export_lesson.py` | Turns a lesson notebook into its portfolio page: the noindex tag, the shared back bar, the favicons, and output boxes that scroll sideways | `python tools/export_lesson.py notebooks\lesson_07_guardrails.ipynb lesson-07.html "Lesson 7: Guardrails, approval and security" "Agentic Engineering Worklog"` |
| `build_site_pages.py` | Builds the milestones page and the lessons index from `docs/Site-Milestones.md`, and refreshes the milestone line on the project page | `python tools/build_site_pages.py` (writes to the portfolio folder; pass another folder as the first argument to test) |
| `card_screenshot.py` | Makes the 1200 x 675 card picture from the project page | See the top of the file. Needs `pip install -r tools/requirements-tools.txt` and `playwright install chromium` |
| `standin/` | Stand-in models that imitate `ollama.chat` with fixed rules, used to check that a notebook or the test suite *runs* before the real model is used | See below |
| `case_study_chart.py` | Draws the results chart in `docs/Case-Study.md` (test cases passed with and without each lesson's fix) from saved lesson numbers | `python tools/case_study_chart.py` (needs matplotlib) |
| `../presentation/charts.py` | Draws the presentation's token chart and cover picture from saved lesson numbers | `python presentation/charts.py` (needs matplotlib) |

## The stand-in models

A stand-in replaces the real model with simple rules, so code can be tested in seconds without Ollama. It shows that the code runs and the checks work. It says **nothing** about how the real model behaves, so its numbers are never published (see `docs/DEVELOPMENT.md`).

- `standin_model.py`: handles every case in the lesson 8 test suite, and imitates the grader.
- `standin_lesson6.py`, `standin_lesson7.py`: the versions used to test lessons 6 and 7.
- `sitecustomize.py`: Python loads this file automatically when its folder is on `PYTHONPATH`, which is how the stand-in also reaches programs started from the notebook.

To use it for one PowerShell session only:

```powershell
$env:PYTHONPATH = "tools\standin"
python -m worklog.evals
Remove-Item Env:PYTHONPATH
```

**Never leave `PYTHONPATH` set to this folder,** or real runs will silently use the stand-in.
