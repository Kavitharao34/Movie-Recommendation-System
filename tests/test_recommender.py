import unittest
from recommender import recommend_movies


class TestMovieRecommendations(unittest.TestCase):

    def test_scifi_movies(self):
        movies = recommend_movies("Sci-Fi")
        self.assertTrue(len(movies) > 0)

    def test_action_movies(self):
        movies = recommend_movies("Action")
        self.assertTrue(len(movies) > 0)

    def test_invalid_genre(self):
        movies = recommend_movies("Horror")
        self.assertEqual(movies, [])

    def test_rating_order(self):
        movies = recommend_movies("Sci-Fi")
        ratings = [movie["rating"] for movie in movies]

        self.assertEqual(
            ratings,
            sorted(ratings, reverse=True)
        )


if __name__ == "__main__":
    unittest.main()