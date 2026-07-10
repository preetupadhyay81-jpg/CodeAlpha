# Basic Rule-Based Chatbot
# Name: Preet Upadhyay
# Task 4

def chatbot():

    print("====================================")
    print("      Welcome to My Chatbot")
    print("====================================")
    print("You can chat with me.")
    print("Type 'bye' anytime to exit.\n")

    while True:

        user = input("You: ")
        message = user.lower()

        if message == "hello" or message == "hi":
            print("Bot: Hello! Nice to meet you.")

        elif message == "how are you":
            print("Bot: I am fine, thanks for asking.")
            print("Bot: How are you?")

        elif message == "i am fine":
            print("Bot: That's great!")

        elif message == "what is your name":
            print("Bot: My name is Basic Chatbot.")

        elif message == "who made you":
            print("Bot: I was created using Python.")

        elif message == "what can you do":
            print("Bot: I can answer some basic questions.")

        elif message == "thank you":
            print("Bot: You are welcome!")

        elif message == "good morning":
            print("Bot: Good Morning! Have a nice day.")

        elif message == "good night":
            print("Bot: Good Night! Sweet dreams.")

        elif message == "bye":
            print("Bot: Goodbye! Have a great day.")
            break

        else:
            print("Bot: Sorry, I don't understand your message.")

chatbot()