import os
from openai import OpenAI
from dotenv import load_dotenv

# load environment
load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

def build_tool_descriptions(tools):
    descriptions = ""
    for tool in tools:
        descriptions += f"""
        Tool:
        {tool.name}
        Description:
        {tool.description}
        ------------------------
        """
    return descriptions

def planner(state, tools):
    tool_descriptions = build_tool_descriptions(tools)
    prompt = f"""
    You are a AI Planner.
    Your job is to select the next task and best tool to complete..

    User Request:
    {state["user_request"]}

    Tasks:
    {state["tasks"]}

    Completed Actions:
    {state["actions"]}

    Observations:
    {state["observations"]}

    Intermediate results:
    {state["results"]}

    Available Tools:
    {tool_descriptions}

    Rules:
    1. Select only ONE pending task.
    2. Select the best available tool for that task.
    3. Do not select a completed task.
    4. User previous observations and results.
    5. if an action failed, reconsider the plan.
    6. if all tasks are completed, return FINISH.
    7. Return exactly:
    TASK: <task>
    TOOL: <tool>
    8. Do not explain anything.
    Next Decision:
    """

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "system",
                "content": "Your are an AI planner"
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    return response.choices[0].message.content.strip()