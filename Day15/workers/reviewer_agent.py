from llm import call_llm
import json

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
    response = call_llm(
        messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
    )
    result = response.strip()
    return json.loads(result)