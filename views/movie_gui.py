from PyQt6.QtWidgets import QMainWindow, QMessageBox, QTableWidgetItem

from views.movie_window import Ui_movieMainWindow
from models.movie import Movie
from controllers.movie_controller import MovieController


class MovieWindow(QMainWindow):
    """
    Main window for the Movie Collection Manager application.

    Display the movie collection and handle user interactions
    through the graphical interface.
    """

    def __init__(self) -> None:
        """
        Initialize the movie collection window.

        Set up the graphical interface, initialize the movie
        controller, connect buttons to their functions, and
        load the existing movie collection.

        Returns:
            None: This method does not return a value.
        """
        super().__init__()

        self.ui = Ui_movieMainWindow()
        self.ui.setupUi(self)

        self.movie_controller = MovieController()
        self.displayed_movies: list[Movie] = []

        self.ui.addMovieButton.clicked.connect(self.add_movie)
        self.ui.deleteMovieButton.clicked.connect(self.delete_movie)
        self.ui.searchLineEdit.textChanged.connect(self.search_movies)

        self.load_movies()

    def load_movies(self) -> None:
        """
        Load all movies from the collection and update the dashboard.

        Retrieve the movie records through the movie controller
        and display them in the movie table.

        Returns:
            None: This method does not return a value.
        """
        movies = self.movie_controller.get_all_movies()
        self.display_movies(movies)

    def display_movies(self, movies: list[Movie]) -> None:
        """
        Display movies in the table and update the movie counters.

        Args:
            movies (list[Movie]): A list of Movie objects to display.

        Returns:
            None: This method does not return a value.
        """
        self.displayed_movies = movies
        self.ui.moviesTableWidget.setRowCount(len(movies))

        for row, movie in enumerate(movies):
            self.ui.moviesTableWidget.setItem(
                row, 0, QTableWidgetItem(movie.title)
            )

            self.ui.moviesTableWidget.setItem(
                row, 1, QTableWidgetItem(movie.genre)
            )

            self.ui.moviesTableWidget.setItem(
                row, 2, QTableWidgetItem(str(movie.year))
            )

            self.ui.moviesTableWidget.setItem(
                row, 3, QTableWidgetItem(str(movie.rating))
            )

            status = "Watched" if movie.watched else "Not Watched"

            self.ui.moviesTableWidget.setItem(
                row, 4, QTableWidgetItem(status)
            )

        all_movies = self.movie_controller.get_all_movies()
        watched_count = sum(1 for movie in all_movies if movie.watched)

        self.ui.totalMoviesCountLabel.setText(str(len(all_movies)))
        self.ui.watchedCountLabel.setText(str(watched_count))

    def add_movie(self) -> None:
        """
        Validate movie information and add a new movie to the collection.

        Retrieve the movie details from the input fields, validate
        the information, create a Movie object, and save it through
        the movie controller.

        Returns:
            None: This method does not return a value.
        """
        title = self.ui.movieTitleLineEdit.text().strip()
        genre = self.ui.genreComboBox.currentText()
        year_text = self.ui.yearLineEdit.text().strip()
        rating_text = self.ui.ratingLineEdit.text().strip()
        watched = self.ui.watchedCheckBox.isChecked()

        if not title:
            QMessageBox.warning(
                self, "Invalid Input", "Please enter a movie title."
            )
            return

        if genre == "Select genre":
            QMessageBox.warning(
                self, "Invalid Input", "Please select a genre."
            )
            return

        try:
            year = int(year_text)
            rating = float(rating_text)

            if year < 1888 or year > 2100:
                raise ValueError

            if rating < 0 or rating > 10:
                raise ValueError

        except ValueError:
            QMessageBox.warning(
                self,
                "Invalid Input",
                "Enter a valid release year and a rating between 0 and 10."
            )
            return

        movie = Movie(title, genre, year, rating, watched)

        try:
            self.movie_controller.add_movie(movie)
            self.clear_form()
            self.load_movies()

            QMessageBox.information(
                self, "Success", "Movie added successfully."
            )

        except (OSError, ValueError) as error:
            QMessageBox.critical(
                self, "Error", f"Could not save movie: {error}"
            )

    def delete_movie(self) -> None:
        """
        Delete the selected movie from the collection.

        Identify the selected movie in the table, find its matching
        record in the collection, and remove it through the controller.

        Returns:
            None: This method does not return a value.
        """
        selected_row = self.ui.moviesTableWidget.currentRow()

        if selected_row < 0:
            QMessageBox.warning(
                self, "No Selection", "Please select a movie to delete."
            )
            return

        selected_movie = self.displayed_movies[selected_row]
        all_movies = self.movie_controller.get_all_movies()

        for index, movie in enumerate(all_movies):
            if (
                movie.title == selected_movie.title
                and movie.genre == selected_movie.genre
                and movie.year == selected_movie.year
                and movie.rating == selected_movie.rating
                and movie.watched == selected_movie.watched
            ):
                self.movie_controller.delete_movie(index)
                break

        self.search_movies()

    def search_movies(self) -> None:
        """
        Search the movie collection by title, genre, or release year.

        Retrieve the search text from the search field, request
        matching movies from the controller, and update the table.

        Returns:
            None: This method does not return a value.
        """
        search_text = self.ui.searchLineEdit.text().strip()
        movies = self.movie_controller.search_movies(search_text)

        self.display_movies(movies)

    def clear_form(self) -> None:
        """
        Clear all movie entry fields and restore their default values.

        Reset the title, genre, release year, rating, and watched
        checkbox after a movie has been successfully added.

        Returns:
            None: This method does not return a value.
        """
        self.ui.movieTitleLineEdit.clear()
        self.ui.genreComboBox.setCurrentIndex(0)
        self.ui.yearLineEdit.clear()
        self.ui.ratingLineEdit.clear()
        self.ui.watchedCheckBox.setChecked(False)