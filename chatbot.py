from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()  # loads the .env file

client = OpenAI(
    base_url="https://models.inference.ai.azure.com",
    api_key=os.getenv("GITHUB_TOKEN")  # reads from .env
)

history = [
    {"role": "system", "content": "you are a study buddy."}
]

print("🤖 Chatbot ready! Type 'quit' to exit.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        print("Goodbye! 👋")
        break
    history.append({"role": "user", "content": user_input})
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=history,
        max_tokens=1024
    )
    reply = response.choices[0].message.content
    history.append({"role": "assistant", "content": reply})
    print(f"\nChatbot: {reply}\n")