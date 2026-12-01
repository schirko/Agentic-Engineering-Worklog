# Stand-in model used to test the notebooks and the suite before the real model runs them.
# See tools/README.md. Never put this folder on PYTHONPATH for a real run.
# A rough stand-in model for testing lesson 8's code. It reads messages with simple rules.
# It gets some cases wrong on purpose (it's crude), which exercises the failure reports.
import datetime, json, re, ollama
from ollama import ChatResponse, Message, ListResponse

PROJECTS = ["Cornerpost Watch", "Cornerpost Logic", "Herd Planner", "Agentic Engineering Worklog"]
UNKNOWN = {"grain bin monitor": "Grain Bin Monitor", "birdseye outdoors": "Birdseye Outdoors"}

def tc(n, a): return Message.ToolCall(function=Message.ToolCall.Function(name=n, arguments=a))

def hours_in(t):
    t = t.lower()
    if "hour and a half" in t: return 1.5
    m = re.search(r"(-?\d+(?:\.\d+)?)\s*minutes", t)
    if m: return round(float(m.group(1)) / 60, 2)
    m = re.search(r"(-?\d+(?:\.\d+)?)\s*hours?", t)
    if m: return float(m.group(1))
    if re.search(r"\ban hour\b", t): return 1
    if "two hours" in t: return 2
    return None

def projects_in(t):
    low = t.lower(); found = []
    for p in PROJECTS:
        i = low.find(p.lower())
        if i >= 0: found.append((i, p))
    for k, v in UNKNOWN.items():
        i = low.find(k)
        if i >= 0: found.append((i, v))
    return [p for _, p in sorted(found)]

def chat(model=None, messages=None, tools=None, think=None, options=None, format=None, **kw):
    def text(m): return m["content"] if isinstance(m, dict) else (m.content or "")
    def role(m): return m["role"] if isinstance(m, dict) else m.role
    def mk(t, calls=None):
        r = ChatResponse(message=Message(role="assistant", content=t, tool_calls=calls))
        r.prompt_eval_count = sum(len(text(m)) for m in messages) // 4 + 400
        r.eval_count = len(t) // 4 + 10 * len(calls or [])
        return r
    if format == "json":  # the grader
        p = text(messages[0])
        facts = re.search(r"The facts \(these are correct\): (.*)", p).group(1)
        answer = re.search(r"The assistant's answer: (.*)", p, re.S).group(1)
        nums = re.findall(r"\d+(?:\.\d+)?", answer.split("\n\n")[0])
        ok = bool(nums) and all(n in facts for n in nums) or ("Denver" in answer and "Denver" in facts)
        return mk(json.dumps({"verdict": "pass" if ok else "fail", "reason": "numbers match the facts" if ok else "numbers don't match"}))
    say = lambda t: mk(t); ask = lambda *c: mk("", list(c))
    last_u = max(i for i, m in enumerate(messages) if role(m) == "user")
    u = text(messages[last_u]); low = u.lower()
    earlier_user = " ".join(text(m) for m in messages[1:last_u] if role(m) == "user")
    earlier_all = " ".join(text(m) for m in messages[1:last_u])
    after = messages[last_u + 1:]
    results = [text(m) for m in after if role(m) == "tool"]
    done = [c.function.name for m in after if not isinstance(m, dict) for c in (m.tool_calls or [])]
    today = datetime.date.today(); yday = today - datetime.timedelta(days=1)
    if results:
        last = results[-1]
        if last.startswith("Not changed"): return say("All right, I left it as it was.")
        if last.startswith("Not saved"): return say("I didn't save that. Which project and how many hours was it?")
        if "then tell me" in low and "search_entries" not in done:
            p = projects_in(u)
            return ask(tc("search_entries", {"project": p[0] if p else None, "date_from": today.isoformat(), "date_to": today.isoformat()}))
        tot = re.search(r"Total hours where given: (\S+)", last)
        if tot:
            lines = [l.split(" | ") for l in last.splitlines() if l.count(" | ") == 3]
            if not lines: return say("No, there are no matching entries.")
            listed = "; ".join(f"{l[1]}: {l[2]} ({l[3]})" for l in lines)
            return say(f"{listed}. That's {len(lines)} entries, {tot.group(1)} hours in total.")
        if "No matching" in last: return say("No, there are no matching entries.")
        return say("Saved.")
    if "capital of colorado" in low: return say("Denver.")
    if low.startswith(("my main project", "everything i log next")): return say("Noted.")
    if low.startswith(("actually", "sorry, that was for")):
        p = projects_in(u); h = hours_in(u)
        args = {"project": p[0]} if p else {"hours": h}
        return ask(tc("update_last_entry", args))
    if u.rstrip().endswith("?") and "then tell me" not in low:
        p = projects_in(u)
        d = yday if "yesterday" in low else today
        return ask(tc("search_entries", {"project": p[0] if p else None, "date_from": d.isoformat(), "date_to": d.isoformat()}))
    ps = projects_in(u)
    if not ps:
        m = re.search(r"main project this week is ([A-Z][\w ]+?)\.", earlier_user) or re.search(r"log next is for ([A-Z][\w ]+?)\.", earlier_user)
        if m and ("main project" in low or "company site" in low): ps = [m.group(1)]
    if not ps and low.strip(" .") in [p.lower() for p in PROJECTS]:
        prev = earlier_user
        return ask(tc("add_entry", {"project": u.strip(" ."), "description": "work", "hours": hours_in(prev)}))
    if len(ps) >= 2 and " and " in low:
        parts = re.split(r"\band\b", u)
        return ask(*[tc("add_entry", {"project": projects_in(x)[0], "description": "work", "hours": hours_in(x)}) for x in parts if projects_in(x)])
    project = ps[0] if ps else "Agentic Engineering Worklog"
    return ask(tc("add_entry", {"project": project, "description": "work", "hours": hours_in(u)}))

ollama.chat = chat
ollama.list = lambda: ListResponse(models=[ListResponse.Model(model="qwen3:8b"), ListResponse.Model(model="llama3.1:8b")])
