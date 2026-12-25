
import re
from datetime import datetime

# Chatbot responses
responses = {
    "greeting": [
        "Hello! How can I help you?",
        "Hi there! Nice to meet you!",
        "Hey! What can I do for you?"
    ],
    "name": [
        "I am a simple AI chatbot.",
        "My name is Python Chatbot."
    ],
    "python": [
        "Python is a popular programming language.",
        "Python is easy to learn and use."
    ],
    "nlp": [
        "NLP stands for Natural Language Processing.",
        "NLP helps computers understand human language."
    ],
    "help": [
        "You can ask me about Python, NLP, or my name."
    ],
    "goodbye": [
        "Goodbye! Have a nice day!",
        "See you again!"
    ]
}

# Identify the user's message
def chatbot_response(message):

    # Convert text into lowercase words
    words = re.findall(r"\b\w+\b", message.lower())

    if any(word in words for word in ["hi", "hello", "hey"]):
        return responses["greeting"][0]

    elif "name" in words:
        return responses["name"][0]

    elif "python" in words:
        return responses["python"][0]

    elif "nlp" in words or "language" in words:
        return responses["nlp"][0]

    elif "help" in words:
        return responses["help"][0]

    elif any(word in words for word in ["bye", "goodbye", "exit"]):
        return responses["goodbye"][0]

    elif "time" in words:
        return "Current time is " + datetime.now().strftime("%H:%M:%S")

    else:
        return "Sorry, I don't understand. Please ask something else."


# Main chatbot program
print("================================")
print("       WELCOME TO AI CHATBOT")
print("================================")
print("Type 'bye' to stop the chatbot.")

while True:

    user_input = input("\nYou: ")

    if not user_input.strip():
        print("Bot: Please enter a message.")
        continue

    reply = chatbot_response(user_input)

    print("Bot:", reply)

    if any(word in re.findall(r"\b\w+\b", user_input.lower())
           for word in ["bye", "goodbye", "exit"]):
        break
