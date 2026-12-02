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

## Credits

Icons from [Lucide](https://lucide.dev), ISC License.
