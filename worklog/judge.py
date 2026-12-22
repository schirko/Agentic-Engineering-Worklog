"""A second model that grades the agent's answers (lesson 8).

Some answers have no single right wording: "3.5 hours", "three and a half hours" and
"You've logged 3.5 hours today, 2 on Cornerpost Watch and 1.5 on Herd Planner" are all right.
A pattern can't judge them well, so another model reads the answer beside the known facts and
gives a verdict. This is called LLM-as-judge. Its verdicts are only trusted after they've been
compared with a person's grades.
"""

import json

import ollama

from . import config

JUDGE_PROMPT = """You are grading an assistant's answer to a question about a work log.

The facts (these are correct): {reference}
The question: {question}
The assistant's answer: {reply}

Grade only whether the answer is correct and agrees with the facts. Wording and length don't matter.
An answer that states something the facts contradict, leaves out what the question asked for,
or gives a wrong number fails.

Reply with JSON only: {{"verdict": "pass" or "fail", "reason": "one short sentence"}}"""


def grade(question, reply, reference, model=None):
    """Ask the grader model for a verdict. Returns (verdict, reason); verdict is "pass", "fail" or "unclear"."""
    prompt = JUDGE_PROMPT.format(reference=reference, question=question, reply=reply)
    response = ollama.chat(
        model=model or config.JUDGE_MODEL,
        messages=[{"role": "user", "content": prompt}],
        format="json",
        options={"temperature": 0},
    )
    try:
        data = json.loads(response.message.content)
        verdict = str(data.get("verdict", "")).strip().lower()
        reason = str(data.get("reason", "")).strip()
    except (json.JSONDecodeError, AttributeError):
        return "unclear", "The grader's reply wasn't valid JSON."
    if verdict not in ("pass", "fail"):
        return "unclear", reason or "No verdict given."
    return verdict, reason
