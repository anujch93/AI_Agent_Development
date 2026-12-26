# Step1: Build the Task Decomposer
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

def decompose_task(user_request):
    prompt = f"""
    You are an AI task planner. 
    Break the user's request into smaller tasks.

    Rule:
    1. Create only the tasks necessary to complete the request.
    2. Put the tasks in the correct execution order.
    3. Each task should be a short action.
    4. Return one taks per line.
    5. Do not number the tasks.
    6. Do not explain anything.

    CRITICAL RULE:
    Return NO tasks (or "NONE") if the user request belongs to any of the following categories.
        1. Greetings or casual conversation (e.g., "hi",
        "hello", "how are you?")
        2. Introductions or personal details (e.g., "my name is anuj", "I live in Bangalore")
        3. Memory questions about past interactions (e.g., "what is my name?", "what did we discuss earlier?")
        4. General knowledge/Q&A questions that can be answer directly without tools (e.g., "what is machine learning?", "explain gravity")

    User Request:
    {user_request}
    """

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": "You are an AI task planner."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    result = response.choices[0].message.content.strip()

    tasks = [] # Empty list to store the tasks.

    for line in result.splitlines():
        line  = line.strip()
        if line:
            tasks.append(line)

    return tasks
