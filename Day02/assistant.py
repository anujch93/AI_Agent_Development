# Import required libraries
from openai import OpenAI
from dotenv import load_dotenv
import os

# Load configuration
load_dotenv()

# Create AI client
client = OpenAI(
    base_url = os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY"),
)

# print welcome message
print("="*50)
print("Ask AI assistant")
print("="*50)

# Store the conversation history
msgs = []

while True:
    user_input = input("\nYou :")
    # Save the user's message
    msgs.append(
        {
            "role": "user",
            "content": user_input
        }
    )
    if user_input.lower() == "quit":
        print("\n Bye! Thanks for using AI assistant.")
        break

    # Send the conversation history to the AI model
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages = msgs
    )

    ai_reply = response.choices[0].message.content
    print("\nAI :", ai_reply)

    # save the AI's reply to the conversation history
    msgs.append(
        {
            "role": "assistant",
            "content": ai_reply
        }
    )

    # temp logs for debugging, remove later
    print("\nConversation history:")
    for msg in msgs:
        print(f"{msg['role'].title()}: {msg['content']}") 
        # f stands for formatted string literals
        # title will convert the first letter of the role to uppercase
    print("================================")