import requests
import json
import os

# Loads the TMDB API key
TMDB_API_KEY = os.environ.get("TMDB_API_KEY")


def main():
    router()


def router():
    """Displays the menu and routes user input to the chosen feature."""

    # Preloading genres to avoid repetitive call
    tv_genre = get_genres("tv")
    movie_genre = get_genres("movie")

    while True:
        print(menu())
        choice = input("Choose process: ")
        match choice:
            case "1":
                # Print all movie genres
                print(
                    f"""
-------------------------------------
|   {"\n|   ".join(movie_genre.values())}
-------------------------------------"""
                )
            case "2":
                # print all tv genres
                print(
                    f"""
-------------------------------------
|   {"\n|   ".join(tv_genre.values())}
-------------------------------------"""
                )
            case "3":
                browse_movie(movie_genre)
            case "4":
                browse_tv(tv_genre)
            case "5":
                query = input("Search: ")
                search(query, tv_genre, movie_genre)
            case "6":
                break
            case _:
                print("Invalid Choice. Try Again!")


# --------------------- CLI Functions -----------------------


def menu():
    """Returns the CLI menu as a formatted string."""

    return """+----------------------------------+
| WELCOME To the CLI_Movie Database |
|----------------------------------|
|                                  |
|    1. Get Movie Genres List      |
|    2. Get TV Genres List         |
|    3. Browse Movies              |
|    4. Browse TV Series           |
|    5. Search Movies/TV/People    |
|    6. Back                       |
|                                  |
+----------------------------------+
"""


def browse_movie(movie_genre):
    """Fetches movies via `discover("movie")` and prints them in a formatted table."""

    results = discover("movie")
    print("+-----------------------------------------------------+")
    for result in results:
        print(
            f"""| {result["title"]}
| {result["release_date"]}
| {", ".join([movie_genre[ids] for ids in result["genre_ids"]])}
+-----------------------------------------------------+"""
        )


def browse_tv(tv_genre):
    """Fetches movies via `discover("tv")` and prints them in a formatted table."""

    results = discover("tv")
    print("+-----------------------------------------------------+")
    for result in results:
        print(
            f"""| {result["name"]}
| {result["first_air_date"]}
| {", ".join([tv_genre[ids] for ids in result["genre_ids"]])}
+-----------------------------------------------------+"""
        )


def search(query, tv_genre, movie_genre, page="1"):
    """Retrieves search results and handles pagination, sending results to `parse_search_results()` for display."""

    search_results, total_pages = search_api(query, page)

    # Working of the results and printing output
    parse_search_results(search_results, tv_genre, movie_genre)

    # Implementing the feature of changing pages
    print(f"page {page} / {total_pages}")
    print("-----------------------------------")

    while True:
        nav = input("Navigate to page(to END search type exit): ")
        # Case insensitively entering exit ends the search session
        if nav.lower().strip() == "exit":
            return
        try:
            page_num = int(nav)
            if 0 < page_num <= total_pages:
                # Using return otherwise it would stack as using recursive function
                return search(query, tv_genre, movie_genre, page_num)
            else:
                print("Invalid Page Number")
        # User entering non integer value
        except ValueError:
            print("Invalid Page Number")


def parse_search_results(search_results, tv_genre, movie_genre):
    """Prints search results in a formatted layout"""

    for result in search_results:
        # Due to key name differences, mapping is done to simplify printing results
        if result["media_type"] == "tv":
            name = result["name"]
            original = result["original_name"]
            genres = tv_genre
        elif result["media_type"] == "movie":
            name = result["title"]
            original = result["original_title"]
            genres = movie_genre
        else:
            continue

        # Predefined format to be printed in
        print(
            f"""
    Name: {name}
    Original Name: {original}
    Original language: {result["original_language"]}
    Type: {result["media_type"]}
    Genres: {", ".join(genres[gid] for gid in result["genre_ids"])}
    """
        )


# --------------------- API Calls -----------------------


def get_genres(type: str):
    """Fetches TMDB genres for 'movie' or 'tv' and returns a dictionary mapping {id: name}."""

    url = f"https://api.themoviedb.org/3/genre/{type}/list?language=en"

    return {
        genre["id"]: genre["name"]
        for genre in requests.get(url, headers=get_headers()).json().get("genres")
    }


def discover(
    type: str = "tv",
    sort_by: str = "popularity.desc",
    with_genres: str = None,
    language: str = "en-Us",
):
    """Fetches movies or TV shows from TMDB with optional filters and returns a list of result objects."""

    url = "https://api.themoviedb.org/3/discover/" + type
    parameters = {
        "sort_by": sort_by,
        "with_genres": with_genres,
        "language": language,
    }

    return requests.get(url, headers=get_headers(), params=parameters).json().get("results")


def search_api(query: str, page: str):
    """Searches TMDB for a query string and returns a tuple of (results list, total number of pages)."""

    url = "https://api.themoviedb.org/3/search/multi"
    parameter = {"query": query, "language": "en-US", "page": int(page)}
    response = requests.get(url, headers=get_headers(), params=parameter).json()
    return response.get("results"), response.get("total_pages")


def get_headers():
    return {
        "accept": "application/json",
        "Authorization": os.environ.get("TMDB_API_KEY"),
    }


if __name__ == "__main__":
    main()
