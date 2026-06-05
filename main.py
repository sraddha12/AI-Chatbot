import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import requests
import random


nltk.download('punkt')
nltk.download('stopwords')


API_URL = "https://api.quotable.io/random"

def preprocess_text(text):

    
    text = text.lower()

    
    tokens = word_tokenize(text)

   
    stop_words = set(stopwords.words('english'))

    filtered_tokens = []

    for word in tokens:
        if word.isalnum() and word not in stop_words:
            filtered_tokens.append(word)

    return filtered_tokens



def get_dynamic_response():

    try:
        response = requests.get(API_URL)

        if response.status_code == 200:
            data = response.json()
            return data['content']

        else:
            return "Sorry, I couldn't fetch a response right now."

    except:
        return "Network error occurred."



def chatbot_response(user_input):

    processed_input = preprocess_text(user_input)

    greetings = ["hello", "hi", "hey"]
    asking_name = ["name"]
    asking_help = ["help"]
    asking_quote = ["quote", "motivate", "motivation"]


    for word in processed_input:
        if word in greetings:
            return random.choice([
                "Hello! How can I assist you today?",
                "Hi there! Nice to meet you.",
                "Hey! What can I help you with?"
            ])

  
    for word in processed_input:
        if word in asking_name:
            return "I am an AI-powered chatbot built using Python and NLP."

    
    for word in processed_input:
        if word in asking_help:
            return (
                "I can respond to greetings, answer basic queries, "
                "and generate dynamic motivational quotes."
            )

    
    for word in processed_input:
        if word in asking_quote:
            return get_dynamic_response()

    
    return get_dynamic_response()



def run_chatbot():

    print("===================================")
    print("      AI POWERED CHATBOT")
    print("===================================")
    print("Type 'exit' to stop the chatbot.\n")

    while True:

        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Bot: Goodbye! Have a great day.")
            break

        response = chatbot_response(user_input)

        print("Bot:", response)
        print()


run_chatbot()