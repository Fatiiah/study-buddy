import os
from dotenv import load_dotenv
from mistralai import Mistral


# Load environment variables
load_dotenv()

API_KEY = os.getenv("MISTRAL_API_KEY")

if not API_KEY:
    raise SystemExit(
        "Error: MISTRAL_API_KEY not found. "
        "Please add it to your .env file."
    )


# Initialize Mistral client
client = Mistral(api_key=API_KEY)

MODEL = "mistral-small-latest"


# System message defining the tutor personality
messages = [
    {
        "role": "system",
        "content": (
            "You are Study Buddy, a friendly and supportive AI tutor. "
            "Explain concepts in simple language, step by step. "
            "Use examples where helpful. Encourage students to understand "
            "concepts rather than just memorize answers. "
            "Be patient, clear, and supportive. "
            "Keep answers focused on helping students learn."
        )
    }
]


def chat_with_study_buddy(user_input):
    """Send a question to Mistral and return the assistant's response."""

    # Save the student's message
    messages.append({
        "role": "user",
        "content": user_input
    })

    try:
        response = client.chat.complete(
            model=MODEL,
            messages=messages,
            temperature=0.3,
            max_tokens=500
        )

        assistant_reply = response.choices[0].message.content

        # Save the assistant's response for conversation memory
        messages.append({
            "role": "assistant",
            "content": assistant_reply
        })

        return assistant_reply

    except Exception as error:
        # Remove the unanswered user message so the history
        # remains consistent if the API request fails.
        messages.pop()

        print(f"\nSorry, something went wrong: {error}")
        print("Please check your connection and try again.\n")

        return None


def main():
    print("=" * 45)
    print("       WELCOME TO STUDY BUDDY")
    print("=" * 45)
    print("Your personal AI study assistant.")
    print("Ask questions and learn something new!")
    print("Type 'quit' or 'exit' to end the session.")
    print("-" * 45)

    while True:
        user_input = input("\nYou: ").strip()

        if not user_input:
            print("Please enter a question.")
            continue

        if user_input.lower() in ["quit", "exit"]:
            print("\nStudy Buddy: Great work today! Keep learning!")
            break

        reply = chat_with_study_buddy(user_input)

        if reply:
            print(f"\nStudy Buddy: {reply}")


if __name__ == "__main__":
    main()
