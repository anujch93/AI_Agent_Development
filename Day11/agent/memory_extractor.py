import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

# Not every conversation should become a permanent memory.
# A memory extractor can identify information that may be userful in future conversations.
def extract_memory(
        user_message,
        assistant_message
):
    prompt = f"""
    You are a memory extractor system.

    Read the conversation below and determine whether
    it contains useful long-term information about the user.

    User:
    {user_message}
    Assistant:
    {assistant_message}
    Store the information only if it will be useful in future conversations.

    Useful information includes:
    - preferences
    - interests 
    - goals
    - skills
    - projects
    - important user facts

    Do Not Store:
    - temporary questions
    - current time
    - random calculations 
    - one-time requests
    - tool results
    - casual conversation

    If useful information exists,
    return ONLY the fact that should be remembered.

    If there is nothing useful to remember,
    return: NONE
    """
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "system",
                "content": (
                    "You extract useful long-term memories."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    return response.choices[0].message.content.strip()