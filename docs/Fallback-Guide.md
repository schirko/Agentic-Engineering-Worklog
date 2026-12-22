# Fallback Guide — Agentic Engineering Worklog

How to get the project's code and local setup running again on a new or rebuilt PC.

**One set of commands, kept in one place.** This project has no server, so its whole rebuild is one sequence, and the commands for it are already written, and tested, in [DISASTER_RECOVERY.md](DISASTER_RECOVERY.md), "Rebuild, step by step". This guide gives the order for the PC part and what each step needs, and points to the step there, so the commands can't drift apart in two files (task E25 asks the Desk whether one document may cover both). What's new here is the section on renaming or moving the project folder.

## What you need

- A Windows PC with about 15 GB free and, for good speed, an NVIDIA card with about 12 GB of video memory (DISASTER_RECOVERY.md, "Hardware").
- Python 3.14.7, Git, PyCharm, Ollama and the NVIDIA driver (DISASTER_RECOVERY.md, "Software").
- The local backup of the `data` folder, if the real work log is to come back.

## From a new PC to a running project

| # | Step | Where the commands are | You know it worked when |
|---|---|---|---|
| 1 | Install the NVIDIA driver, Python 3.14, Git, PyCharm and Ollama, then start Ollama once | DISASTER_RECOVERY.md, step 1 | The llama icon is near the clock |
| 2 | Clone the repository into `B:\Development\Python\Agentic-Engineering-Worklog` | step 2 | The folder has `worklog\`, `notebooks\`, `docs\` |
| 3 | Make the virtual environment and install the pinned packages from `requirements-lock.txt` | step 3 | `pip list` shows `ollama 0.6.3` |
| 4 | Download the models `qwen3:8b` and `llama3.1:8b` | step 4 | `ollama list` shows both |
| 5 | Copy `data\work_log.jsonl` back from the local backup | step 5 | The file is in `data\` (without a backup, the agent starts with an empty log) |
| 6 | Run the check: one entry into a throwaway log, then the eval suite | step 6 | The entry is saved, and the suite's scores match "Known-good results" |
| 7 | Open the folder in PyCharm and point it at `.venv\Scripts\python.exe` | step 7 | A notebook opens with its saved results |

**Configuration:** there are no secret files and no `.env`. Every setting is in `worklog\config.py` (the model names, the known projects, the limits and the check switches), which is in Git, so a clone has it.

**How to run it:** `python -m worklog` from the project folder, with the virtual environment active and Ollama running. Details in [Training-Guide.md](Training-Guide.md).

**How to run the tests:** each lesson notebook's own test cells (Run All in PyCharm), and, once lesson 8 is committed, the full suite with `python -m worklog.evals`. Build-time checks with the stand-in model, which never produce published numbers, are in DEVELOPMENT.md, in the section on testing with a stand-in model.

## Renaming or moving the project folder

The project already moved once, on 2026-11-19, from `B:\_Dev\Python` to `B:\Development\Python`. The code works out its own paths (`PROJECT_ROOT` in `worklog\config.py`), so the code itself needs nothing. These do:

1. **Rebuild the virtual environment.** Its `.exe` launchers keep the old path. Delete `.venv` and repeat step 3 above.
2. **Point PyCharm at the new `.venv`:** Settings › Project › Python Interpreter › Add Interpreter › Existing, then `.venv\Scripts\python.exe` in the new folder.
3. **Update the tools that use the path:**
   - IntelliDec Desk's `projects.json` (the Desk's entry for this project)
   - the local backup job, if it names the folder
   - this Claude project's instructions, and the folder connected to the Claude desktop app
   - `DEFAULT_SITE` in `tools\build_site_pages.py` and the paths in DEVELOPMENT.md and DISASTER_RECOVERY.md, only if the portfolio folder (`B:\Development\Python\Schirko`) moves too
4. **Check:** repeat step 6 above.

## Everything outside the PC

The GitHub repository, the model downloads, the portfolio pages and the presentation are rebuilt from [DISASTER_RECOVERY.md](DISASTER_RECOVERY.md), steps 8 and 9.
