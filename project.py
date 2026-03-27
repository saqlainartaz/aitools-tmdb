from src import chatbot
from src import writer
from src import movies
from src import environ_loader
import os
import sys


def main():
    """
    Displays the main menu and keeps the program running
    until the user chooses to exit.
    """

    # Loads API keys from the .env file
    environ_loader.load_env()

    while True:
        print(menu_items())
        router(input("Option: "))


def menu_items():
    """
    Returns the formatted main menu string.
    """

    return (
        """
+---------------- MENU -------------------+
-------------------------------------------
|          1. Movies Portal               |
|          2. AI Chat                     |
|          3. Writer AI                   |
|          4. Check API keys              |
|          5. Exit                        |
+-----------------------------------------+
"""
    )


def router(choice):
    """
    Routes the user's menu selection to the appropriate feature
    and validates required API keys before execution.
    """
    missing_keys = check_api_keys()
    match choice:
        case "1":
            if "TMDB_API_KEY" not in missing_keys:
                movies.router()
            else:
                print("Missing TMDB API key")
        case "2":
            if "GROQ_API_KEY" not in missing_keys:
                chatbot.ai_chat()
            else:
                print("Missing GROQ API key")

        case "3":
            if "GROQ_API_KEY" not in missing_keys:
                writer.menu()
            else:
                print("Missing GROQ API key")

        case "4":
            # Prints missing API keys
            if missing_keys:
                print(f"Add [{', '.join(missing_keys)}] API keys to .env file in the root directory")
            else:
                print("All required API Keys present")
        case "5":
            sys.exit()
        case _:
            return


def check_api_keys():
    """
    Returns a list of missing required API keys.
    """
    missing_keys = []

    if not os.environ.get("TMDB_API_KEY"):
        missing_keys.append("TMDB_API_KEY")

    if not os.environ.get("GROQ_API_KEY"):
        missing_keys.append("GROQ_API_KEY")

    return missing_keys


if __name__ == "__main__":
    main()
