"""
Queue list for the main window: one row per file with a status dot, the file
name, a status on the right, and a thin progress bar on the file being
processed. Purely presentational: the queue itself lives in QueueManager.

Rows keep the file path in Qt.ItemDataRole.UserRole (used by MainWindow to
find a row) and the display state in STATUS_ROLE / PROGRESS_ROLE.
"""

from typing import Optional

from PyQt6.QtCore import QRectF, QSize, Qt
from PyQt6.QtGui import QColor, QFont, QFontMetrics, QPainter, QPen
from PyQt6.QtWidgets import (
    QAbstractItemView, QListWidget, QListWidgetItem, QStyle, QStyledItemDelegate,
)

from src.ui.styles.modern_theme import ModernTheme

STATUS_ROLE = Qt.ItemDataRole.UserRole + 1
PROGRESS_ROLE = Qt.ItemDataRole.UserRole + 2

QUEUED = "queued"
IN_PROGRESS = "in_progress"
COMPLETED = "completed"
FAILED = "failed"

_STATUS_LABELS = {QUEUED: "Queued", COMPLETED: "Done", FAILED: "Failed"}


def status_text(status: str, progress: Optional[float] = None) -> str:
    """Human-readable status shown on the right of a queue row."""
    if status == IN_PROGRESS:
        return f"In progress {progress:.0f}%" if progress is not None else "In progress"
    return _STATUS_LABELS.get(status, "")


def set_item_status(item: QListWidgetItem, status: str, progress: Optional[float] = None) -> None:
    """Store a row's display state; the delegate repaints it."""
    item.setData(STATUS_ROLE, status)
    item.setData(PROGRESS_ROLE, progress)
    item.setData(
        Qt.ItemDataRole.AccessibleTextRole,
        f"{item.text()}, {status_text(status, progress)}",
    )


class QueueItemDelegate(QStyledItemDelegate):
    """Paints queue rows from STATUS_ROLE / PROGRESS_ROLE."""

    ROW_HEIGHT = 44

    def sizeHint(self, option, index):  # noqa: N802 (Qt override)
        return QSize(option.rect.width(), self.ROW_HEIGHT)

    def paint(self, painter: QPainter, option, index):  # noqa: D102
        c = ModernTheme.COLORS
        status = index.data(STATUS_ROLE) or QUEUED
        progress = index.data(PROGRESS_ROLE)
        name = index.data(Qt.ItemDataRole.DisplayRole) or ""

        painter.save()
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        row = QRectF(option.rect).adjusted(2, 1, -2, -1)

        # Row background: selection > hover > active file
        background = None
        if option.state & QStyle.StateFlag.State_Selected:
            background = c['accent_tint']
        elif option.state & QStyle.StateFlag.State_MouseOver:
            background = c['row_hover']
        elif status == IN_PROGRESS:
            background = c['accent_tint_soft']
        if background:
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(background))
            painter.drawRoundedRect(row, 6, 6)

        # Status dot: hollow when waiting, filled when active or finished
        dot_color = {
            QUEUED: c['ink_faint'],
            IN_PROGRESS: c['accent'],
            COMPLETED: c['accent'],
            FAILED: c['danger'],
        }.get(status, c['ink_faint'])
        dot = QRectF(row.left() + 12, row.center().y() - 4, 8, 8)
        if status == QUEUED:
            painter.setPen(QPen(QColor(dot_color), 1.5))
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.drawEllipse(dot.adjusted(0.75, 0.75, -0.75, -0.75))
        elif status == IN_PROGRESS:
            painter.setPen(QPen(QColor(dot_color), 1.5))
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.drawEllipse(dot.adjusted(-1, -1, 1, 1))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(dot_color))
            painter.drawEllipse(dot.adjusted(1.5, 1.5, -1.5, -1.5))
        else:
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(dot_color))
            painter.drawEllipse(dot)

        # Status text on the right
        status_font = QFont(option.font)
        status_font.setPixelSize(ModernTheme.FONT_SIZE_SMALL)
        if status == IN_PROGRESS:
            status_font.setWeight(QFont.Weight.DemiBold)
        status_label = status_text(status, progress)
        status_width = QFontMetrics(status_font).horizontalAdvance(status_label)
        status_color = {
            QUEUED: c['ink_faint'],
            IN_PROGRESS: c['accent'],
            COMPLETED: c['accent'],
            FAILED: c['danger'],
        }.get(status, c['ink_muted'])

        text_left = dot.right() + 12
        right_edge = row.right() - 14
        show_bar = status == IN_PROGRESS and progress is not None
        text_rect_height = row.height() - (12 if show_bar else 0)
        text_rect_top = row.top() + (2 if show_bar else 0)

        painter.setFont(status_font)
        painter.setPen(QColor(status_color))
        painter.drawText(
            QRectF(right_edge - status_width, text_rect_top, status_width, text_rect_height),
            int(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter),
            status_label,
        )

        # File name, elided to the space left of the status
        name_font = QFont(option.font)
        name_font.setPixelSize(ModernTheme.FONT_SIZE)
        painter.setFont(name_font)
        painter.setPen(QColor(c['ink'] if status != QUEUED else c['ink_muted']))
        name_width = max(0.0, right_edge - status_width - 16 - text_left)
        elided = QFontMetrics(name_font).elidedText(
            name, Qt.TextElideMode.ElideMiddle, int(name_width)
        )
        painter.drawText(
            QRectF(text_left, text_rect_top, name_width, text_rect_height),
            int(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter),
            elided,
        )

        # Inline progress bar for the active file
        if show_bar:
            track = QRectF(text_left, row.bottom() - 10, right_edge - text_left, 3)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(c['track']))
            painter.drawRoundedRect(track, 1.5, 1.5)
            fraction = max(0.0, min(1.0, float(progress) / 100.0))
            if fraction > 0:
                fill = QRectF(track.left(), track.top(), track.width() * fraction, track.height())
                painter.setBrush(QColor(c['accent']))
                painter.drawRoundedRect(fill, 1.5, 1.5)

        painter.restore()


class QueueListWidget(QListWidget):
    """QListWidget with the queue delegate and an empty-state hint."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("queueList")
        self.setItemDelegate(QueueItemDelegate(self))
        self.setUniformItemSizes(True)
        self.setMouseTracking(True)
        self.viewport().setAttribute(Qt.WidgetAttribute.WA_Hover, True)
        self.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.setVerticalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)

    def paintEvent(self, event):  # noqa: N802 (Qt override)
        super().paintEvent(event)
        if self.count():
            return

        c = ModernTheme.COLORS
        painter = QPainter(self.viewport())
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        area = QRectF(self.viewport().rect())

        title_font = QFont(self.font())
        title_font.setPixelSize(ModernTheme.FONT_SIZE_HEADING)
        title_font.setWeight(QFont.Weight.DemiBold)
        hint_font = QFont(self.font())
        hint_font.setPixelSize(ModernTheme.FONT_SIZE)

        painter.setFont(title_font)
        painter.setPen(QColor(c['ink']))
        painter.drawText(
            QRectF(area.left(), area.center().y() - 24, area.width(), 22),
            int(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter),
            "No files in the queue",
        )
        painter.setFont(hint_font)
        painter.setPen(QColor(c['ink_muted']))
        painter.drawText(
            QRectF(area.left(), area.center().y() + 2, area.width(), 20),
            int(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter),
            "Add video or audio files, or a whole folder, to get started.",
        )
        painter.end()
