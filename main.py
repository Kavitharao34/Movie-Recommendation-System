from recommender import recommend_movies

print("==============================")
print("   MOVIE RECOMMENDATION")
print("==============================")

print("Available genres:")
print("Sci-Fi")
print("Action")
print("Romance")
print("Comedy")

genre = input("\nEnter your favourite genre: ")

movies = recommend_movies(genre)

if movies:
    print("\nRecommended movies:")

    for movie in movies:
        print(movie["title"], "-", movie["rating"])
else:
    print("No movies found for this genre.")