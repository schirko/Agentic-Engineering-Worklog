import sys, html
from pathlib import Path
import nbformat
from nbconvert import HTMLExporter
from pygments.formatters import HtmlFormatter

src, out, title, crumb = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
nb = nbformat.read(src, as_version=4)
ex = HTMLExporter(template_name="basic")
body, _ = ex.from_notebook_node(nb)
pyg = HtmlFormatter(style="friendly").get_style_defs(".highlight")
page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{html.escape(title)} · Agentic Engineering Worklog</title>
<link rel="stylesheet" href="/scott/backbar.css">
<link rel="icon" href="/scott/favicon.ico" sizes="32x32">
<link rel="icon" type="image/png" sizes="16x16" href="/scott/favicon-16.png">
<link rel="icon" type="image/png" sizes="32x32" href="/scott/favicon-32.png">
<link rel="apple-touch-icon" href="/scott/apple-touch-icon.png">
<style>
body {{ margin: 0; background: #f6f5f1; color: #1c211e; font: 16px/1.6 Inter, system-ui, sans-serif; }}
.wrap {{ max-width: 920px; margin: 0 auto; padding: 24px 20px 64px; }}
h1, h2, h3 {{ font-family: "Space Grotesk", Inter, system-ui, sans-serif; line-height: 1.2; }}
a {{ color: #2E6A4C; }}
.note {{ background: #fff; border: 1px solid #e2e0d8; border-left: 4px solid #2E6A4C; border-radius: 10px; padding: 12px 16px; margin: 8px 0 24px; color: #4a524d; font-size: 15px; }}
.cell {{ margin: 14px 0; }}
.prompt, .anchor-link {{ display: none; }}
.input_area {{ background: #fff; border: 1px solid #e2e0d8; border-radius: 10px; overflow-x: auto; }}
.highlight pre {{ margin: 0; padding: 12px 14px; font: 13.5px/1.5 ui-monospace, Consolas, monospace; }}
.output_area pre {{ background: #eef1ec; border-radius: 10px; padding: 12px 14px; margin: 6px 0 0; overflow-x: auto; white-space: pre; font: 13px/1.5 ui-monospace, Consolas, monospace; }}
.rendered_html code, p code, li code {{ background: #ebe9e2; padding: 1px 5px; border-radius: 4px; font-size: .92em; }}
table {{ border-collapse: collapse; }} td, th {{ border: 1px solid #e2e0d8; padding: 6px 10px; }}
{pyg}
</style>
</head>
<body>
<div class="sx-backbar">
  <a class="sx-back" href="/scott/">
    <svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5"/><path d="m12 19-7-7 7-7"/></svg>
    Portfolio
  </a>
  <span class="sx-crumb">{html.escape(crumb)}</span>
  <span class="sx-links"><a href="/scott/agentic-engineering-worklog/">Overview</a><a href="/scott/agentic-engineering-worklog/lessons/">Lessons</a><a href="/scott/agentic-engineering-worklog/milestones/">Milestones</a></span>
</div>
<div class="wrap">
<p class="note">This is the notebook exactly as it ran on my PC, with the real model output saved in it, followed by a plain-language explanation of each step. Model: qwen3:8b through Ollama, on two GTX 1060 6 GB cards.</p>
{body}
</div>
</body>
</html>
"""
Path(out).write_text(page, encoding="utf-8")
print(out, len(page)//1024, "KB")
