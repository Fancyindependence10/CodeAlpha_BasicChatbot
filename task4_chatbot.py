import random
from datetime import datetime


def get_response(user_input):
    """Matches user input against rule-based intents and returns a response."""
    text = user_input.lower().strip()

    if any(word in text for word in ["hello", "hi", "hey", "greetings"]):
        return random.choice([
            "Hi there! How can I help you today?",
            "Hello! What's on your mind?",
            "Hey! Great to see you."
        ])

    elif "how are you" in text:
        return random.choice([
            "I'm running smoothly, thanks for asking! How are you?",
            "Doing great—all systems operational! How about you?"
        ])

    elif any(phrase in text for phrase in ["your name", "who are you"]):
        return "I'm PyBot, a rule-based assistant built in Python."

    elif "time" in text:
        return f"The current time is {datetime.now().strftime('%I:%M %p')}."

    elif "date" in text or "today" in text:
        return f"Today's date is {datetime.now().strftime('%B %d, %Y')}."

    elif "help" in text:
        return "Try asking: 'hello', 'how are you', 'what is the time', 'what is today's date', or 'bye'."

    elif text in ["bye", "exit", "quit", "goodbye"]:
        return "Goodbye! Have a productive day."

    else:
        return "I didn't quite catch that. Type 'help' to see what I can respond to."


def run_chatbot():
    """Main conversation loop with transcript logging."""
    transcript = []
    print("=== PYBOT ASSISTANT (Type 'help' for options, 'bye' to exit) ===\n")

    while True:
        user_msg = input("You: ").strip()
        if not user_msg:
            continue

        bot_reply = get_response(user_msg)
        print(f"Bot: {bot_reply}\n")

        transcript.append(f"You: {user_msg}")
        transcript.append(f"Bot: {bot_reply}")

        if user_msg.lower() in ["bye", "exit", "quit", "goodbye"]:
            break

    with open("chat_transcript.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(transcript) + "\n")
    print("[+] Conversation saved to 'chat_transcript.txt'.")


if __name__ == "__main__":
    run_chatbot()
