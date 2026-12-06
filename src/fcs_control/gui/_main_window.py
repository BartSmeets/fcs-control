"""
Builds the Main Window

"""

from PySide6.QtWidgets import (
    QHBoxLayout,
    QMainWindow,
    QMessageBox,
    QWidget,
)

from fcs_control.devices import get_device_manager

from ._menu_bar import MenuBar
from .panels._delay_panel import DelayPanel
from .panels._experiment_panel import ExperimentPanel
from .panels._log_panel import LogPanel
from .panels._voltage_panel import VoltagePanel


class MainWindow(QMainWindow):
    """
    Builds the main window.

    Combines `LogPanel`, `VoltagePanel`, `MaterialPanel`, and `DelayPanel`.

    """
    def __init__(self):
        super().__init__()

        # Page Settings
        self.setWindowTitle("FCS: Free Cluster Setup")
        layout = QHBoxLayout()

        # Panels
        layout.addWidget(LogPanel(self))
        self.device_manager = get_device_manager()  # Load device manager after logpanel to add to log already

        self.voltage_panel = VoltagePanel(self)
        self.delay_panel = DelayPanel(self)
        self.experiment_panel = ExperimentPanel(self)

        layout.addWidget(self.voltage_panel)
        layout.addWidget(self.delay_panel)
        layout.addWidget(self.experiment_panel)

        # Cobined Panels as Widget
        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)

        # Menu Bar
        self.menu_bar = MenuBar(self)
        self.setMenuBar(self.menu_bar)

    def get_all_settings(self):
        return {
            "voltages": self.voltage_panel.get_settings(),
            "delays": self.delay_panel.get_settings(),
            "experiment": self.experiment_panel.get_settings(),
        }

    def closeEvent(self, event):
        box = QMessageBox(self)
        box.setIcon(QMessageBox.Icon.Question)
        box.setWindowTitle("Close FCS Control")
        box.setText("Close the application?")
        box.setInformativeText(
            "Remember to fill in the logbook after closing."
            "\n"
            "\nOr else..."
            )

        close_btn = box.addButton("Close", QMessageBox.ButtonRole.AcceptRole)
        cancel_btn = box.addButton(QMessageBox.StandardButton.Cancel)
        box.setDefaultButton(cancel_btn)
        box.setEscapeButton(cancel_btn)

        box.exec()

        if box.clickedButton() is close_btn:
            event.accept()
        else:
            event.ignore()
