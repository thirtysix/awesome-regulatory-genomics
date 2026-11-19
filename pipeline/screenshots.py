#!/usr/bin/env python3
"""Capture the README screenshots of the catalog site, in light and dark.

    make screenshots          # after `make curate`, so the counts are current

Needs Playwright with Chromium (`pip install playwright && playwright install
chromium`). It is deliberately not in requirements.txt: nothing in the build
depends on it, and CI never runs it.

Traps this handles, each found while capturing figures by hand:

- The site follows `prefers-color-scheme`, so the theme is pinned explicitly
  rather than left to whatever the headless browser defaults to.
- Every catalog row is in the DOM, so a full-page shot is ~200,000px tall and
  useless. Each shot is clipped, and clipped on a table-row boundary so it never
  ends halfway through a description.
- A clip taller than the viewport is silently clamped to it, so the viewport is
  made taller than any clip.
- The server binds port 0 on loopback and reads the port back: a fixed port can
  be held by another local service, and you then screenshot that instead.
"""
from __future__ import annotations

import io
import os
import re
import signal
import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
OUT = DOCS / "screenshots"

WIDTH = 1720          # toolbar on one line, five stat panels in a row, no table overflow
MAX_HEIGHT = 1300     # each shot ends on the last whole row above this
SCALE = 2             # retina-sharp on GitHub, which scales the image down

# (file stem, query string, rows to require below the panels)
SHOTS = [
    ("catalog", "", 3),
    ("peak-calling", "?category=peak-calling", 3),
]


def serve() -> tuple[subprocess.Popen, str]:
    srv = subprocess.Popen(
        [sys.executable, "-u", "-m", "http.server", "0",
         "--bind", "127.0.0.1", "--directory", str(DOCS)],
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
        preexec_fn=os.setsid,
    )
    for _ in range(60):
        m = re.search(r"port (\d+)", srv.stdout.readline() or "")
        if m:
            return srv, f"http://127.0.0.1:{m.group(1)}/"
    srv.kill()
    raise SystemExit("http.server did not report a port")


def shrink(png: bytes) -> bytes:
    """Quantise to a 256-colour palette: a flat UI loses nothing visible and the
    file drops to roughly a third. Falls back to the original without Pillow."""
    try:
        from PIL import Image
    except ImportError:
        return png
    img = Image.open(io.BytesIO(png)).convert("RGB")
    buf = io.BytesIO()
    img.quantize(colors=256, method=Image.Quantize.MEDIANCUT,
                 dither=Image.Dither.NONE).save(buf, "PNG", optimize=True)
    return buf.getvalue()


def capture(browser, url: str, theme: str, stem: str, min_rows: int) -> Path:
    ctx = browser.new_context(viewport={"width": WIDTH, "height": MAX_HEIGHT + 600},
                              device_scale_factor=SCALE, color_scheme=theme)
    page = ctx.new_page()
    errors: list[str] = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(url, wait_until="networkidle", timeout=30000)
    page.evaluate(f"() => document.documentElement.setAttribute('data-theme', '{theme}')")
    page.add_style_tag(content="*{transition:none!important;animation:none!important}")
    page.wait_for_function(
        "() => document.querySelectorAll('#rows tr').length > 0"
        " && document.querySelectorAll('#panels .panel').length > 0", timeout=20000)
    page.wait_for_timeout(1000)
    if errors:
        raise SystemExit(f"page errors on {url}: {errors}")

    bottoms = page.evaluate("""() => [...document.querySelectorAll('#rows tr')]
        .slice(0, 30).map(tr => Math.round(tr.getBoundingClientRect().bottom))""")
    fitting = [b for b in bottoms if b <= MAX_HEIGHT]
    if len(fitting) < min_rows:
        raise SystemExit(f"{stem}: only {len(fitting)} rows fit above {MAX_HEIGHT}px")
    png = page.screenshot(clip={"x": 0, "y": 0, "width": WIDTH, "height": max(fitting)})
    ctx.close()

    path = OUT / f"{stem}-{theme}.png"
    path.write_bytes(shrink(png))
    return path


def main() -> None:
    if not (DOCS / "index.html").exists():
        raise SystemExit("docs/index.html is missing; run `make curate` first")
    OUT.mkdir(exist_ok=True)
    srv, base = serve()
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            for stem, query, min_rows in SHOTS:
                for theme in ("light", "dark"):
                    path = capture(browser, base + query, theme, stem, min_rows)
                    print(f"  {path.relative_to(ROOT)}  {path.stat().st_size // 1024} KB")
            browser.close()
    finally:
        os.killpg(os.getpgid(srv.pid), signal.SIGTERM)
        srv.wait(timeout=10)


if __name__ == "__main__":
    main()
