import sqlite3

def create_db():
    conn = sqlite3.connect("movies.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS movies(
            id INTEGER PRIMARY KEY,
            title TEXT,
            release_date TEXT,
            vote_average REAL
        )
    """)
    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_db()
