"""
Main app

"""
import ctypes
import sys
from importlib.resources import files

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication

from fcs_control._splash import Splash


# Run Application
def main():

    if sys.platform == "win32":
        # Stops Windows grouping the app under python.exe in the taskbar
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
            "bartsmeets.fcs_control"
        )

    app = QApplication(sys.argv)

    icon = QIcon(str(files("fcs_control") / "gui" / "assets" / "icon.ico"))
    app.setWindowIcon(icon)

    splash = Splash(icon)
    splash.show()
    splash.status("Loading modules...")

    from fcs_control.gui import MainWindow  # heavy import, after the splash

    splash.status("Connecting to devices...")
    window = MainWindow()

    window.showMaximized()
    splash.finish(window)
    sys.exit(app.exec())


if __name__ == "__main__":
    main()