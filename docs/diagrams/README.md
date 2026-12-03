# Diagrams

`architecture.html` is the source of the "How it works" diagram in the main README. It is a self-contained HTML page (CSS and inline SVG) that uses the app's palette from `src/ui/styles/modern_theme.py` and the Segoe UI font.

## Render

The PNGs are rendered with Playwright's Chromium at device scale factor 2 (800 CSS px wide, so 1600 px images):

```bat
pip install playwright
python -m playwright install chromium
python docs/diagrams/render.py
```

This writes:

- `docs/images/architecture-light.png`
- `docs/images/architecture-dark.png` (the same page opened with `#dark`)

To preview in a browser, open `architecture.html`, or `architecture.html#dark` for the dark version. Keep each PNG under 400 KB.

The same script renders `social-preview.html` to `docs/images/social-preview.png` (exactly 1280 x 640), using `docs/images/hero.png` as its screenshot. Upload that PNG under the repository's Settings > General > Social preview.

## Screenshots

`hero.png`, `settings.png` and `demo.gif` in `docs/images/` were captured from a real run of the app on four short demo files made from the author's own tutorial audio, stored under `C:\Demo` so no personal paths appear.

## Credits

Icons from [Lucide](https://lucide.dev), ISC License.
