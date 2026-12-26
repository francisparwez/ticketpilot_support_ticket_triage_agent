import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Retrieve the Groq API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found!")

# Connect Python to Groq
client = Groq(api_key=api_key)

# Send our first message
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages = [
        {
            "role": "system",
            "content": (
                "You are TicketPilot, a helpful customer "
                "support assistant. Keep your answers "
                "clear, polite and concise."
            )
        },
        {
            "role": "user",
            "content": "My order ORD-1001 has not arrived. Can you help?"
        }
    ]
)

# Display the response
print(response.choices[0].message.content)