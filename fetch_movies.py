import sqlite3
from movie_api import fetch_movies

def insert_movies(movies):
    conn = sqlite3.connect("movies.db")
    cursor = conn.cursor()
    for m in movies:
        cursor.execute("""
            INSERT OR REPLACE INTO movies(id, title, release_date, vote_average)
            VALUES (?, ?, ?, ?)
        """, (m['id'], m['title'], m['release_date'], m['vote_average']))
    conn.commit()
    conn.close()

if __name__ == "__main__":
    movies = fetch_movies()
    insert_movies(movies)
    print("Movies inserted into database successfully.")
