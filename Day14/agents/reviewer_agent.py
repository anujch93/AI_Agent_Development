import json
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
    Review the following python solution.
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
    
    Return only valid JSON

    Use exactly this format:
    -----------------------
    {{
        "status": "approved",
        "feedback": "The solution is correct."
    }}
    
    OR:

    {{
        "status": "needs_revision",
        "feedback": "Explain what needs to be changed."
    }}
    Use "approved" only when solution is acceptable.
    Use "needs_revision" when the solution requires a correction.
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
    result = (response.choices[0].message.content.strip())
    return json.loads(result)