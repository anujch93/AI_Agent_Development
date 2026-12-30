from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

# Agent 3
"""
This func take 2 args.
1. task - original task
2. code - output of coding agent
"""
def review(task, code):
    prompt = f"""
    You are a code Reviewer agent.
    Review the following solution.
    Task:
    {task}
    Solution:
    {code}
    
    Check:
    1. Correctness
    2. Python syntax
    3. Logic
    4. Missing issues
    5. Possible improvements
    Return a concise review.
    """
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    return response.choices[0].message.content