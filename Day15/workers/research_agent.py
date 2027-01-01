from llm import call_llm

# Agent 1
def research(task):
    prompt = f"""
    You are a Research agent.
    Your job is to research the following agent.
    Task:
    {task}
    
    Provide:
    1. Important concepts
    2. Key facts
    3. Relevant examples
    keep the response concise and useful for another AI agent.
    """
    response = call_llm(
        messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
    )
    return response