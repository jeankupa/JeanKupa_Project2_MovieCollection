import csv
from pathlib import Path

from models.movie import Movie


class MovieController:
    """Manage the movie collection and its CSV storage."""

    def __init__(self) -> None:
        """
        Initialize the controller and prepare the CSV file.

        Create the data directory and CSV file if they do not exist.
        Add the column headers when the file is new or empty.

        Returns:
            None: Initializes the controller and prepares CSV storage.
        """
        self.file_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "movies.csv"
        )

        self.file_path.parent.mkdir(parents=True, exist_ok=True)

        if not self.file_path.exists() or self.file_path.stat().st_size == 0:
            with self.file_path.open(
                "w", newline="", encoding="utf-8"
            ) as file:
                writer = csv.writer(file)
                writer.writerow(
                    ["title", "genre", "year", "rating", "watched"]
                )

    def add_movie(self, movie: Movie) -> None:
        """
        Add a movie to the collection.

        Args:
            movie (Movie): The movie object to add.

        Returns:
            None: Saves the updated collection to the CSV file.
        """
        movies = self.get_all_movies()
        movies.append(movie)
        self._save_movies(movies)

    def get_all_movies(self) -> list[Movie]:
        """
        Retrieve all movies saved in the CSV file.

        Returns:
            list[Movie]: A list containing all movie objects.
        """
        movies = []

        with self.file_path.open(
            "r", newline="", encoding="utf-8"
        ) as file:
            reader = csv.DictReader(file)

            for row in reader:
                movie = Movie(
                    title=row["title"],
                    genre=row["genre"],
                    year=int(row["year"]),
                    rating=float(row["rating"]),
                    watched=row["watched"].lower() == "true"
                )
                movies.append(movie)

        return movies

    def search_movies(self, search_text: str) -> list[Movie]:
        """
        Search movies by title, genre, or release year.

        Args:
            search_text (str): The text used to search the collection.

        Returns:
            list[Movie]: Movies matching the search text.
        """
        movies = self.get_all_movies()
        search_text = search_text.lower().strip()

        if not search_text:
            return movies

        return [
            movie for movie in movies
            if search_text in movie.title.lower()
            or search_text in movie.genre.lower()
            or search_text in str(movie.year)
        ]

    def delete_movie(self, index: int) -> None:
        """
        Delete a movie using its position in the collection.

        Args:
            index (int): The position of the movie to delete.

        Raises:
            IndexError: If the index does not match a movie.

        Returns:
            None: Saves the collection after deleting the movie.
        """
        movies = self.get_all_movies()

        if index < 0 or index >= len(movies):
            raise IndexError("Movie selection is invalid.")

        movies.pop(index)
        self._save_movies(movies)

    def update_movie(self, index: int, updated_movie: Movie) -> None:
        """
        Update an existing movie in the collection.

        Args:
            index (int): The position of the movie to update.
            updated_movie (Movie): The updated movie information.

        Raises:
            IndexError: If the index does not match a movie.

        Returns:
            None: Saves the collection after updating the movie.
        """
        movies = self.get_all_movies()

        if index < 0 or index >= len(movies):
            raise IndexError("Movie selection is invalid.")

        movies[index] = updated_movie
        self._save_movies(movies)

    def _save_movies(self, movies: list[Movie]) -> None:
        """
        Save the movie collection to the CSV file.

        Args:
            movies (list[Movie]): The movies to save.

        Returns:
            None: Writes the movie collection to the CSV file.
        """
        with self.file_path.open(
            "w", newline="", encoding="utf-8"
        ) as file:
            writer = csv.writer(file)
            writer.writerow(
                ["title", "genre", "year", "rating", "watched"]
            )

            for movie in movies:
                writer.writerow([
                    movie.title,
                    movie.genre,
                    movie.year,
                    movie.rating,
                    movie.watched
                ])

# I used AI assistance to implement file path handling with
# pathlib, including locating the project data directory and
# creating the directory if it does not already exist.