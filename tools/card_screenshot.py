"""Make the portfolio card picture for this project (1200 x 675 PNG).

Serves the portfolio folder on this PC, opens the project page at 1440 x 810 (16:9), takes a
screenshot of the top, and resizes it. Needs the extra packages in tools/requirements-tools.txt.

    python tools/card_screenshot.py B:\\Development\\Python\\Schirko portfolio\\agentic-engineering-worklog.png
"""

import functools
import http.server
import sys
import threading
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

site_root, out = Path(sys.argv[1]), Path(sys.argv[2])
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(site_root))
server = http.server.ThreadingHTTPServer(("127.0.0.1", 8765), handler)
threading.Thread(target=server.serve_forever, daemon=True).start()

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1440, "height": 810})
    page.goto("http://127.0.0.1:8765/scott/agentic-engineering-worklog/", wait_until="networkidle")
    page.screenshot(path=str(out))
    browser.close()
server.shutdown()

Image.open(out).convert("RGB").resize((1200, 675), Image.LANCZOS).save(out, optimize=True)
print("Saved", out)
