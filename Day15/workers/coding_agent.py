from llm import call_llm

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
    response = call_llm(
        messages=[
                    {
                        "role":"user",
                        "content":prompt
                    }
                ]
    )
    return response