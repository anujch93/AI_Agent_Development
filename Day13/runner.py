from openai import OpenAI
from dotenv import load_dotenv
import os
import asyncio

from mcp_manager import(
    create_tool_registry,
    close_servers
)
from planner import planner
from executer import execute_action
from loop import run_agent_loop

servers = [
    "time_mcp_server/server.py",
    #"weather_mcp_server/server.py"
    "http://127.0.0.1:8000/mcp"
]

# Load environment
load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

def format_answer(state):
    prompt = f"""
    The user asked:
    {state["user_request"]}
    
    Action performed:
    {state["actions"]}

    Observations:
    {state["observations"]}

    Answer the user naturally.
    Do not mention internal planning.
    Do not mention state.
    Do not mention tools.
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
    return response.choices[0].message.content.strip()

async def main():
    clients, tool_registry = (
        await create_tool_registry(servers)
    )

    tools = [
        entry["tool"]
        for entry in tool_registry.values()
    ]

    print("\nAvailable Tools:")
    print("------------------")

    for tool in tools: 
        print(tool.name)

    user_request = input("\nUser : ")
    state = await run_agent_loop(
        user_request,
        planner,
        execute_action,
        format_answer,
        tools,
        tool_registry
    )

    print("\nFinal Answer:")
    print(state["final_answer"])
    await close_servers(clients)

if __name__ == "__main__":
    asyncio.run(main())