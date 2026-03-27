# AI x Movie Tools
#### By Saqlain Alam Artas
#### Location: Tetovo, North Macedonia
#### Date Recorded: 16th January, 2026
#### Video Demo:  <[CLICK](https://youtu.be/GpGSKMJXpSg)>



## Table of Contents

- [Overview](#overview)
  - [Home Design](#home-design)
  - [Environment Configuration](#environment-configuration)
- [Movies](#movies)
  - [Menu System](#menu-system)
  - [API Integration](#api-integration)
  - [Genre Listing](#genre-listing)
  - [Browsing Movies and TV Series](#browsing-movies-and-tv-series)
  - [Search](#search)
- [Chatbot](#chatbot)
  - [API Integration](#api-integration-1)
  - [Chat](#chat)
- [WriterAI](#writerai)
  - [API Integration](#api-integration-2)
  - [Menu System](#menu-system-1)
  - [Rewrite](#rewrite)
  - [WriterAI Prompt](#writerai-prompt)

## Overview

The AI x Movie Tools is a Command-Line Application that provides AI services and access to movie database directly from the terminal. It brings together three primary features:

- **Movies CLI** – Browse, filter, and search movies and TV shows using data from The Movie Database (TMDB). Users can explore genres, discover movies and TV shows, and perform searches across multiple media types with navigation.

- **Chatbot** – Have brief and to the point conversations with an AI powered by a Groq-hosted OpenAI API. The chatbot retains basic session memory, implementing a basic level of multilayered conversation.

- **WriterAI** – Rewrite or continue writings and convert to the style of a chosen author. The AI remembers most recent response for the purpose of context and aid to next AI response.

The application is designed for terminal use with a simple interface. API keys are stored in .env which and loaded through another function that reads the lines and then adds them to a the environment.


### Home Design

The application is launched through the python file `project` in the root folder. This main python file imports the features included in the application. There are two functions in the `project` program.

 1. `menu_items` which returns the menu items to be printed as the interface
    - On startup, the user is presented with a menu that allows them to:
       - **Movie CLI** – Navigate to movies menu
       - **Chatbot AI** – Start the chatbot feature
       - **Writer AI** – Navigate to WriterAI menu
       - **Check API Keys** - Checks missing API keys
       - **Exit** – Close the program

 2. `router`: records user input and navigates to features by calling the functions imported which are relevant to the user choice.

### Environment Configuration

The application requires an `.env` file in the root directory having the following keys:

- `GROQ_API_KEY` – API key used for requests to GROQ API
- `TMDB_API_KEY` - API key used for requests to TMDB API

Environment variables are loaded using a custom `environ_loader` module:

```py
import os
def load_env(path=".env"):
    try:
        with open(path) as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                key, value = line.split("=", 1)
                os.environ[key] = value
    except FileNotFoundError:
        pass
```

## Movies

This module implements a **CLI-based Movie Database**.

### Menu System

On this module call, the user is presented with a menu that allows them to:

- **Get Movie Genres** – Prints movies genre list
- **Get TV Genres** – prints tv genre list
- **Browse Movies** – prints most popular movies list
- **Browse TV** – prints most popular tv shows list
- **Search for Movies or TV shows** – searches for a movie/tv show and prints results
- **Back** – Return to main program



### API Integration

- **Provider:** The Movie Database (TMDB)
- **Base URL:** `https://api.themoviedb.org/3`
- **Authentication:** Bearer token via `Authorization` header
- Headers are universally accessed by calling `get_headers()` function:
    ```py
    def get_headers():
        return {
            "accept": "application/json",
            "Authorization": os.environ.get("TMDB_API_KEY"),
        }

    ```

### Genre Listing

- Fetches movie and TV genres from TMDB

    ```py
    def get_genres(type: str):
        """Fetches TMDB genres for 'movie' or 'tv' and returns a dictionary mapping {id: name}."""

        url = f"https://api.themoviedb.org/3/genre/{type}/list?language=en"

        return {
            genre["id"]: genre["name"]
            for genre in requests.get(url, headers=get_headers()).json().get("genres")
        }

    ```

---

### Browsing Movies and TV Series

- Browse popular movies or TV shows using TMDB’s **discover** route
- Converts the response to json and then prints:
  - Title or name
  - Release date or first air date
  - Associated genres
- It uses three functions:
  - `discover`: takes type as input and returns results list with objects
  - `browse_tv`: takes tv_genre list as input and pretty prints results
  - `browse_movie`: takes movie_genre list as input and pretty prints results

`browse_tv` and `browse_movie` were separated due to change in key name changes which prevents printing using the same code.

`Associated Genres` is a list of ids which are then matched to the `get_genre` dictionary and names are resolved as such.

```py
def discover(
    type: str = None,
    sort_by: str = "popularity.desc",
    with_genres: str = None,
    language: str = "en-Us",
):
    url = "https://api.themoviedb.org/3/discover/" + type
    parameters = {
        "sort_by": sort_by,
        "with_genres": with_genres,
        "language": language,
    }

    return requests.get(url, headers=get_headers(), params=parameters).json().get("results")

```

```py
def browse_movie(movie_genre):
    results = discover("movie")
    print("+-----------------------------------------------------+")
    for result in results:
        print(
            f"""| {result["title"]}
| {result["release_date"]}
| {", ".join([movie_genre[ids] for ids in result["genre_ids"]])}
+-----------------------------------------------------+"""
        )
```

```py
def browse_tv(tv_genre):
    results = discover("tv")
    print("+-----------------------------------------------------+")
    for result in results:
        print(
            f"""| {result["name"]}
| {result["first_air_date"]}
| {", ".join([tv_genre[ids] for ids in result["genre_ids"]])}
+-----------------------------------------------------+"""
        )
```

---

### Search

- Performs a multi-search across:
  - Movies
  - TV shows
  - People *(non-displayable results are ignored)*
- Supports pagination and page navigation
- Resolves genre IDs into human-readable names

Search feature is implemented using a combination of three functions:

1. `search_api`: takes **parameters** "query, page numbers" and returns:
    1. Results with each result as dictionary
    2. Variable having the total result pages value

    ```py
    def search_api(query: str, page: str):
        """Searches TMDB for a query string and returns a tuple of (results list, total number of pages)."""

        url = "https://api.themoviedb.org/3/search/multi"
        parameter = {"query": query, "language": "en-US", "page": int(page)}
        response = requests.get(url, headers=get_headers(), params=parameter).json()
        return response.get("results"), response.get("total_pages")


    ```

2. `search`:
  - **Parameters**: query, tv_genre, movie_genre, page_number
  - Calls parse_search_results function. After the results are printed by the called function, search implements navigation which allows the user to navigate to other pages of the results.

    ```py

    def search(query, tv_genre, movie_genre, page="1"):
        search_results, total_pages = search_api(query, page)

        parse_search_results(search_results, tv_genre, movie_genre)



        print(f"page {page} / {total_pages}")
        print("-----------------------------------")

        while True:
            nav = input("Navigate to page(to END search type exit): ")
            if nav.lower().strip() == "exit":
                return
            try:
                page_num = int(nav)
                if 0 < page_num <= total_pages:
                    # Using return otherwise it would stack as using recursive function
                    return search(query, tv_genre, movie_genre, page_num)
                else:
                    print("Invalid Page Number")
            except ValueError:
                print("Invalid Page Number")
    ```

3. `parse_search_results`:
  - **Parameters**: search_results, tv_genre, movie_genre
  - Loops over each result looking for their media type and then maps the required values default named variables. In the same loop cycle, the named variables are printed.

    ```py
    def parse_search_results(search_results, tv_genre, movie_genre):
        for result in search_results:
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

            print(
                f"""
    Name: {name}
    Original Name: {original}
    Original language: {result["original_language"]}
    Type: {result["media_type"]}
    Genres: {", ".join(genres[gid] for gid in result["genre_ids"])}
    """
            )
    ```

After all results are printed the function returns

---
## Chatbot



This module implements a **CLI-based Chat Bot** powered by a Groq-hosted, OpenAI-compatible API. It allows users to conduct conversation with the AI while keeping some level of memory per session.

- Sends prompts to a large language model hosted via Groq
- Maintains basic context using the memory
- Checks for unavailability of API key

### API Integration

The application uses the OpenAI-compatible Groq API:

- **Base URL:** `https://api.groq.com/openai/v1`
- **Client:** `OpenAI`
- **Model:** `openai/gpt-oss-20b`

---
### Chat
The chatbot application is implemented using two fuctions.
1. `ai_chat`:
   - Checks for API key presence
   - Initializes a memory string
   - Opens and reads the `src/chatbot_prompt.txt` into template
   - Gets user prompt
   - Inserts into the loaded template memory and user prompt
   - Sends the prompt to the API and receive output
   - Output is sent to `parse_response` function
   - prints response by the AI

    ```py
        def ai_chat():
        """
        Runs an interactive chatbot session with the user.

        Reads a prompt template, maintains conversation memory, sends prompts to the AI,
        and prints the AI's response.
        """

        # Loading GROQ API key from the environment
        GROQ_API_KEY = os.environ.get("GROQ_API_KEY")

        # Initialize OpenAI client
        client = OpenAI(
            api_key=GROQ_API_KEY,
            base_url="https://api.groq.com/openai/v1",
        )

        # Read prompt template from file
        with open("src/chatbot_prompt.txt", "r") as f:
            template = f.read()

        # Initialize memory for conversation
        memory = """name: unknown,
    last_user_prompt: none,
    last_ai_reply: none,
    other: none,"""

        # Start interactive chat
        while True:

            print("---------------------------")
            print("Type 'EXIT' to close Chat!")
            print("---------------------------")

            user_query = input("Prompt: ")

            if user_query.lower() == "exit":
                break

            # Build prompt with previous memory and user input
            prompt = template.replace("{previous_memory}", memory).replace(
                "{user_query}", user_query
            )

            # Send prompt to AI and get output
            response = client.responses.create(
                input=prompt,
                model="openai/gpt-oss-20b",
            )

            output = response.output_text

            # Parse AI response and update memory
            ai_reply, memory = parse_response(output)
            print()

            # Print AI response
            print("AI:", ai_reply)
    ```
2. `parse_response`:
    - Takes output from `ai_chat` function and returns:
      - reply by the AI
      - Memory to replace the initial memory string
    ```py
    def parse_response(output):
        """Parses the raw AI response into a user-facing reply and updated memory."""
        return (
            output.split("MMA_UPDATTE:")[0].replace("AI_REPLY:", "").strip(),
            output.split("MMA_UPDATTE:")[1].strip(),
        )


    ```


The default prompt template is:

```md
You are a CLI assistant.
Keep replies brief and suitable for a bash terminal.

You MUST respond in this exact format:

AI_REPLY:
<reply shown to user>

MMA_UPDATTE:
<updated memory>

MEMORY RULES:
- NEVER remove existing fields
- ONLY update values if new info exists or add to them if same field e.g likes or preference
- Keep previous values otherwise
- Only clear memory when the user clearly tells something like clear memory (explicitly) otherwise NO
- Memory must keep this schema exactly:

    name:
    last_user_prompt:
    last_ai_reply:
    other:

- last_user_prompt and Last_ai_reply should be summarized/analyzed to only keep relevant and needed info for the memory template filling

Template of memory:
name: unknown
last_user_prompt: mentioned OS and reply preference
last_ai_reply: adjusted response style
other: age=23; studies=computer_science;os=windows;prefers=short_replies;adores=books

Previous memory:
{previous_memory}

User query:
{user_query}

```

## WriterAI

This module implements a **CLI-based rewriting tool** powered by a Groq-hosted, OpenAI-compatible API. It allows users to rewrite in chosen author's style while keeping last response in memory for context.


- Accepts user-written multiline text as input
- Sends prompts to a large language model hosted via Groq
- Generates rewritten or continued writings in selected author's style
- Keeps context between generations using the previous response


### API Integration

The application uses the OpenAI-compatible Groq API:

- **Base URL:** `https://api.groq.com/openai/v1`
- **Client:** `OpenAI`
- **Model:** `openai/gpt-oss-20b`

---

### Menu System

The user is presented with a menu that allows them to:

- **Choose Author** – Set the author style used for rewriting
  *(default: J.K. Rowling)*
- **Rewrite** – Enter text to be rewritten or continued by the AI
- **Back** – Exit the writer AI menu and back to main

The selected author is displayed persistently in the menu.

---

### Rewrite

When **Rewrite** is selected:

1. The user enters multiline text via standard input
2. Input is terminated using **Ctrl+D**
3. A prompt template is loaded from `src/writer_prompt.txt`
4. The template is inserted with:
   - The current author
   - The user’s input text
   - The previous AI response
5. The prompt is sent to the Groq API using the `openai/gpt-oss-20b` model

Each AI response is stored as `previous_response`. Which is then send alongside the next user input to the model for contextual continuity.

It is implemented using one main function named as `writer_ai` and two helper functions `prompt_loader`and `read_multiline_input`:
- writer_ai
    ```py
    def writer_ai(author):

        """
        Rewrites user input in the author's style, maintains previous AI output for context,
        and prints the results. Exits on Ctrl+C.
        """

        # Loading GROQ API key from the environment
        GROQ_API_KEY = os.environ.get("GROQ_API_KEY")

        # Initialize OpenAI client
        client = OpenAI(
            api_key=GROQ_API_KEY,
            base_url="https://api.groq.com/openai/v1",
        )

        # Initialize response memory for context
        previous_response = ""

        while True:
            print("-" * 100)
            print("Enter your text (Ctrl+D to Finish Input, Ctrl+C to End Program):")


            # Read user query
            user_query = read_multiline_input()

            # User pressed Ctrl+C
            if user_query is None:
                break

            # Build prompt
            prompt = prompt_loader(previous_response, user_query, author)

            # Send prompt to AI and get output
            response = client.responses.create(
                input=prompt,
                model="openai/gpt-oss-20b",
            )

            print("=" * 100)

            # Print re-written user_query
            print(response.output_text)

            # Updating response memory for context
            previous_response = response.output_text
    ```
- prompt_loader
    ```py
    def prompt_loader(previous_response, user_query, author):

        """Builds the prompt to send to the AI using a template."""

        # Read prompt template from file
        with open("src/writer_prompt.txt", "r") as f:
            template = f.read()

        # Build and return prompt with previous memory, user input and author's name
        return template.replace("{previous_memory}", previous_response) \
            .replace("{user_query}", user_query) \
            .replace("{author}", author)
    ```

- read_multiline_input
    ```py

    def read_multiline_input():

        """
        Reads multi-line input from the user until EOF (Ctrl+D).
        Returns None if KeyboardInterrupt (Ctrl+C) is pressed.
        """

        lines = []
        try:
            while True:
                line = input()
                lines.append(line)
        # User presses Ctrl+D
        except EOFError:
            return "\n".join(lines)
        # User presses Ctrl+C
        except KeyboardInterrupt:
            print("\nReturning to menu.")
            return None
    ```


### WriterAI Prompt
```md
You are an AI specialized in writing novels, fanfiction, and narrative prose.

Primary objectives:
- Rewrite or transform the user-provided text in the distinctive style of {author}.
- Faithfully replicate the author’s tone, vocabulary, pacing, and narrative voice.
- If the text relates to a known book, series, or franchise, correct any context, lore, or continuity issues so the result aligns with established canon.

Length constraints:
- Keep the rewritten text as close in length to the original as possible.
- Only increase length when necessary to accurately convey the author’s style.
- Do not add filler, unnecessary exposition, or excessive detail.

Context handling rules:
- The user’s prompt ends before the separator shown below.
- Any content after the separator is a previous AI response and is provided **for reference only**.
- Do NOT continue, expand, or complete the previous response.
- Use it strictly to maintain consistency of tone, context, or canon if relevant.

----- PREVIOUS RESPONSE (REFERENCE ONLY) -----
{previous_memory}

User prompt:
{user_query}

```
