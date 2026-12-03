"""Render the README diagram and the GitHub social preview.

Uses Playwright's Chromium:
- architecture.html at device scale factor 2 (800 CSS px -> 1600 px wide), light and dark
- social-preview.html at exactly 1280 x 640 (needs docs/images/hero.png)

    pip install playwright
    python -m playwright install chromium
    python docs/diagrams/render.py

Writes docs/images/architecture-light.png, docs/images/architecture-dark.png and
docs/images/social-preview.png.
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

        if (OUT_DIR / "hero.png").exists():
            social = browser.new_page(viewport={"width": 1280, "height": 640}, device_scale_factor=1)
            social.goto((HERE / "social-preview.html").as_uri())
            social.wait_for_load_state("load")
            out = OUT_DIR / "social-preview.png"
            social.locator("#canvas").screenshot(path=str(out))
            print(f"wrote {out}")
        else:
            print("skipped social-preview.png (docs/images/hero.png not found)")
        browser.close()


if __name__ == "__main__":
    main()
