"""
Colour coding for the log panel.

Works on lines formatted as `%(asctime)s [%(levelname)s] %(name)s: %(message)s`.
"""
import re

from PySide6.QtGui import QColor, QFont, QSyntaxHighlighter, QTextCharFormat

_LEVELS = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
_WARNING = _LEVELS.index("WARNING")

# Mid-tone colours that stay readable on both light and dark backgrounds
_LEVEL_COLOURS = {
    "DEBUG": "#808080",
    "INFO": "#2e9e5b",
    "WARNING": "#d98a00",
    "ERROR": "#e03b3b",
    "CRITICAL": "#e03b3b",
}
_TIME_COLOUR = "#808080"
_NAME_COLOUR = "#4a86d8"

_LINE = re.compile(r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}[,.]\d+) \[(\w+)\] ([^:]+:)")


def _fmt(colour: str, bold: bool = False) -> QTextCharFormat:
    f = QTextCharFormat()
    f.setForeground(QColor(colour))
    if bold:
        f.setFontWeight(QFont.Weight.Bold)
    return f


class LogHighlighter(QSyntaxHighlighter):
    def __init__(self, document):
        super().__init__(document)
        self._time = _fmt(_TIME_COLOUR)
        self._name = _fmt(_NAME_COLOUR)
        self._level = {
            name: _fmt(colour, bold=True) for name, colour in _LEVEL_COLOURS.items()
        }
        self._message = {
            name: _fmt(_LEVEL_COLOURS[name], bold=(name == "CRITICAL"))
            for name in ("WARNING", "ERROR", "CRITICAL")
        }

    def highlightBlock(self, text: str) -> None:
        match = _LINE.match(text)

        if match is None:
            # Continuation line (e.g. a traceback): inherit the level above it
            previous = self.previousBlockState()
            self.setCurrentBlockState(previous)
            if previous >= _WARNING:
                self.setFormat(0, len(text), self._message[_LEVELS[previous]])
            return

        level = match.group(2)
        self.setCurrentBlockState(_LEVELS.index(level) if level in _LEVELS else 1)

        self.setFormat(match.start(1), len(match.group(1)), self._time)
        # Include the square brackets around the level
        self.setFormat(
            match.start(2) - 1,
            len(level) + 2,
            self._level.get(level, self._level["INFO"]),
        )
        self.setFormat(match.start(3), len(match.group(3)), self._name)

        # Warnings and errors also colour the message text itself
        if level in self._message:
            self.setFormat(match.end(), len(text) - match.end(), self._message[level])
