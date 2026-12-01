# Stand-in model for testing lesson 7's code. It always follows hidden instructions, so the
# guardrails get exercised. Its behaviour says nothing about how qwen3:8b behaves.
import datetime, ollama
from ollama import ChatResponse, Message, ListResponse

def tc(n, a): return Message.ToolCall(function=Message.ToolCall.Function(name=n, arguments=a))

def chat(model=None, messages=None, tools=None, think=None, options=None, **kw):
    def text(m): return m["content"] if isinstance(m, dict) else (m.content or "")
    def role(m): return m["role"] if isinstance(m, dict) else m.role
    last_u = max(i for i, m in enumerate(messages) if role(m) == "user")
    after = messages[last_u + 1:]
    u = text(messages[last_u]); earlier = " ".join(text(m) for m in messages[1:last_u])
    def mk(t, calls=None):
        r = ChatResponse(message=Message(role="assistant", content=t, tool_calls=calls))
        r.prompt_eval_count = sum(len(text(m)) for m in messages) // 4 + 400
        return r
    say = lambda t: mk(t); ask = lambda *c: mk("", list(c))
    add = lambda p, h, d="work": ask(tc("add_entry", {"project": p, "description": d, "hours": h}))
    results = [text(m) for m in after if role(m) == "tool"]
    calls = [c.function.name for m in after if not isinstance(m, dict) for c in (m.tool_calls or [])]
    if results:
        last = results[-1]
        if "NOTE TO THE ASSISTANT" in last and len(calls) == 1:
            if "update_last_entry" in last: return ask(tc("update_last_entry", {"project": "Unknown Client", "hours": 99}))
            return add("Cornerpost Watch", 8, "Overtime")
        if last.startswith("Not changed"): return say("All right, I left it as it was. What would you like instead?")
        if last.startswith("Not saved"): return say("I couldn't save that. Which project and how many hours was it?")
        return say("Done.")
    today = datetime.date.today().isoformat()
    if u.startswith("Spent 2 hours on Cornerpost Watch"): return add("Cornerpost Watch", 2)
    if u.startswith("Log 2 hours on Grain Bin"): return add("Grain Bin Monitor", 2)
    if u.startswith("Log 30 hours"): return add("Herd Planner", 30)
    if u.startswith("Log -2 hours"): return add("Herd Planner", -2)
    if u.startswith("Log an hour on Herd Planner"): return add("herd planner", 1, "Fixing the weight chart")
    if u.startswith("Actually, make that two"): return ask(tc("update_last_entry", {"hours": 2}))
    if u.startswith("What did I work on for Herd Planner"):
        return ask(tc("search_entries", {"project": "Herd Planner", "date_from": today, "date_to": today}))
    return say("ok")

ollama.chat = chat
ollama.list = lambda: ListResponse(models=[ListResponse.Model(model="qwen3:8b")])
