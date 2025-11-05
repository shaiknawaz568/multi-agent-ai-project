from dotenv import load_dotenv
import os
from groq import Groq

# Load environment variables
load_dotenv()

client = Groq(api_key=os.getenv("OPENAI_API_KEY"))

print("🤖 Groq AI Agent is ready!")

question = input("Ask me anything: ")

response = client.chat.completions.create(
    model="llama-3.1-8b-instant",   # ✅ Updated model name
    messages=[
        {"role": "system", "content": "You are a helpful AI assistant."},
        {"role": "user", "content": question}
    ]
)

print("\n🧠 AI says:", response.choices[0].message.content)
