# Dictionary named movies for storing all the movies categorized by genre
movies = {
    "Action": ["John Wick", "Mad Max: Fury Road", "Die Hard", "Gladiator", "The Dark Knight"],
    "Comedy": ["The Mask", "Superbad", "Step Brothers", "The Hangover", "Johnny English"],
    "Drama": ["Forrest Gump", "The Pursuit of Happyness", "The Shawshank Redemption", "A Beautiful Mind", "Titanic"],
    "Sci-Fi": ["Interstellar", "Inception", "The Matrix", "Avatar", "Blade Runner 2049"],
    "Horror": ["The Conjuring", "A Quiet Place", "Insidious", "It", "Hereditary"],
    "Romance": ["The Notebook", "La La Land", "Pride and Prejudice", "A Walk to Remember", "Me Before You"],
    "Thriller": ["Gone Girl", "Shutter Island", "Prisoners", "Seven", "The Girl with the Dragon Tattoo"]
}

# Display available genres
print("Available Genres:")
for genre in movies:
    print("-", genre)

# Ask user for their favorite genre
genre = input("\nEnter your favorite genre: ").strip().title()

# Save genre to file on users interest
file = open("user_pref.txt", "w")
file.write(genre)
file.close()

# Recommend movies
if genre in movies:
    print(f"\nRecommended {genre} Movies:")
    for movie in movies[genre]:
        print("-", movie)
else:
    print("\nSorry, we don't have movies for that genre.")
