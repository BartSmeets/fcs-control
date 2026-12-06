"""
Main app

"""
import ctypes
import sys
from importlib.resources import files

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication

from fcs_control.gui import MainWindow


# Run Application
def main():

    if sys.platform == "win32":
        # Stops Windows grouping the app under python.exe in the taskbar
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
            "bartsmeets.fcs_control"
        )

    app = QApplication(sys.argv)

    icon_path = files("fcs_control") / "gui" / "assets" / "icon.ico"
    app.setWindowIcon(QIcon(str(icon_path)))

    window = MainWindow()
    window.showMaximized()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()