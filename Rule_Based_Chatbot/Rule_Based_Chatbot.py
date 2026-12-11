import re
import random

intents = {
    "farewell": ["bye", "goodbye", "see you"],

    "greeting": ["hi", "hello", "hey", "good morning"],

    "gratitude": ["thanks", "thank you"],

    "identity": ["your name", "who are you"],

    "education": ["study", "python", "programming", "learning"],

    "technology": ["ai", "machine learning", "computer", "technology"],

    "fitness": ["gym", "exercise", "workout", "fitness", "nutrition"]
}
responses = {
    "greeting": [
        "Hello! How can I help you?",
        "Hey! Nice to meet you."
    ],

    "gratitude": [
        "You're welcome!",
        "Happy to help!"
    ],

    "farewell": [
        "Goodbye!",
        "See you soon!"
    ],

    "identity": [
        "I am a rule-based chatbot developed using Python."
    ],

    "education": [
        "Learning Python is a great way to start programming.",
        "Regular practice helps improve programming skills."
    ],

    "technology": [
        "Artificial Intelligence enables machines to perform intelligent tasks.",
        "Machine learning is a branch of Artificial Intelligence."
    ],

    "fitness": [
        "Regular exercise helps improve strength and fitness.",
        "A balanced diet and proper recovery are important."
    ],

    "unknown": [
        "I don't understand.",
        "Could you please rephrase your question?"
    ]
}

def get_intent(message):
    for intent in intents:
        for keyword in intents[intent]:
            if re.search(r'\b' + re.escape(keyword) + r'\b', message, re.IGNORECASE):
                return intent
    return "unknown"
def get_response(intent):
    if intent in responses:
        return random.choice(responses[intent])
    else:
        return random.choice(responses["unknown"])
while True:
    message = input("You: ")

    intent = get_intent(message)

    reply = get_response(intent)

    print("Chatbot: " + reply)

    if intent == "farewell":
        break
