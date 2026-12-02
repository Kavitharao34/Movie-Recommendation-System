
import csv

def load_movies():
    movies = []

    with open("movies.csv", "r") as file:
        reader = csv.DictReader(file)

        for movie in reader:
            movie["rating"] = float(movie["rating"])
            movies.append(movie)

    return movies


def recommend_movies(genre):
    movies = load_movies()
    result = []

    for movie in movies:
        if movie["genre"].lower() == genre.lower():
            result.append(movie)

    result.sort(
        key=lambda movie: movie["rating"],
        reverse=True
    )

    return result
