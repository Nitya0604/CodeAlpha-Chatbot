print("Welcome to ChatBot!")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower()

    if user == "hello":
        print("Bot: Hi! How can I help you?")

    elif user == "how are you":
        print("Bot: I am fine. Thanks for asking!")

    elif user == "what is your name":
        print("Bot: I am a Python ChatBot.")
        
    elif user == "what is your age":
        print("Bot: I don't have any age. ")
        
    elif user == "where do you live":
        print("Bot: I have no home, ")

    elif user == "what can you do": 
        print("I can answer of your question. ")
        
    elif user == "what is the weather":
        print("Bot: it's 45degree celsuis. ")
        
    elif user == "tell me a joke":
        print("Bot: I don't know any joke. ")
        

    elif user == "bye":
        print("Bot: biee!")
        break

    else:
        print("Bot: Sorry, I don't understand that.")
