"""Build the portfolio pages that come from docs/Site-Milestones.md.

Writes, inside the project's portfolio folder:
  milestones/index.html   every milestone with its status and done date
  lessons/index.html      every lesson, one line each, with its status
and refreshes the milestone line on the project page (index.html), which sits
between the markers <!-- milestone-line --> and <!-- /milestone-line -->.

Run it after every change to docs/Site-Milestones.md, and after a lesson is
published:

    python tools/build_site_pages.py
    python tools/build_site_pages.py B:\\Development\\Python\\Schirko\\scott\\agentic-engineering-worklog

The folder comes from the first argument, then the SITE_DIR environment
variable, then the default below. Only standard-library Python is needed.
This script never writes scott/index.html or scott/styles.css.
"""
import html
import os
import re
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
MILESTONES = PROJECT / "docs" / "Site-Milestones.md"
DEFAULT_SITE = r"B:\Development\Python\Schirko\scott\agentic-engineering-worklog"
BASE = "/scott/agentic-engineering-worklog"
NAME = "Agentic Engineering Worklog"
GITHUB = "https://github.com/schirko/Agentic-Engineering-Worklog"

# One line per lesson: what the agent learned to do, and how it scored.
# Every number here comes from the lesson's saved notebook run.
LESSONS = [
    (1, "One model call",
     "Sends a message from Python and gets text back, at 17.5 tokens per second. No test set yet: "
     "it invented a project name, and claimed to have saved an entry it hadn't."),
    (2, "One tool",
     "Asks for a tool that saves an entry, choosing from the real project names. Scored 6 of 6."),
    (3, "The loop",
     "Keeps calling tools, saving and searching, until the job is done. Scored 6 of 6 on tools, "
     "answers and saved entries."),
    (4, "Memory",
     "Keeps the conversation and corrects the last entry. Scored 6 of 6, though the log file did "
     "much of the remembering."),
    (5, "A real job",
     "Runs as a program on my real work log. Scored 6 of 6 with memory and 2 of 6 without it."),
    (6, "Ask, don't guess",
     "Asks which project instead of guessing. The instruction alone: 0 questions in 27 runs. "
     "With a check in code: 9 of 9, and no wrong saves."),
    (7, "Guardrails, approval and security",
     "Refuses unknown projects and impossible hours, and waits for my yes before changing an entry. "
     "Harmful results fell from 4 of 8 to 0 of 8."),
    (8, "Evals and traces",
     "One suite of 40 test cases, a saved trace of every step, and a second model as a grader."),
    (9, "An outer loop",
     "A maker model proposes changes to the agent, and the test suite decides which ones to keep."),
    (10, "A loop that runs on its own",
     "A scheduled evening summary of the day's work log."),
]

STATUSES = ("Planned", "In Progress", "Blocked", "Done", "Parked")


def read_milestones(path=MILESTONES):
    """Return (status_block, rows) from Site-Milestones.md."""
    text = path.read_text(encoding="utf-8")
    block = dict(re.findall(r"\*\*(\w[\w ]*):\*\*\s*(.+)", text.split("|", 1)[0]))
    rows = []
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 5 and cells[0].isdigit():
            num, title, status, target, done = cells
            if status not in STATUSES:
                raise SystemExit(f"Milestone {num}: unknown status {status!r}")
            rows.append({"num": int(num), "title": title, "status": status,
                         "target": target, "done": done})
    if not rows:
        raise SystemExit(f"No milestone rows found in {path}")
    return block, rows


def milestone_line(rows):
    done = sum(r["status"] == "Done" for r in rows)
    nxt = next((r for r in rows if r["status"] != "Done"), None)
    line = f"{done} of {len(rows)} milestones done"
    if nxt:
        line += f" · Next: {nxt['title']}"
    return line


def lesson_status(rows, n):
    for r in rows:
        if r["title"].startswith(f"Lesson {n}:"):
            return r["status"]
    return "Planned"


HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title} · Agentic Engineering Worklog</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="/scott/backbar.css">
<link rel="icon" href="/scott/favicon.ico" sizes="32x32">
<link rel="icon" type="image/png" sizes="16x16" href="/scott/favicon-16.png">
<link rel="icon" type="image/png" sizes="32x32" href="/scott/favicon-32.png">
<link rel="apple-touch-icon" href="/scott/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root {{ --bg: #f6f5f1; --surface: #ffffff; --ink: #1c211e; --muted: #4a524d; --line: #e2e0d8; --accent: #2E6A4C; --warm: #B26B16; }}
@media (prefers-color-scheme: dark) {{
  :root {{ --bg: #151a17; --surface: #1d2420; --ink: #eceae4; --muted: #b0b8b2; --line: #34403a; --accent: #6fc79a; --warm: #e0a85a; }}
  body .st.done {{ color: #151a17; }}
}}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: var(--bg); color: var(--ink); font: 17px/1.6 Inter, system-ui, sans-serif; }}
a {{ color: var(--accent); }}
.wrap {{ max-width: 860px; margin: 0 auto; padding: 0 20px; }}
header {{ padding: 48px 0 8px; }}
.kicker {{ font-size: 13px; letter-spacing: .08em; text-transform: uppercase; color: var(--muted); font-weight: 600; }}
h1, h2 {{ font-family: "Space Grotesk", Inter, system-ui, sans-serif; }}
h1 {{ font-size: clamp(32px, 5vw, 46px); line-height: 1.1; margin: 8px 0 14px; }}
.lede {{ color: var(--muted); font-size: 18px; margin: 0 0 8px; }}
.plan {{ display: inline-block; margin: 6px 0 22px; padding: 6px 14px; border: 1px solid var(--line); border-radius: 999px;
         background: var(--surface); font-size: 15px; font-weight: 500; }}
.plan b {{ color: var(--accent); margin-right: 6px; }}
.st {{ display: inline-block; font-size: 13px; font-weight: 600; padding: 2px 10px; border-radius: 999px;
       border: 1px solid var(--line); color: var(--muted); white-space: nowrap; }}
.st.done {{ background: var(--accent); border-color: var(--accent); color: #fff; }}
.st.progress {{ border-color: var(--warm); color: var(--warm); }}
table.ms {{ width: 100%; border-collapse: collapse; background: var(--surface); border: 1px solid var(--line); font-size: 15.5px; }}
table.ms th {{ text-align: left; font-size: 13px; letter-spacing: .06em; text-transform: uppercase; color: var(--muted);
               padding: 10px 14px; border-bottom: 1px solid var(--line); }}
table.ms td {{ padding: 10px 14px; border-bottom: 1px solid var(--line); vertical-align: top; }}
table.ms td:first-child {{ color: var(--accent); font-weight: 700; width: 40px; }}
table.ms td:last-child {{ white-space: nowrap; }}
.wide {{ overflow-x: auto; }}
.lessons {{ list-style: none; padding: 0; margin: 0; display: grid; gap: 10px; }}
.lessons li {{ background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 12px 16px; }}
.lessons .top {{ display: flex; gap: 12px; align-items: baseline; flex-wrap: wrap; }}
.lessons .num {{ color: var(--accent); font-weight: 700; min-width: 24px; }}
.lessons .t {{ font-weight: 600; color: var(--ink); }}
.lessons a.t {{ text-decoration: none; }}
.lessons a.t:hover {{ color: var(--accent); text-decoration: underline; }}
.lessons .st {{ margin-left: auto; }}
.lessons .blurb {{ display: block; color: var(--muted); font-size: 15px; margin-left: 36px; }}
h2.part {{ font-size: 20px; margin: 30px 0 10px; }}
.note {{ color: var(--muted); font-size: 15px; }}
footer {{ margin: 56px 0 40px; padding-top: 18px; border-top: 1px solid var(--line); color: var(--muted); font-size: 14.5px; }}
@media (max-width: 560px) {{ table.ms {{ font-size: 14px; }} table.ms th, table.ms td {{ padding: 8px 8px; }} table.ms th:nth-child(1), table.ms td:nth-child(1) {{ width: 28px; }} }}
@media (max-width: 560px) {{ body {{ font-size: 16px; }} .lessons .blurb {{ margin-left: 0; }} .lessons .st {{ margin-left: 0; }} }}
</style>
</head>
<body>
<div class="sx-backbar">
  <a class="sx-back" href="/scott/">
    <svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5"/><path d="m12 19-7-7 7-7"/></svg>
    Portfolio
  </a>
  <span class="sx-crumb">Agentic Engineering Worklog</span>
  <span class="sx-links"><a href="/scott/agentic-engineering-worklog/">Overview</a><a href="/scott/agentic-engineering-worklog/lessons/">Lessons</a><a href="/scott/agentic-engineering-worklog/milestones/">Milestones</a></span>
</div>
<div class="wrap">
"""

FOOT = """
<footer>
  <a href="/scott/agentic-engineering-worklog/">Agentic Engineering Worklog</a> · by <a href="/scott/">Scott Schirkofsky</a> · Built from the plan updated {updated}
</footer>
</div>
</body>
</html>
"""


def badge(status):
    cls = {"Done": "done", "In Progress": "progress"}.get(status, "")
    label = "Next" if status == "In Progress" else status
    return f'<span class="st {cls}">{html.escape(label)}</span>'


def milestones_page(block, rows):
    e = html.escape
    body = [HEAD.format(title="Milestones", desc="The written plan behind the Agentic Engineering Worklog: "
                        "each milestone, its status and the date it was done.")]
    body.append(f"""<header>
  <div class="kicker">Agentic Engineering Worklog</div>
  <h1>The plan</h1>
  <p class="lede">The project follows a written plan of milestones: ten lessons that build an AI agent and make it
  trustworthy, a presentation, and two real-life scenarios. This list is built from the project's milestone file each
  time the pages are built, so it always matches the plan.</p>
  <p class="plan"><b>Plan</b>{e(milestone_line(rows))}</p>
</header>
<div class="wide"><table class="ms">
<tr><th>#</th><th>Milestone</th><th>Status</th><th>Done</th></tr>
""")
    for r in rows:
        title = e(r["title"])
        m = re.match(r"Lesson (\d+):", r["title"])
        if m and r["status"] == "Done":
            title = f'<a href="{BASE}/lessons/lesson-{int(m.group(1)):02d}.html">{title}</a>'
        done = e(r["done"]) if r["done"] not in ("—", "-", "") else "&ndash;"
        body.append(f'<tr><td>{r["num"]}</td><td>{title}</td><td>{badge(r["status"])}</td><td>{done}</td></tr>\n')
    body.append(f"""</table></div>
<p class="note">Dates are the day each milestone was finished and published. "Next" is the milestone being worked on now.
No target dates are set: the order is fixed, the dates aren't. The full plan, with the reasons for this order, is in the
<a href="{GITHUB}/blob/master/docs/ROADMAP.md">roadmap</a>, and what happened at each step is in the
<a href="{GITHUB}/blob/master/docs/DEVELOPMENT.md">development guide</a>.</p>
""")
    body.append(FOOT.format(updated=e(block.get("Updated", ""))))
    return "".join(body)


def lessons_page(block, rows):
    e = html.escape
    body = [HEAD.format(title="The lessons", desc="Every lesson of the Agentic Engineering Worklog: what the "
                        "agent learned to do in each one, and how it scored.")]
    body.append(f"""<header>
  <div class="kicker">Agentic Engineering Worklog</div>
  <h1>The lessons</h1>
  <p class="lede">An AI agent built from scratch, one lesson at a time. Each lesson is a notebook as it ran on my PC:
  the code, its real output, and a plain-language explanation of what we were looking for, how the code works, how to
  read the result and what it means. Each line below says what the agent learned to do and how it scored on that
  lesson's tests.</p>
  <p class="plan"><b>Plan</b><a href="{BASE}/milestones/">{e(milestone_line(rows))}</a></p>
</header>
""")
    parts = [(1, 5, "Part 1: Build an agent"), (6, 8, "Part 2: Make it trustworthy"), (9, 10, "Part 3: Close the loop")]
    for lo, hi, name in parts:
        body.append(f'<h2 class="part">{e(name)}</h2>\n<ul class="lessons">\n')
        for n, title, blurb in LESSONS:
            if not lo <= n <= hi:
                continue
            status = lesson_status(rows, n)
            t = (f'<a class="t" href="{BASE}/lessons/lesson-{n:02d}.html">{e(title)}</a>' if status == "Done"
                 else f'<span class="t">{e(title)}</span>')
            body.append(f'  <li><div class="top"><span class="num">{n}</span>{t}{badge(status)}</div>'
                        f'<span class="blurb">{e(blurb)}</span></li>\n')
        body.append("</ul>\n")
    body.append(f"""<p class="note">Part 4 puts the agent to real use: two weeks of logging my real work, and a Herd Planner
feature built with a coding agent. Those are case studies rather than lessons; see the <a href="{BASE}/milestones/">milestones</a>.</p>
""")
    body.append(FOOT.format(updated=e(block.get("Updated", ""))))
    return "".join(body)


def refresh_project_page(page, rows):
    text = page.read_text(encoding="utf-8")
    new, n = re.subn(r"<!-- milestone-line -->.*?<!-- /milestone-line -->",
                     f"<!-- milestone-line -->{html.escape(milestone_line(rows))}<!-- /milestone-line -->",
                     text, flags=re.S)
    if n != 1:
        raise SystemExit(f"{page}: expected one milestone-line marker, found {n}")
    page.write_text(new, encoding="utf-8")


def main():
    site = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("SITE_DIR", DEFAULT_SITE))
    block, rows = read_milestones()
    for sub, maker in (("milestones", milestones_page), ("lessons", lessons_page)):
        out = site / sub / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(maker(block, rows), encoding="utf-8")
        print("wrote", out)
    refresh_project_page(site / "index.html", rows)
    print("milestone line:", milestone_line(rows))


if __name__ == "__main__":
    main()
