from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


client = Groq(api_key=GROQ_API_KEY)
while True:
    query = input("You: ")

    if query.lower() == "exit":
        print("Chat ended.")
        break
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": "You are a helpful AI assistant."
            },
            {
                "role": "user",
                "content": query
            }
        ],
        model="llama-3.1-8b-instant"
    )
    print("AI:", chat_completion.choices[0].message.content)