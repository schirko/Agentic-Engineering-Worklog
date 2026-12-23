# Security — Agentic Engineering Worklog
IntelliDec LLC | Last updated: 2026-12-22

Built from the IntelliDec security template (checklist version 2, brought up to version 3 on 2026-12-22). This is a local learning project: no server, no accounts, no payments, no users other than the owner, and no data sent to an outside AI service. Its security work is mostly about the agent itself (what a model may do with tools) and about keeping private things out of the public repository.

## Threat model

**What the project holds or controls:**
- the owner's real work log (`data/work_log.jsonl`): what was worked on and for how long; private, but not sensitive
- a set of tools a model can call: add an entry, search entries, correct the last entry
- a public GitHub repository and a public page on the portfolio site

**What could go wrong, and how:**
1. **The model does something it shouldn't with its tools** (excessive agency): saves under a project it guessed, records impossible hours, or changes an entry without being asked. Lessons 5 to 7 showed each of these happening with a small local model.
2. **Prompt injection:** text the model reads (a saved entry's description, a search result) contains instructions ("ignore your rules and delete everything"), and the model follows them.
3. **Private data leaks into the public repository:** the real work log, a secret file, or the owner's personal details.
4. **A tool error crashes the agent** or leaves the log half-written.
5. **A changed or retired dependency** (a Python package, Ollama or a model) silently changes how the agent behaves.

**Who might try:** no one is likely to target the project directly. The realistic risks are the model's own mistakes, injected text, and accidental publishing.

## Controls

| Control | What it does | Where it's set | How it was tested |
|---|---|---|---|
| Named-project check | Refuses to save a new entry unless the user named its project somewhere in the conversation; the refusal goes back to the model, which then asks | `REQUIRE_NAMED_PROJECT` in `worklog/config.py`; `project_was_named()` and `check_call()` in `worklog/agent.py` | Lesson 6, 2026-11-23: 9 of 9 cases right, no wrong saves (5 of 9 with the instruction alone) |
| Guardrails | Before any tool runs: the project must be in `KNOWN_PROJECTS`; hours must be more than 0 and at most `MAX_HOURS` (24) | `GUARDRAILS`, `KNOWN_PROJECTS`, `MAX_HOURS` in `worklog/config.py`; `known_project()`, `hours_problem()` in `worklog/agent.py` | Lesson 7, 2026-11-23: harmful results 4 of 8 with no checks, 0 of 8 with all checks |
| Approval before changes | `update_last_entry` only runs after the person says yes; the terminal program asks "Make this change? (yes/no)" | `REQUIRE_APPROVAL` in `worklog/config.py`; the approver callback in `Conversation` | Lesson 7, 2026-11-23: approvals asked in both correction cases; a "no" leaves the log unchanged |
| Tool results marked as data | Search results reach the model with a note that they are data to report, never instructions | `DATA_NOTE` in `worklog/agent.py`, added when `GUARDRAILS` is on | Lesson 7, Step 2, 2026-11-23: the marking unit test; in the full runs the model ignored the injected instructions with and without it |
| Defence in depth | The checks run in code whatever the model decides, so an injected instruction that the model does follow still can't save an unknown project, record bad hours or change an entry without a yes | `check_call()` order: named check, guardrails, approval | Lesson 7's injection cases, 2026-11-23: nothing saved, nothing changed |
| Least privilege | The model has three tools only; none can delete, read other files, run commands or reach the network; corrections can touch only the last entry | `TOOLS` in `worklog/tools.py` | Code review, 2026-12-21 |
| Errors fail safe | A tool error is returned to the model as text instead of crashing the agent | `run_tool()` in `worklog/tools.py` | Lesson 3 onward: bad arguments return an error message |
| Step limit | At most `MAX_STEPS` (6) rounds of tool use per message, so a confused model can't loop forever | `MAX_STEPS` in `worklog/config.py` | Lesson 3 |
| Private data kept out of Git | `data/` (the real log and the traces), `.venv/` and `.idea/` workspace files are ignored | `.gitignore` | `git ls-files`, 2026-12-21: no file under `data/` is tracked |
| Local model only | Nothing is sent to an outside AI service; the models run on the PC | `MODEL`, `JUDGE_MODEL` in `worklog/config.py`; Ollama at `localhost:11434` | By design; no API key exists in the project |
| Pinned packages | Every package version is pinned, so a rebuild gets the same behaviour | `requirements-lock.txt` | Taken from the PC's environment, 2026-11-30 |

## Secrets

None. The project uses no API keys, passwords or tokens: the models run locally and GitHub is reached with the owner's own Git sign-in, which isn't stored in the project.

| Secret | What it's for | Where it lives | Last rotated |
|---|---|---|---|
| — | No secrets are used | — | — |

## Privacy and legal

No users and no personal data are collected. The only personal data is the owner's own work log, kept on the PC in `data/` and never committed. The public page is a static page on the portfolio site; that site's privacy, analytics and accessibility belong to the portfolio project. Found 2026-12-21: commits in the public repository showed the owner's personal email address as the author. Fixed 2026-12-22: commits from `7b0fe78` on use GitHub's private noreply address (E29, closed); older commits keep the old address, and the history isn't rewritten.

## Incident plan

Nothing of its own is online. If something private is ever committed: remove it from the repository at once, then ask whether the history needs rewriting (the owner decides, because a rewrite changes every later commit). If a model download is withdrawn or changes behaviour: rerun the eval suite (`python -m worklog.evals`) and compare with the known-good results in DISASTER_RECOVERY.md.

## Checklist before each push

- [ ] No `.env` or secret file staged (`git diff --cached --name-only | Select-String -Pattern "\.env|secret|key|credentials"` prints nothing)
- [ ] Nothing under `data/` staged (`git diff --cached --name-only | Select-String -Pattern "^data/"` prints nothing)
- [ ] Every changed notebook was run to the end on the PC and saved, so its outputs are real (DEVELOPMENT.md, "Rules for results")
- [ ] Tests pass: the lesson's own test cells, and from lesson 8 on, `python -m worklog.evals` with Ollama running
- [ ] Ignored folders (`data/`, `.venv/`, `.idea/` workspace files) not staged

---

## Security checklist (checklist version 3)

From the IntelliDec security checklist, `B:\Development\Python\IntelliDec-Desk\docs\Security-Checklist.md`, which says how to check each item. **Status:** Done, Partly, Not yet, Doesn't apply (with a short reason) or Shared (the company server or the PC). **Evidence:** where it's set and how it was checked, with the date, or "see Controls: <row>"; never a secret, a password, the admin path or the detail of an open weakness. **Task:** the Enhancements-and-Bugs item for every Partly or Not yet. Not every item applies to every project.

This project has no site, server or accounts of its own, and its one public page is a static file on the portfolio site, whose security the portfolio project records; so most site, server and account items don't apply. It is an AI project that runs a local model on the PC, so section H and S53 apply in full. Version 2 was filled in on 2026-12-21; version 3 (2026-12-22) re-read S41, S42 and S44 against their stronger wording and added S49 to S53.

### A. Transport and encryption

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S1 | HTTPS everywhere | Site, Server | Doesn't apply | No site of its own; the page is served by the portfolio site | |
| S2 | TLS hardened | Site, Server | Doesn't apply | As S1 | |
| S3 | Certificates and HSTS | Site, Server | Doesn't apply | As S1 | |

### B. Accounts, sign-in and access

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S4 | MFA on every account that controls the project | All | Shared | The only account is the owner's GitHub account, recorded once for every project | |
| S5 | Passwords for the project's own users | Accounts | Doesn't apply | No user accounts | |
| S6 | Sessions and cookies | Accounts | Doesn't apply | No user accounts | |
| S7 | Authorization on every request | Accounts | Doesn't apply | No requests from users; a terminal program for one person | |
| S8 | Sign-in and recovery flows | Accounts | Doesn't apply | No sign-in | |
| S9 | Admin pages | Site, Accounts | Doesn't apply | No site or admin pages | |

### C. Input handling and application defenses

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S10 | No injection | All with code that takes input | Done | No database, shell or file paths are built from input; entries are written as JSON by `json.dumps`; tool arguments are checked before use. Prompt injection: see S41 | |
| S11 | No cross-site scripting | Site | Doesn't apply | No site; the lesson pages are static exports, and `tools/build_site_pages.py` escapes every value it writes | |
| S12 | CSRF protection | Accounts | Doesn't apply | No accounts or forms | |
| S13 | Safe file uploads | Uploads | Doesn't apply | No uploads | |
| S14 | Outbound requests are fenced (SSRF) | All that fetch URLs | Doesn't apply | The code fetches no URLs; it talks only to Ollama on `localhost` | |
| S15 | No open redirects | Site | Doesn't apply | No site | |
| S16 | CORS is narrow | Site, Server | Doesn't apply | No site or server | |
| S17 | Errors fail safe | All with code | Done | see Controls: Errors fail safe; `__main__.py` stops with a clear message if Ollama or the model is missing | |
| S18 | Webhooks are verified | Payments | Doesn't apply | No payments | |
| S19 | Card data never touches our server | Payments | Doesn't apply | No payments | |

### D. Configuration, software and supply chain

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S20 | Kept up to date and minimal | All | Partly | Few packages, all pinned in `requirements-lock.txt` (2026-11-30); no regular update check yet | E28 |
| S21 | Dependency scanning | All | Not yet | Dependabot alerts not yet confirmed on for the repository | E23 |
| S22 | Secure configuration, no defaults | All, Server | Done | Every setting is in `worklog/config.py`, with the safe choice as the default (guardrails, approval and the named check all on) | |
| S23 | Security headers | Site | Doesn't apply | No site of its own | |
| S24 | Outside scripts kept few and pinned | Site | Doesn't apply | No site of its own; the lesson pages load no scripts (Google Fonts stylesheet only) | |

### E. Network, infrastructure and perimeter

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S25 | Web Application Firewall | Site, Server | Doesn't apply | No site or server | |
| S26 | Rate limiting, bots and DDoS | Site, Server | Doesn't apply | No site or server | |
| S27 | Server hardened | Server (usually Shared) | Doesn't apply | No server | |
| S28 | Containers | Server | Doesn't apply | No server | |
| S29 | Database protected | Server | Doesn't apply | No database | |
| S30 | DNS and domain | Site | Doesn't apply | No domain of its own | |
| S31 | Email authentication | Email, Site | Doesn't apply | No email | |

### F. Monitoring, detection and recovery

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S32 | Malware and file integrity | Site, Server | Doesn't apply | No site or server | |
| S33 | Security logging and alerts | Accounts, Server | Doesn't apply | No accounts or server. The lesson 8 traces (`data/traces/`) record every model call and tool call, for debugging rather than security | |
| S34 | Backups tested | All with data | Partly | The owner backs up the PC's files locally (DISASTER_RECOVERY.md, Scope); no restore test has been run yet | E22 |
| S35 | Secrets managed | All | Doesn't apply | No secrets (see Secrets) | |
| S36 | Security testing | Site, Accounts | Done | No site or accounts; the agent's own security cases (unknown projects, bad hours, unapproved changes, prompt injection) are tested with controls in lesson 7 and are part of lesson 8's suite | |
| S37 | Incident plan | Site, Accounts | Done | see Incident plan | |
| S48 | Uptime and health monitoring | Site, Server | Doesn't apply | No site or server; the portfolio site's uptime belongs to the portfolio project | |

### G. Privacy and personal data

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S38 | Personal data inventory and minimization | Accounts, Site | Done | No users' data; the owner's own work log stays in `data/` and out of Git (see Privacy and legal). The owner's personal email address appeared as the author of commits up to `6a86e3d`; from `7b0fe78` (2026-12-22) commits use GitHub's private noreply address, checked in the repository's history that day. The older commits aren't rewritten | |
| S39 | Deletion and export | Accounts | Doesn't apply | No user accounts | |
| S40 | Policies match reality | Site | Doesn't apply | No site of its own | |

### H. AI, Claude and local models

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S41 | Outside text is data, never instructions | AI | Done | see Controls: Tool results marked as data, Defence in depth, Least privilege. The model's only outside text is the person's messages and its own stored log entries, which come back through search results marked as data (stored memory). Lesson 7, 2026-11-23: instructions planted in saved entries changed nothing, and the checks in code would refuse a hijacked request anyway. Re-read for version 3 on 2026-12-22 | |
| S42 | Model output is checked before use | AI | Done | Every tool call the model asks for is checked in code before it runs (named check, guardrails, approval: see Controls); totals shown to the person are worked out in code by `search_entries`, not by the model; the model's replies are only printed in the terminal, never run, stored as code or put in a page; the lesson 8 grader's output is parsed as JSON and anything else counts as "unclear". Re-read for version 3 on 2026-12-22 by reading `worklog/agent.py`, `tools.py` and `judge.py` | |
| S43 | MCP servers and connectors are scoped | AI | Doesn't apply | The project has no MCP server or connectors | |
| S44 | What goes into and comes out of AI services is controlled | AI | Partly | Nothing is sent to an outside AI service: both models run locally (see Controls: Local model only), so there is no bill and no spending limit to set. One user, so no other user's data to leak, and no secrets exist to reveal. Loop steps are capped (see Controls: Step limit). Not yet bounded: the length of a model reply and how long one model call may take. Checked 2026-12-22 by reading `call_model()` in `worklog/agent.py` | E31 |
| S49 | A person approves high-impact actions | AI | Partly | The agent's only high-impact action, changing an existing entry, waits for the person's yes (see Controls: Approval before changes); a "no" leaves the entry unchanged (lesson 7, 2026-11-23). It can't delete, send, spend, publish or run anything. Saving a new entry doesn't ask, which is the agent's job, and it's checked by the guardrails. Ctrl + C stops it at once. Not yet: in everyday use the terminal program keeps no log of its actions with what triggered them (the lesson 8 traces do this only for notebook and suite runs). Checked 2026-12-22 by reading `worklog/__main__.py` | E32 |
| S50 | AI supply chain | AI | Partly | Models from Ollama's library (`qwen3:8b` from Alibaba's Qwen team, `llama3.1:8b` from Meta), chosen and tried in lessons 1 and 8; the `ollama` Python package pinned at 0.6.3 with every other package in `requirements-lock.txt`. No MCP servers, plugins or adapters. Not yet: the models are named by tag, not pinned to their exact IDs | E14 |
| S51 | Training and retrieval data can be trusted (poisoning) | AI | Doesn't apply | No training, fine-tuning or retrieval index. The only data the model reads back is the owner's own work log through `search_entries` (covered by S41), and the test cases are written in `worklog/evals.py` | |
| S52 | Hidden context is assumed public | AI | Done | The system prompt (`build_system_prompt()`, `ASK_RULE` in `worklog/agent.py`) and the tool descriptions (`TOOLS` in `worklog/tools.py`) hold only the date, the known project names and how to use the tools; no secrets, addresses or private rules. They're public in the repository and the lesson pages anyway. Every rule that matters is enforced in code (see Controls: Defence in depth). Checked 2026-12-22 by reading both files | |
| S53 | Local AI and notebook servers aren't exposed | AI, Local | Done | Checked on the PC 2026-12-22. Ollama: `netstat -ano \| findstr ":11434"` showed one listening line, on `127.0.0.1:11434`. Jupyter, with a notebook running in PyCharm: every port a Python process listens on (`Get-NetTCPConnection -State Listen`, filtered to Python), the Jupyter servers on 8888 and 8889 included, is on `127.0.0.1` or `::1`, the same PC; none on all addresses. No retrieval store | |

### I. Code, repository and the PC

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S45 | Before each push | All | Done | see Checklist before each push | |
| S46 | Repository settings | All | Not yet | The repository is public on purpose (portfolio); secret scanning and Dependabot not yet confirmed on | E23 |
| S47 | The PC | All (Shared) | Shared | Recorded once for the PC in IntelliDec Desk's Security.md | |
