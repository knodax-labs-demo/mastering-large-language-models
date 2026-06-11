import os
import logging
from openai import OpenAI
 
# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
 
# Read API key from environment variable
api_key = os.getenv("OPENAI_API_KEY")
 
if not api_key:
    raise ValueError(
        "OPENAI_API_KEY is not set. "
        "Please set it using: export OPENAI_API_KEY='your_api_key'"
    )
 
# Create OpenAI client
client = OpenAI(api_key=api_key)
 
# Store conversation history
messages = [
    {
        "role": "system",
        "content": """
        You are a helpful AI chatbot.
        Answer clearly, accurately, and in simple language.
        Provide examples when useful.
        """
    }
]
 
print("AI Chatbot is ready. Type 'exit' to quit.\n")
 
while True:
    user_input = input("You: ")
 
    if user_input.lower() == "exit":
        print("Bot: Goodbye!")
        break
 
    # Add user message to conversation history
    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )
 
    try:
        logging.info("Sending user request to LLM API")
 
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages
        )
 
        answer = response.choices[0].message.content
 
        # Add assistant response to conversation history
        messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )
 
        print("\nBot:", answer)
        print()
 
    except Exception as e:
        logging.error("API request failed")
        print("Bot: Sorry, an error occurred while processing your request.")
        print("Error:", e)
 

