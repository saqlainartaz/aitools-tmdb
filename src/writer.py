import os
from openai import OpenAI


def main():
    menu()


def menu():
    """Displays the writer AI main menu and handles user navigation."""

    author = "J.K. Rowling"

    while True:

        choice = input(f"""+------------------------------------------------+
|----------------WRITER AI-------------------|
|                                                |
|        1. Choose Author                        |
|        2. Rewrite                              |
|        3. Back                                 |
|                                                |
|current_author: {author}
+------------------------------------------------+
Choice: """)

        match choice:
            case "1":
                author = input("Author: ")
            case "2":
                writer_ai(author)
            case "3":
                break
            case _:
                print("Invalid Choice!")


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


def prompt_loader(previous_response, user_query, author):
    """Builds the prompt to send to the AI using a template."""

    # Read prompt template from file
    with open("src/writer_prompt.txt", "r") as f:
        template = f.read()

    # Build and return prompt with previous memory, user input and author's name
    return template.replace("{previous_memory}", previous_response) \
        .replace("{user_query}", user_query) \
        .replace("{author}", author)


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


if __name__ == "__main__":
    main()
