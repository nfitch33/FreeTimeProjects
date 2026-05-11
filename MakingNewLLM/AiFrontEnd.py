# this will be the front end of the Ai, output and input information
print ("Hello World")

# Import necessary libraries
from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

# Create a new chatbot instance
chatbot = ChatBot(
    'SimpleAI',  # Name of the bot
    storage_adapter='chatterbot.storage.SQLStorageAdapter',  # Store the chatbot's memory in a SQL database
    logic_adapters=[
        'chatterbot.logic.BestMatch',  # Adapter to select the best matching response
        'chatterbot.logic.MathematicalEvaluation'  # Adapter to perform math-related queries
    ],
    database_uri='sqlite:///database.db'  # Use an SQLite database for storing conversation history
)

# Create and set up a trainer for the chatbot
trainer = ChatterBotCorpusTrainer(chatbot)

# Train the chatbot on the English language corpus (it will learn basic conversation)
trainer.train('chatterbot.corpus.english')

# Function for chatting with the bot
def chat():
    print("Hello! I'm SimpleAI Bot. Type 'exit' to end the conversation.")
    
    while True:
        try:
            # Get input from the user
            user_input = input("You: ")
            
            if user_input.lower() == 'exit':
                print("Goodbye!")
                break
            
            # Get a response from the chatbot
            bot_response = chatbot.get_response(user_input)
            print(f"SimpleAI Bot: {bot_response}")
        
        except (KeyboardInterrupt, EOFError, SystemExit):
            break

# Start the chat function
if __name__ == "__main__":
    chat()