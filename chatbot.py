from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize Gemini client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Conversation history
chat_history = []

# System instructions
system_instruction = """
You are a helpful AI assistant.

- Answer in simple English.
- Explain concepts with practical examples.
- Keep answers beginner-friendly.
"""

# Chatbot loop
while True:

    try:
        user_input = input("\nYou: ").strip()

        # Exit condition
        if user_input.lower() in ["exit", "quit"]:
            print("Bot: Goodbye!")
            break

        if not user_input:
            continue

        # Add user message
        chat_history.append({
            "role": "user",
            "parts": [{"text": user_input}]
        })

        # Generate streaming response
        response = client.models.generate_content_stream(
            model="gemini-3.5-flash-lite",
            config={
                "system_instruction": system_instruction
            },
            contents=chat_history
        )

        bot_response = ""

        print("Bot: ", end="")

        # Display response chunks
        for chunk in response:

            if chunk.text:
                print(chunk.text, end="", flush=True)
                bot_response += chunk.text

        print()

        # Store AI response
        if bot_response:
            chat_history.append({
                "role": "model",
                "parts": [{"text": bot_response}]
            })

    except Exception as e:
        print("\nError occurred:", e)