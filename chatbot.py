
import os


class ChatBot:

    def __init__(self):
        self.name = os.getenv("BOT_NAME", "Day5ChatBot")

    def get_reply(self, message: str) -> str:

        message = message.strip().lower()

        if not message:
            return "Please enter a message."

        elif "hello" in message or "hi" in message:
            return "Hello! Welcome to my chatbot."

        elif "name" in message:
            return "I am " + self.name

        elif "python" in message:
            return "Python is a popular programming language."

        elif "fastapi" in message:
            return "FastAPI is a Python web framework."

        elif "bye" in message:
            return "Goodbye! Have a nice day."

        else:
            return "Sorry, I don't understand your message."
