class Movie:
    """
    Represent a movie stored in the movie collection.

    This class stores the movie's title, genre, release year,
    rating, and watched status.
    """

    def __init__(
        self,
        title: str,
        genre: str,
        year: int,
        rating: float,
        watched: bool
    ) -> None:
        """
        Initialize a movie object with its information.

        Args:
            title (str): The title of the movie.
            genre (str): The movie's genre.
            year (int): The movie's release year.
            rating (float): The movie's rating from 0 to 10.
            watched (bool): True if the movie has been watched,
                otherwise False.

        Returns:
            None: Initializes the movie object's attributes.
        """
        self.title = title
        self.genre = genre
        self.year = year
        self.rating = rating
        self.watched = watched