# Import required libraries
from openai import OpenAI
from dotenv import load_dotenv
import os
from tools import read_text_file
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

    text = user_input.lower()
    if text.startswith("summarize"):
        # Extract the filename after "Summarize"
        # if the user input is "summarize data/notes.txt", then filename will be "data/notes.txt"
        filename = user_input[10:].strip()  
        file_content = read_text_file("data/" + filename)
        # Create a prompt for the AI model to summarize the file content
        prompt = f"""
        Summarize the following document.

        Document:

        {file_content}
        """

        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=[
                {
                    "role": "system",
                    "content": "you are a helpful assistant."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )
        print(response.choices[0].message.content)
        continue

    if text.startswith("explain"):
        filename = user_input[8:].strip()
        file_content = read_text_file("data/" + filename)
        prompt = f"""
        Explain the following documents.

        Document:

        {file_content}
        """

        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=[
                {
                    "role": "system",
                    "content": "you are a helpful assistant."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )
        print(response.choices[0].message.content)
        continue

    if text.startswith("ask"):
        parts = user_input.split(maxsplit=2)
        #print(parts)
        filename = parts[1]
        question = parts[2]

        file_content = read_text_file("data/" + filename)

        prompt = f"""
        You are given a document.
        Answer the user question based on the document.
        If the answer is not present in the document, say "I coundn't find that info in document".

        Document:
        {file_content}
        Question:
        {question}
        """

        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=[
                {
                    "role": "system",
                    "content": "you are a helpful assistant."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )
        print(response.choices[0].message.content)
        continue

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