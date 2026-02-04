def chatbot():
    print("Hello!")

    while True:
        try:
            user_input = input("You: ")
            number = int(user_input)  # Convert input to an integer
            if number == 3:
                print("Bot: GO DALE!")
            else:
                print("Bot:", number)
        except ValueError:
            print("Bot: Say HEY! to you mom for me.")

        if user_input.lower() == "goodbye":
            print("Bot: Goodbye!")
            break

if __name__ == "__main__":
    chatbot()  # Call the chatbot function when the script is run