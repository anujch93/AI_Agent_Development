# Import required libraries
from openai import OpenAI
from dotenv import load_dotenv
import os

from tool_manager import execute_tool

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

# Choose the role of the AI assistant.
roles = {
    "1": "You are a friendly school teacher. explain concepts in simple terms and provide examples.",
    "2": "You are a AI teacher, explain concepts in simple terms and provide examples.",
    "3": "You are a tourist guide, provide information about places, history, and culture.",
    "4": "You are a Doctor. Provide medical advice and information about health conditions.",
}

print("\nChoose your Assistant:\n")

print("1. School Teacher")
print("2. AI Teacher")
print("3. Tourist Guide")
print("4. Doctor")

# Get the user's choice.
user_choice = input("\nEnter your choice [1-4]: ")

# Store the conversation history
msgs = [
    {
        "role": "system",
        "content": roles.get(user_choice, "You are a helpful assistant.")
    }
]

while True:
    user_input = input("\nYou :")
    # Save the user's message

    tool_result = execute_tool(user_input)
    if tool_result:
        print("\nAI:", tool_result)
        continue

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