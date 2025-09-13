# CodeAplha Internship [ Python Programming Task ]

#TASK 4: Basic Chatbot
#Goal: Build a simple rule-based chatbot.

def chatbot():
    while True:
        user_input = input("You enter ").lower()
        if user_input == "hello":
            print("Bot: Hi!")
        elif user_input == "how are you":
            print("Bot: I'm fine, thanks!")
        elif user_input == "bye":
            print("Bot: Goodbye!")
            break
        else:
            print("Bot: Sorry, I don't understand that. please enter correct")
chatbot()




