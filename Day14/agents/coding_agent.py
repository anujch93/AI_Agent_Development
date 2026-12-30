from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

# Agent 2
"""
This function takes 2 arguments
1. take - original task
2. output of research agent
"""
def write_code(task, research, feedback=""):
    prompt=f"""
    You are a coding Agent.
    Write Python code based on the task and research.
    Task:
    {task}
    Reasearch:
    {research}
    Previous Reviewer Feedback:
    {feedback}

    If reviewer feedback is provided,
    correct the identified problems.
    
    Return:
    1. Short explanation
    2. Complete Python code
    """
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ]
    )
    return response.choices[0].message.content