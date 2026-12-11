import sys

from PyQt6.QtWidgets import QApplication

from views.movie_gui import MovieWindow


def main() -> None:
    """
    Launch the Movie Collection Manager application.

    Create the application, display the main window, and start
    the PyQt6 event loop.

    Returns:
        None: This function does not return a value.
    """
    app = QApplication(sys.argv)

    window = MovieWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()