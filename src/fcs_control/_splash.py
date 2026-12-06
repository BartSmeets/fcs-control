"""
Startup splash screen.

Keep this module free of heavy imports (and do not move it into the gui
package): it must be importable before the slow parts of the app load.
"""
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QIcon, QPainter, QPixmap
from PySide6.QtWidgets import QApplication, QSplashScreen

_WIDTH, _HEIGHT = 400, 340
_ICON_SIZE = 256
_BACKGROUND = "#F5F7FA"
_TEXT_COLOUR = "#2C3E50"


def _make_pixmap(icon: QIcon) -> QPixmap:
    """Canvas with the icon at the top and a free strip below for status text."""
    pixmap = QPixmap(_WIDTH, _HEIGHT)
    pixmap.fill(QColor(_BACKGROUND))

    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
    painter.drawPixmap(
        (_WIDTH - _ICON_SIZE) // 2, 20, icon.pixmap(_ICON_SIZE, _ICON_SIZE)
    )
    painter.end()
    return pixmap


class Splash(QSplashScreen):
    def __init__(self, icon: QIcon):
        super().__init__(_make_pixmap(icon), Qt.WindowType.WindowStaysOnTopHint)

    def status(self, text: str) -> None:
        """Show a status message and repaint right away."""
        self.showMessage(
            text,
            Qt.AlignmentFlag.AlignBottom | Qt.AlignmentFlag.AlignHCenter,
            QColor(_TEXT_COLOUR),
        )
        # The event loop is not running yet, so paint manually
        QApplication.processEvents()