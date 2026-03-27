from openai import OpenAI
import os


def main():
    ai_chat()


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


def parse_response(output):
    """Parses the raw AI response into a user-facing reply and updated memory."""
    return (
        output.split("MMA_UPDATTE:")[0].replace("AI_REPLY:", "").strip(),
        output.split("MMA_UPDATTE:")[1].strip(),
    )


if __name__ == "__main__":
    main()
