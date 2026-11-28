
def chatbot_response(message):
    message = message.lower()

    if "hello" in message or "hi" in message:
        return "Hello! How can I help you?"

    elif "name" in message:
        return "I am an AI Chatbot."

    elif "ai" in message:
        return "AI stands for Artificial Intelligence."

    elif "python" in message:
        return "Python is a popular programming language."

    elif "how are you" in message:
        return "I am fine. Thank you!"

    elif "bye" in message:
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I don't understand. Please ask something else."
