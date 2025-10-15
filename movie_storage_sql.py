from sqlalchemy import create_engine, text
import os
from dotenv import load_dotenv
import requests
import json

# Define the local database URL
DB_URL = "sqlite:///movies.sqlite3"

# Establish connection to OMDb API
load_dotenv()
api_key = os.getenv('API_KEY')
OMDb_URL = f"http://www.omdbapi.com/?apikey={api_key}&t="


# Create the engine
engine = create_engine(DB_URL, echo=False)

# Create the movies table if it does not exist
with engine.connect() as connection:
    connection.execute(text("""
        CREATE TABLE IF NOT EXISTS movies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT UNIQUE NOT NULL,
            year INTEGER NOT NULL,
            rating REAL NOT NULL
        )
    """))
    connection.commit()


def list_movies():
    """Retrieve all movies from the database."""
    with engine.connect() as connection:
        result = connection.execute(text("SELECT title, year, rating FROM movies"))
        movies = result.fetchall()

    return {row[0]: {"year": row[1], "rating": row[2]} for row in movies}


def get_poster(title):
    """Parse the poster URL from OMDb for a movie from the local database."""
    movies = list_movies()
    try:
        response = requests.get(OMDb_URL + title)
        answer = json.loads(response.text)
        poster_url = answer["Poster"]
        return poster_url
    except KeyError:
        noise = 'https://create.routenote.com/blog/wp-content/uploads/2024/02/white-noise-1400x825-1.jpg'
        return noise
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def add_movie(movie_name):
    """Add a new movie to the database."""
    with engine.connect() as connection:
        try:
            response = requests.get(OMDb_URL + movie_name)
            answer = json.loads(response.text)
            title = answer["Title"]
            year = answer["Year"]
            # Extract numeric rating from imdbRating instead of Ratings array
            rating = float(answer.get("imdbRating", 0))
            connection.execute(text("INSERT INTO movies (title, year, rating) VALUES (:title, :year, :rating)"),
                               {"title": title, "year": year, "rating": rating})
            connection.commit()
            print(f"Movie '{title}, {year}' added successfully.")
        except KeyError:
            print(f"Error: {answer['Error']}")
        except requests.exceptions.ConnectionError:
            print("No internet connection.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")


def delete_movie(title):
    """Delete a movie from the database."""
    with engine.connect() as connection:
        try:
            connection.execute(text("DELETE FROM movies WHERE title = :title"), {"title": title})
            connection.commit()
            # print(f"Movie '{title}' deleted successfully.")
        except Exception as e:
            print(f"Error: {e}")


def update_movie(title, year, rating):
    """Update a movie's rating in the database."""
    with engine.connect() as connection:
        try:
            connection.execute(text("UPDATE movies SET rating = :rating WHERE title = :title"), #, year = :year
                               {"title": title, "year": year, "rating": rating})
            connection.commit()
        except Exception as e:
            print(f"Error: {e}")