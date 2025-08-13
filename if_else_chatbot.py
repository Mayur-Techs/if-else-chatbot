# Rule-based chatbot using if-else
# Author: Mayur Nilesh Nikumbh
# Date: 13-Aug-2025

def chatbot():
    print("Hello! I’m ChatBot 🤖. Type 'bye' to exit.")
    
    while True:
        user_input = input("You: ").strip().lower()
        
        # Exit condition
        if user_input == "bye":
            print("ChatBot: Goodbye! Have a great day! 👋")
            break
        
        # Responses using if-elif-else
        if "hello" in user_input or "hi" in user_input:
            print("ChatBot: Hello there! How can I help you today?")
        elif "how are you" in user_input:
            print("ChatBot: I’m doing great, thanks for asking! How about you?")
        elif "your name" in user_input:
            print("ChatBot: I’m your friendly Python chatbot!")
        elif "time" in user_input:
            from datetime import datetime
            current_time = datetime.now().strftime("%H:%M:%S")
            print(f"ChatBot: The current time is {current_time}")
        elif "date" in user_input:
            from datetime import datetime
            current_date = datetime.now().strftime("%Y-%m-%d")
            print(f"ChatBot: Today's date is {current_date}")
        elif "help" in user_input:
            print("ChatBot: You can ask me about the time, date, or just say hello!")
        else:
            print("ChatBot: Sorry, I didn’t understand that. Could you rephrase?")
            

# Run chatbot
if __name__ == "__main__":
    chatbot()
    