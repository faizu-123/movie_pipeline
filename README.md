# Movie Pipeline Project

This project fetches popular movies from The Movie Database API, stores them in a local SQLite database, and allows you to retrieve the data.

## Setup

1. Clone or download the repository.
2. Install dependencies:
   ```
   pip install requests
   ```
3. Add your API key in `config.py`.
4. Run scripts:
   ```
   python database_setup.py
   python fetch_movies.py
   ```

## Files

- `config.py` → Store your API key
- `movie_api.py` → Fetch movies from API
- `database_setup.py` → Setup SQLite DB
- `fetch_movies.py` → Insert movies into DB
