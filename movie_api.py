import requests
from config import API_KEY

def fetch_movies():
    url = f"https://api.themoviedb.org/3/movie/popular?api_key={API_KEY}&language=en-US&page=1"
    response = requests.get(url)
    data = response.json()
    return data['results']

if __name__ == "__main__":
    movies = fetch_movies()
    for m in movies:
        print(m['title'], m['release_date'])
