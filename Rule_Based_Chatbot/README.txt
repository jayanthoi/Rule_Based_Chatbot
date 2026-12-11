# Rule-Based Chatbot Using Python

## Project Overview

This project is a rule-based chatbot developed using Python. It recognizes user intentions through keyword mapping and regular expressions and generates appropriate responses from predefined response categories.

The chatbot supports continuous conversations without using external machine learning libraries.

## Objectives

- Understand the fundamentals of chatbot development.
- Implement rule-based pattern matching.
- Perform intent recognition using keyword mapping.
- Handle unknown user inputs using fallback responses.
- Generate varied responses using random selection.

## Technologies Used

- Python 3
- Regular Expressions (`re`)
- Random module (`random`)

## Features

- Case-insensitive keyword matching
- Intent recognition
- Word boundary detection
- Random response generation
- Continuous conversation
- Fallback responses
- Automatic conversation termination upon detecting a farewell intent

## Supported Conversation Topics

| Topic | Description |
|---|---|
| General Conversation | Greetings, gratitude and introductions |
| Education | Python, programming and learning |
| Technology | Artificial intelligence, machine learning and computers |
| Fitness | Gym, exercise, workouts and nutrition |

## How It Works

1. The chatbot receives input from the user.
2. The input is compared with predefined keywords using regular expressions.
3. The matching intent is identified.
4. A random response is selected from the corresponding response category.
5. If no matching intent is found, a fallback response is generated.
6. The conversation continues until a farewell intent is detected.

## How to Run

1. Install Python 3.
2. Open the project folder in a terminal.
3. Execute the following command:

   `python chatbot.py`

4. Enter a message to start the conversation.

No external libraries are required.

## Sample Conversation

    You: Hello
    Chatbot: Hello! How can I help you?

    You: What is AI?
    Chatbot: Artificial Intelligence enables machines to perform intelligent tasks.

    You: Tell me about gym
    Chatbot: Regular exercise helps improve strength and fitness.

    You: What is the weather?
    Chatbot: I don't understand.

    You: Bye
    Chatbot: Goodbye!

## Limitations

- The chatbot depends on predefined keywords and responses.
- It selects the first matching intent when multiple intents are present.
- It does not retain conversational context.
- It does not learn independently from user interactions.

## Future Improvements

- Expand the keyword and response database.
- Improve intent recognition.
- Introduce conversational memory.
- Develop a graphical user interface.
- Integrate natural language processing techniques.

## Conclusion

This project demonstrates the fundamental concepts of rule-based chatbot development using Python. It provides practical experience with dictionaries, functions, nested loops, regular expressions, intent recognition and response generation.