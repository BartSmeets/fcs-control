from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QDialog, QLabel, QPushButton, QTextEdit, QVBoxLayout


class _CommentEdit(QTextEdit):
    """Text edit where Enter confirms and Shift+Enter inserts a new line."""

    submitted = Signal()

    def keyPressEvent(self, event):
        if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            if event.modifiers() & Qt.KeyboardModifier.ShiftModifier:
                super().keyPressEvent(event)   # default behavior: new line
            else:
                self.submitted.emit()          # confirm
            return
        super().keyPressEvent(event)


class CommentBox(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle("Comment Box")

        layout = QVBoxLayout()
        description = QLabel("Do you have any final comments?")
        self.textbox = _CommentEdit()
        self.textbox.submitted.connect(self.accept)

        hint = QLabel("Enter to confirm, Shift+Enter for a new line")
        hint.setStyleSheet("color: gray;")

        self.submit = QPushButton("Send it!")
        self.submit.clicked.connect(self.accept)

        layout.addWidget(description)
        layout.addWidget(self.textbox)
        layout.addWidget(hint)
        layout.addWidget(self.submit)

        self.setLayout(layout)

    def get_comment(self) -> str:
        return self.textbox.toPlainText()
