"""
Visual theme for the Video Transcriber App.

One stylesheet styles the whole window. Widgets carry a small set of
properties that the stylesheet targets instead of inline styles:

- objectName "central", "settingsPanel", "queueList"
- QPushButton  property "variant": "" (default), "primary", "subtle", "danger-ghost"
- QLabel       property "role": "field", "heading", "caption", "strong", "path", "badge"
- QLabel badge property "tone": "ok", "warn", "neutral"
- QLabel path  property "empty": True when no folder is selected

After changing one of these properties at runtime, re-polish the widget
(style().unpolish(w); style().polish(w)) so the new rule applies.
"""

from pathlib import Path


class ModernTheme:
    """Palette, type scale and the application stylesheet."""

    # Cool neutrals with a single deep-teal accent. Accent on white is ~5.2:1.
    COLORS = {
        'canvas': '#F4F6F8',          # window background
        'surface': '#FFFFFF',         # panels, list, inputs
        'line': '#DDE2E8',            # panel and list borders
        'line_strong': '#C5CCD6',     # control borders
        'line_hover': '#AEB7C2',
        'row_hover': '#F3F5F8',
        'control_pressed': '#E8ECF0',

        'ink': '#18202B',             # primary text
        'ink_muted': '#546071',       # labels, secondary text
        'ink_faint': '#8994A3',       # placeholder / queued text

        'accent': '#0F7A6C',
        'accent_hover': '#0C685C',
        'accent_pressed': '#09564C',
        'accent_tint': '#E4F3F0',     # selection, success badge
        'accent_tint_soft': '#F1F9F7',  # active queue row
        'accent_disabled': '#A9CFC8',

        'danger': '#C23B3B',
        'danger_tint': '#FBEAEA',
        'warn_text': '#85570A',
        'warn_tint': '#FBF1D9',

        'track': '#E3E8EE',           # progress track
        'text_on_accent': '#FFFFFF',
    }

    RADIUS_PANEL = 10
    RADIUS_CONTROL = 6

    FONT_SIZE = 13
    FONT_SIZE_SMALL = 12
    FONT_SIZE_HEADING = 14

    ICON_DIR = Path(__file__).resolve().parents[3] / "assets" / "icons"

    @classmethod
    def icon_url(cls, name: str) -> str:
        """Return an absolute, forward-slash path to an icon for use in url(...)."""
        return (cls.ICON_DIR / name).as_posix()

    @staticmethod
    def font_family() -> str:
        """Pick the native Windows UI font available on this machine."""
        from PyQt6.QtGui import QFontDatabase
        from PyQt6.QtWidgets import QApplication

        available = set(QFontDatabase.families())
        for family in ("Segoe UI Variable Text", "Segoe UI"):
            if family in available:
                return family
        return QApplication.font().family()

    @classmethod
    def get_stylesheet(cls) -> str:
        """Build the stylesheet for the main window and its children."""
        c = cls.COLORS
        rp = cls.RADIUS_PANEL
        rc = cls.RADIUS_CONTROL
        font = cls.font_family()
        check = cls.icon_url("check.svg")
        chevron_down = cls.icon_url("chevron-down.svg")
        chevron_up = cls.icon_url("chevron-up.svg")

        return f"""
        QMainWindow, QWidget#central {{
            background-color: {c['canvas']};
        }}

        QWidget {{
            font-family: "{font}";
            font-size: {cls.FONT_SIZE}px;
            color: {c['ink']};
        }}

        /* ---------- Labels ---------- */

        QLabel {{
            background: transparent;
            color: {c['ink']};
        }}
        QLabel[role="field"] {{
            color: {c['ink_muted']};
        }}
        QLabel[role="heading"] {{
            font-size: {cls.FONT_SIZE_HEADING}px;
            font-weight: 600;
        }}
        QLabel[role="caption"] {{
            color: {c['ink_muted']};
            font-size: {cls.FONT_SIZE_SMALL}px;
        }}
        QLabel[role="strong"] {{
            font-weight: 600;
        }}
        QLabel[role="path"][empty="true"] {{
            color: {c['ink_faint']};
        }}
        QLabel[role="badge"] {{
            font-size: {cls.FONT_SIZE_SMALL}px;
            padding: 2px 9px;
            border-radius: 10px;
            color: {c['ink_muted']};
            background-color: {c['canvas']};
        }}
        QLabel[role="badge"][tone="ok"] {{
            color: {c['accent_pressed']};
            background-color: {c['accent_tint']};
        }}
        QLabel[role="badge"][tone="warn"] {{
            color: {c['warn_text']};
            background-color: {c['warn_tint']};
        }}

        /* ---------- Settings panel ---------- */

        QFrame#settingsPanel {{
            background-color: {c['surface']};
            border: 1px solid {c['line']};
            border-radius: {rp}px;
        }}

        /* ---------- Buttons ---------- */

        QPushButton {{
            background-color: {c['surface']};
            color: {c['ink']};
            border: 1px solid {c['line_strong']};
            border-radius: {rc}px;
            padding: 0px 14px;
            min-height: 30px;
            font-weight: 600;
        }}
        QPushButton:hover {{
            background-color: {c['row_hover']};
            border-color: {c['line_hover']};
        }}
        QPushButton:pressed {{
            background-color: {c['control_pressed']};
        }}
        QPushButton:focus {{
            border-color: {c['accent']};
        }}
        QPushButton:disabled {{
            color: {c['ink_faint']};
            background-color: {c['canvas']};
            border-color: {c['line']};
        }}

        QPushButton[variant="primary"] {{
            background-color: {c['accent']};
            color: {c['text_on_accent']};
            border: 1px solid {c['accent']};
            padding: 0px 20px;
        }}
        QPushButton[variant="primary"]:hover {{
            background-color: {c['accent_hover']};
            border-color: {c['accent_hover']};
        }}
        QPushButton[variant="primary"]:pressed {{
            background-color: {c['accent_pressed']};
            border-color: {c['accent_pressed']};
        }}
        QPushButton[variant="primary"]:focus {{
            border-color: {c['accent_pressed']};
        }}
        QPushButton[variant="primary"]:disabled {{
            background-color: {c['accent_disabled']};
            border-color: {c['accent_disabled']};
            color: {c['text_on_accent']};
        }}

        QPushButton[variant="subtle"] {{
            border-color: transparent;
            background-color: transparent;
            color: {c['accent']};
            padding: 0px 8px;
        }}
        QPushButton[variant="subtle"]:hover {{
            background-color: {c['accent_tint']};
        }}
        QPushButton[variant="subtle"]:focus {{
            border-color: {c['accent']};
        }}

        QPushButton[variant="danger-ghost"] {{
            border-color: transparent;
            background-color: transparent;
            color: {c['ink_muted']};
            padding: 0px 10px;
        }}
        QPushButton[variant="danger-ghost"]:hover {{
            color: {c['danger']};
            background-color: {c['danger_tint']};
        }}
        QPushButton[variant="danger-ghost"]:focus {{
            border-color: {c['danger']};
        }}
        QPushButton[variant="subtle"]:disabled,
        QPushButton[variant="danger-ghost"]:disabled {{
            color: {c['ink_faint']};
            background-color: transparent;
            border-color: transparent;
        }}

        /* ---------- Check boxes ---------- */

        QCheckBox {{
            spacing: 8px;
            background: transparent;
            color: {c['ink']};
            min-height: 30px;
        }}
        QCheckBox:disabled {{
            color: {c['ink_faint']};
        }}
        QCheckBox::indicator {{
            width: 16px;
            height: 16px;
            border: 1px solid {c['line_strong']};
            border-radius: 4px;
            background-color: {c['surface']};
        }}
        QCheckBox::indicator:hover {{
            border-color: {c['accent']};
        }}
        QCheckBox:focus::indicator {{
            border-color: {c['accent']};
        }}
        QCheckBox::indicator:checked {{
            background-color: {c['accent']};
            border-color: {c['accent']};
            image: url("{check}");
        }}
        QCheckBox::indicator:disabled {{
            background-color: {c['canvas']};
            border-color: {c['line']};
        }}
        QCheckBox::indicator:checked:disabled {{
            background-color: {c['accent_disabled']};
            border-color: {c['accent_disabled']};
        }}

        /* ---------- Drop-downs and spin boxes ---------- */

        QComboBox, QSpinBox {{
            background-color: {c['surface']};
            color: {c['ink']};
            border: 1px solid {c['line_strong']};
            border-radius: {rc}px;
            min-height: 30px;
        }}
        QComboBox {{
            padding: 0px 28px 0px 10px;
        }}
        QSpinBox {{
            padding: 0px 22px 0px 8px;
        }}
        QComboBox:hover, QSpinBox:hover {{
            border-color: {c['line_hover']};
        }}
        QComboBox:focus, QComboBox:on, QSpinBox:focus {{
            border-color: {c['accent']};
        }}
        QComboBox:disabled, QSpinBox:disabled {{
            color: {c['ink_faint']};
            background-color: {c['canvas']};
            border-color: {c['line']};
        }}
        QComboBox::drop-down {{
            subcontrol-origin: padding;
            subcontrol-position: center right;
            width: 26px;
            border: none;
        }}
        QComboBox::down-arrow {{
            image: url("{chevron_down}");
            width: 12px;
            height: 12px;
        }}
        QComboBox QAbstractItemView {{
            background-color: {c['surface']};
            border: 1px solid {c['line']};
            border-radius: {rc}px;
            padding: 4px;
            outline: none;
            selection-background-color: {c['accent_tint']};
            selection-color: {c['ink']};
        }}
        QSpinBox::up-button, QSpinBox::down-button {{
            subcontrol-origin: border;
            width: 20px;
            border: none;
            border-left: 1px solid {c['line']};
            background: transparent;
        }}
        QSpinBox::up-button {{
            subcontrol-position: top right;
            border-top-right-radius: {rc}px;
        }}
        QSpinBox::down-button {{
            subcontrol-position: bottom right;
            border-bottom-right-radius: {rc}px;
        }}
        QSpinBox::up-button:hover, QSpinBox::down-button:hover {{
            background-color: {c['row_hover']};
        }}
        QSpinBox::up-arrow {{
            image: url("{chevron_up}");
            width: 9px;
            height: 9px;
        }}
        QSpinBox::down-arrow {{
            image: url("{chevron_down}");
            width: 9px;
            height: 9px;
        }}

        /* ---------- Queue ---------- */

        QListWidget#queueList {{
            background-color: {c['surface']};
            border: 1px solid {c['line']};
            border-radius: {rp}px;
            padding: 4px;
            outline: none;
        }}

        /* ---------- Progress ---------- */

        QProgressBar {{
            background-color: {c['track']};
            border: none;
            border-radius: 3px;
        }}
        QProgressBar::chunk {{
            background-color: {c['accent']};
            border-radius: 3px;
        }}

        /* ---------- Scroll bars ---------- */

        QScrollBar:vertical {{
            background: transparent;
            width: 10px;
            margin: 4px 2px 4px 0px;
        }}
        QScrollBar::handle:vertical {{
            background-color: {c['line_strong']};
            border-radius: 4px;
            min-height: 32px;
        }}
        QScrollBar::handle:vertical:hover {{
            background-color: {c['line_hover']};
        }}
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0px;
            border: none;
            background: none;
        }}
        QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{
            background: none;
        }}

        /* ---------- Status bar, tooltips, dialogs ---------- */

        QStatusBar {{
            background-color: {c['surface']};
            border-top: 1px solid {c['line']};
            color: {c['ink_muted']};
            font-size: {cls.FONT_SIZE_SMALL}px;
        }}
        QStatusBar::item {{
            border: none;
        }}
        QToolTip {{
            background-color: {c['ink']};
            color: {c['text_on_accent']};
            border: none;
            border-radius: {rc}px;
            padding: 6px 8px;
            font-size: {cls.FONT_SIZE_SMALL}px;
        }}
        QMessageBox {{
            background-color: {c['surface']};
        }}
        QMessageBox QPushButton {{
            min-width: 72px;
        }}
        """
