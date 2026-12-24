# Enhancements and Bugs — Agentic Engineering Worklog

The one task list for this project. Started 2026-12-21; items E1 to E10 record work finished before then, taken from the milestones and the Git history.

**Priority:** High = blocks the next milestone or risks losing work; Medium = needed for a planned milestone or the documents standard; Low = worth doing when nearby work touches it.

**Numbering:** E1, E2, … in the order items are added. Never renumbered. Items that wait on the owner start "Owner:". Suggestions for IntelliDec Desk start "Desk:".

## Open

| # | Type | Description | Priority |
|---|---|---|---|
| E11 | Enhancement | Milestone 9: Lesson 8, Evals and traces. Owner: run `ollama pull llama3.1:8b`, then Run All in PyCharm (Step 7 asks for ten y/n grades), save and push. Then rewrite the explanations from the saved run and publish the page. The run will be on the RTX 3060, so its speeds aren't comparable with lessons 1 to 7 | High |
| E13 | Enhancement | Lesson 8 notebook, "Before you run it": add "if Step 1 says MISSING, run `ollama pull llama3.1:8b` first" (promised after the 404 on 2026-11-24) | Medium |
| E14 | Enhancement | Owner: send the output of `ollama --version` and `ollama list`. The 12-character ID beside each model goes in DISASTER_RECOVERY.md "Recorded versions" and Security.md S50: a tag such as `qwen3:8b` isn't a pin, because a later pull can move it to new weights. If a later pull changes an ID, treat it as a new model and rerun its tests (the Desk, 2026-12-22). Closes most of S50 | Medium |
| E15 | Enhancement | Milestone 10: Lesson 9, an outer loop: a maker model proposes changes and the eval suite (lesson 8) decides which to keep, with a state file | Medium |
| E16 | Enhancement | Milestone 11: Lesson 10, a loop that runs on its own: an evening summary through Windows Task Scheduler, with a skill file and state; the scheduled job goes in DISASTER_RECOVERY.md in the same change | Medium |
| E17 | Enhancement | Milestone 12: Scenario A, two weeks of real use of the agent on the owner's real work log, written up as a case study | Medium |
| E18 | Enhancement | Milestone 13: Scenario B, a Herd Planner feature built with a coding agent, from spec to shipped | Medium |
| E19 | Enhancement | Milestone 14: the presentation updated for Parts 2 to 4 (the current downloads lack the stages slide and the lesson 6 to 8 findings), then one re-export of every format | Low |
| E20 | Enhancement | Docs standard rule 13 (version 8): replace the owner's name with "the owner" in the older documents and comments (DEVELOPMENT.md, ROADMAP.md, AGENTIC_ENGINEERING_MAP.md, PRESENTATION_PLAN.md, DISASTER_RECOVERY.md, README.md, and comments in `tools/`). Quotes keep their words, with "[the owner]" inside them. The lesson notebooks and pages are written in the first person on purpose and published on the employer portfolio, where the name is allowed; see E26. This is what keeps **Docs standard:** at "11 (partial)" | Medium |
| E21 | Enhancement | Owner: OK to delete the four leftover files `presentation/agentic-engineering-worklog-story.pdf.html`, `.pdf.pdf`, `.pdf.png` and `.pdf.pptx`? They are copies from a mis-named export and are in Git | Low |
| E22 | Enhancement | First restore test (Disaster-Recovery, Restore tests): clone the repository into a clean folder, rebuild the virtual environment from `requirements-lock.txt`, run lesson 7's checks with the stand-in model, rebuild the portfolio pages with `tools/build_site_pages.py` and `tools/export_lesson.py` into a test folder, and compare them with the live files | Medium |
| E23 | Enhancement | Owner: on GitHub, turn on secret scanning and Dependabot alerts for `schirko/Agentic-Engineering-Worklog` (Settings → Security), then mark Security.md S21 and S46 Done (security checklist) | Medium |
| E25 | Enhancement | Desk: standard 3.7 and 3.8, for a project with no server, allow one document to cover both the Fallback Guide and Disaster-Recovery (or say which one owns the shared steps), because this project's rebuild (clone, venv, Ollama models, portfolio pages) is one sequence, and splitting it means the same steps in two files. For now Fallback-Guide.md covers the PC and links to DISASTER_RECOVERY.md for the rest | Low |
| E26 | Enhancement | Desk: standard rule 13, say whether first-person writing without a name ("my PC", "my work log") is fine in a portfolio project's notebooks and published pages, because the lessons are written as the owner's own record and are shown only on the employer portfolio, where the owner may be named | Low |
| E27 | Enhancement | Desk: the documents letter's live-address question, say what to give when a project's public page is a folder on another project's site (here, the portfolio), because the Site up / down check would then be testing the portfolio site, which the portfolio project already reports | Low |
| E28 | Enhancement | Monthly upkeep (Training-Guide, Upkeep): check `pip list --outdated` in the virtual environment and the Ollama version, update on purpose, rerun the eval suite, and log it in the Development Guide's change log. First check due 2027-01 | Low |
| E31 | Enhancement | Security checklist S44: bound each model call: a maximum reply length (Ollama's `num_predict` option) and a time-out on the Ollama client, both set in `worklog/config.py`. Do it after lesson 8's full run, so that run isn't changed, and rerun the suite to show nothing else changed | Medium |
| E32 | Enhancement | Security checklist S49 (the Desk's wording, 2026-12-22): saving a new entry needs no approval if all six hold in code: (1) it adds and never overwrites, (2) it stays in the project's own data, (3) it's validated before saving, (4) it's logged, (5) there's a limit on how many it can save per run, (6) a person can review and remove it. Already in code: 1, 2 and 3 (guardrails). To add: 4, an action log for the terminal program (the lesson 8 traces cover only notebook and suite runs); 5, a cap on saves per message; 6, a way to review and remove an entry (today only the last entry can be corrected, and only by hand in the log file otherwise). Fits lesson 10, where the agent first runs unattended | Low |
| E33 | Enhancement | Instructions 15, tests: add unit tests that run without Ollama (pytest), for the parts that are plain code: the named-project check, the known-project and hours guardrails, the approval path, the data marking, the tools on a throwaway log and `tools/build_site_pages.py`'s parsing of Site-Milestones.md. Today the checks before a push are the lesson notebooks' own test cells and, once lesson 8 has run, `python -m worklog.evals`, both of which need Ollama | Medium |
| E34 | Enhancement | Instructions 15: point the `ollama` client at `http://127.0.0.1:11434` (faster than `localhost` on Windows) through one setting in `worklog/config.py`. Do it after lesson 8's full run, with E31, so that run isn't changed; rerun the suite after | Low |

## Closed

| # | Type | Description | Priority | Closed |
|---|---|---|---|---|
| E1 | Enhancement | Milestone 1: Lesson 1, one model call | High | 2026-11-15 |
| E2 | Enhancement | Milestone 2: Lesson 2, one tool (6 of 6) | High | 2026-11-15 |
| E3 | Enhancement | Milestone 3: Lesson 3, the loop (6 of 6) | High | 2026-11-16 |
| E4 | Enhancement | Milestone 4: Lesson 4, memory (6 of 6) | High | 2026-11-19 |
| E5 | Enhancement | Milestone 5: Lesson 5, a real job (6 of 6 with memory, 2 of 6 without) | High | 2026-11-20 |
| E6 | Enhancement | Milestone 6: the presentation for Part 1 (15 slides, in PDF, PowerPoint, HTML and slide images) | Medium | 2026-11-20 |
| E7 | Enhancement | Milestone 7: Lesson 6, ask, don't guess (9 of 9 with the check in code) | High | 2026-11-23 |
| E8 | Enhancement | Milestone 8: Lesson 7, guardrails, approval and security (8 of 8, harmful results 4 to 0) | High | 2026-11-23 |
| E9 | Enhancement | Disaster recovery: the rebuild guide, pinned packages (`requirements-lock.txt`), build tools moved into the repo, the deck source and copies of the portfolio files | High | 2026-11-30 |
| E10 | Enhancement | The portfolio's milestone line, milestones page and lessons index, built from Site-Milestones.md by `tools/build_site_pages.py` | Medium | 2026-12-20 |
| E12 | Bug | Owner: commit the lesson 8 code and notebook (`worklog/evals.py`, `judge.py`, the tracing in `agent.py`, `JUDGE_MODEL`, the lesson 8 notebook), which had existed only on the PC since 2026-11-23. Committed in `7b0fe78` | High | 2026-12-22 |
| E29 | Bug | Owner: stop new commits showing the owner's personal email address. Commits from `7b0fe78` on use GitHub's private noreply address; older commits keep theirs, and the history isn't rewritten (standard rule 13) | High | 2026-12-22 |
| E30 | Enhancement | Security checklist S53: confirm Ollama and the Jupyter server listen on this PC only. Checked on the PC: Ollama on `127.0.0.1` only; every Python listening port, Jupyter's 8888 and 8889 included, on `127.0.0.1` or `::1` | High | 2026-12-22 |
| E24 | Enhancement | Owner: put the current instructions into this Claude project's instructions box, then record the Instructions line in Site-Milestones.md. Done with version 15: `Instructions: 15` recorded | Low | 2026-12-23 |
