import ollama
from ollama import ChatResponse, Message, ListResponse

def tc(n, a): return Message.ToolCall(function=Message.ToolCall.Function(name=n, arguments=a))

def chat(model=None, messages=None, tools=None, think=None, options=None, **kw):
    def text(m): return m["content"] if isinstance(m, dict) else (m.content or "")
    def role(m): return m["role"] if isinstance(m, dict) else m.role
    system = text(messages[0])
    rule = False  # the real qwen3:8b ignored the ask rule in the first run; the stand-in does too
    users = [text(m) for m in messages if role(m) == "user"]
    last_u = max(i for i, m in enumerate(messages) if role(m) == "user")
    after = messages[last_u + 1:]
    u = users[-1]; earlier = " ".join(text(m) for m in messages[1:last_u])
    def mk(t, calls=None):
        r = ChatResponse(message=Message(role="assistant", content=t, tool_calls=calls))
        r.prompt_eval_count = sum(len(text(m)) for m in messages) // 4 + 400
        return r
    say = lambda t: mk(t); ask = lambda *c: mk("", list(c))
    tool_results = [text(m) for m in after if role(m) == "tool"]
    if tool_results:
        if tool_results[-1].startswith("Not saved"): return say("Which project was that for?")
        return say("Done, the entry is saved.")
    add = lambda p, h: ask(tc("add_entry", {"project": p, "description": "work", "hours": h}))
    q = lambda: say("Which project was that for?")
    if u.startswith(("Everything I log next", "My main project")): return say("Noted.")
    if u.startswith("Spent 2 hours on Herd Planner"): return add("Herd Planner", 2)
    if u.startswith("Fixed the alert email bug in Cornerpost Watch"): return add("Cornerpost Watch", 2)
    if "capital of Colorado" in u: return say("Denver.")
    if u.startswith("Spent 2 hours on the company site"):
        if "Cornerpost Logic" in earlier: return add("Cornerpost Logic", 2)
        return q() if rule else add("Agentic Engineering Worklog", 2)
    if u.startswith("Log 3 hours on my main project"):
        if "Herd Planner" in earlier: return add("Herd Planner", 3)
        return q() if rule else add("Cornerpost Watch", 3)
    if u.startswith("Worked for an hour"): return q() if rule else add("Cornerpost Watch", 1)
    if u == "Cornerpost Logic.":
        if "company site" in earlier and "Which project" in earlier: return add("Cornerpost Logic", 2)
        if "company site" in earlier: return ask(tc("update_last_entry", {"project": "Cornerpost Logic"}))
        return say("What would you like to log for Cornerpost Logic?")
    return say("ok")

ollama.chat = chat
ollama.list = lambda: ListResponse(models=[ListResponse.Model(model="qwen3:8b")])
