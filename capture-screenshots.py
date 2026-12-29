"""Shoot the four bounty screenshots from the game's ?demo= staging modes.

Needs Playwright with Chromium installed:
    python -m playwright install chromium
Then, from this directory:
    python capture-screenshots.py

Each shot sells one thing about the dive, in cover-first order:
  hero   the submersible hanging over the trench wall (the cover)
  vents  the cathedral vent field and its black smokers
  whale  the whale-fall oasis glowing on the abyssal plain
  map    the hand-drawn trench chart with the dive route on it

Shots are 1280x720 JPEGs, re-encoded at lower quality until each one
fits under the 256 KiB cap. The script also acts as an offline audit:
any console error, page error, or request that is not a file:// URL
fails the run, because the shipped game must make no network calls.
"""

import glob
import os
import pathlib
import sys

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
GAME_URL = (ROOT / "game" / "index.html").as_uri()
SHOTS_DIR = ROOT / "screenshots"

# (demo mode in the URL, file written under screenshots/)
SHOTS = [
    ("hero", "01-hero-cover.jpg"),
    ("house", "02-house-battle.jpg"),
    ("sweep", "03-sweeping.jpg"),
    ("final", "04-overhead-sheet.jpg"),
]

VIEWPORT = {"width": 1280, "height": 720}
MAX_BYTES = 256 * 1024
# Try crisp first; step quality down only while the file is too big.
QUALITY_STEPS = (88, 82, 76, 70, 62)
# Give particles and the chart-route animation time to settle.
SETTLE_MS = 1400


def launch_browser(playwright):
    """Start Chromium, falling back to a full build if needed.

    Playwright normally launches its bundled headless shell. Some
    installs only have the full Chromium binary, so if the plain
    launch fails, look for that binary in the Playwright cache and
    launch it explicitly. If neither exists, re-raise the original
    error so the real problem is visible.
    """
    try:
        return playwright.chromium.launch()
    except Exception:
        pattern = os.path.expanduser(
            "~/.cache/ms-playwright/chromium-*/chrome-linux64/chrome"
        )
        candidates = sorted(glob.glob(pattern))
        if not candidates:
            raise
        return playwright.chromium.launch(executable_path=candidates[-1])


def attach_guards(page, errors, external):
    """Record anything that would disqualify the bundle.

    Console errors and uncaught page errors go into `errors`; every
    request whose URL is not file:// goes into `external`. The lists
    are checked after all four shots, so one bad scene does not hide
    problems in the others.
    """

    def on_console(message):
        if message.type == "error":
            errors.append(message.text)

    def on_request(request):
        if not request.url.startswith("file://"):
            external.append(request.url)

    page.on("console", on_console)
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.on("request", on_request)


def capture_one(page, demo, filename):
    """Open one ?demo= scene and save it under the size cap."""
    page.goto(f"{GAME_URL}?demo={demo}", wait_until="domcontentloaded", timeout=90000)
    page.wait_for_timeout(SETTLE_MS)

    destination = SHOTS_DIR / filename
    for quality in QUALITY_STEPS:
        page.screenshot(path=str(destination), type="jpeg", quality=quality)
        if destination.stat().st_size < MAX_BYTES:
            break
    print("captured", filename, destination.stat().st_size // 1024, "KiB")


def main():
    SHOTS_DIR.mkdir(exist_ok=True)
    errors, external = [], []

    with sync_playwright() as playwright:
        browser = launch_browser(playwright)
        page = browser.new_page(viewport=VIEWPORT)
        attach_guards(page, errors, external)
        for demo, filename in SHOTS:
            capture_one(page, demo, filename)
        browser.close()

    if errors:
        print("CONSOLE ERRORS:", errors)
        return 1
    if external:
        print("EXTERNAL REQUESTS:", external)
        return 1
    print("zero console errors, zero external requests")
    return 0


if __name__ == "__main__":
    sys.exit(main())
