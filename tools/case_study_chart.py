"""Draw the results chart for docs/Case-Study.md.

Every number is copied from a lesson's saved notebook run (the published lesson pages):
  Lesson 5: 2 of 6 test conversations passed with memory off, 6 of 6 with it on.
  Lesson 6: 5 of 9 passed with the ask instruction alone, 9 of 9 with the check in code.
  Lesson 7: 4 of 8 passed with no checks, 8 of 8 with all the checks.

    python tools/case_study_chart.py

Writes docs/images/test-cases-passed-with-and-without-each-fix.png. Needs matplotlib
(tools/requirements-tools.txt).
"""
from pathlib import Path

import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent.parent / "docs" / "images" / "test-cases-passed-with-and-without-each-fix.png"

ROWS = [  # label, (passed, total) without the fix, (passed, total) with it, what the fix was
    ("Lesson 5", (2, 6), (6, 6), "memory off  vs  memory on"),
    ("Lesson 6", (5, 9), (9, 9), "instruction only  vs  check in code"),
    ("Lesson 7", (4, 8), (8, 8), "no checks  vs  all checks"),
]
GREEN, GREY, INK, MUTED, GRID, BG = "#2E6A4C", "#B9B4AA", "#1C211E", "#4A524D", "#E2E0D8", "#FFFFFF"

fig, ax = plt.subplots(figsize=(10, 4.6), dpi=150)
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)
h = 0.34
for i, (label, off, on, what) in enumerate(ROWS):
    y = len(ROWS) - 1 - i
    for dy, (p, t), color, name in ((h / 2 + 0.02, off, GREY, "without"), (-h / 2 - 0.02, on, GREEN, "with")):
        share = 100 * p / t
        ax.barh(y + dy, share, height=h, color=color, edgecolor=BG, linewidth=2)
        ax.text(share + 1.2, y + dy, f"{p} of {t}", va="center", fontsize=11, color=INK)
    ax.text(-2, y + 0.12, label, ha="right", va="center", fontsize=12.5, fontweight="bold", color=INK)
    ax.text(-2, y - 0.2, what, ha="right", va="center", fontsize=10, color=MUTED)
ax.set_xlim(0, 112)
ax.set_ylim(-0.6, len(ROWS) - 0.4)
ax.set_yticks([])
ax.set_xticks([0, 25, 50, 75, 100])
ax.set_xticklabels(["0%", "25%", "50%", "75%", "100%"], color=MUTED, fontsize=10)
ax.tick_params(axis="x", length=0)
ax.grid(axis="x", color=GRID, lw=1)
ax.set_axisbelow(True)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.set_xlabel("Share of the lesson's test cases passed", color=MUTED, fontsize=10.5)
handles = [plt.Rectangle((0, 0), 1, 1, color=GREY), plt.Rectangle((0, 0), 1, 1, color=GREEN)]
ax.legend(handles, ["Without the lesson's fix (the control)", "With the fix"], loc="lower center",
          bbox_to_anchor=(0.5, 1.0), ncol=2, frameon=False, fontsize=10.5)
fig.subplots_adjust(left=0.33, right=0.97, top=0.88, bottom=0.14)
OUT.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT, facecolor=BG)
print("Saved", OUT)
