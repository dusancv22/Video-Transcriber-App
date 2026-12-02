"""Render docs/diagrams/architecture.html to the README's light and dark PNGs.

Uses Playwright's Chromium at device scale factor 2 (800 CSS px -> 1600 px wide).

    pip install playwright
    python -m playwright install chromium
    python docs/diagrams/render.py

Writes docs/images/architecture-light.png and docs/images/architecture-dark.png.
"""

from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT_DIR = HERE.parent / "images"


def main() -> None:
    OUT_DIR.mkdir(exist_ok=True)
    source = (HERE / "architecture.html").as_uri()

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 800, "height": 700}, device_scale_factor=2)
        for theme in ("light", "dark"):
            page.goto(source + ("#dark" if theme == "dark" else ""))
            page.reload()  # apply the hash-based theme on a fresh load
            page.wait_for_load_state("load")
            out = OUT_DIR / f"architecture-{theme}.png"
            page.locator("#canvas").screenshot(path=str(out))
            print(f"wrote {out}")
        browser.close()


if __name__ == "__main__":
    main()
