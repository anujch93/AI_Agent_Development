from openai import OpenAI
from dotenv import load_dotenv
import os
from agents.research_agent import research
from agents.coding_agent import write_code
from agents.reviewer_agent import review
from state import create_state

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

"""
This function helps choosing the next agent to run.
"""
def choose_worker(state):
    prompt = f"""
    You are the Agent Manager.
    Your job is to decide which worker should execute NEXT based on current state.

    Do not perform the task yourself.
    Do not explain your reasoning.
    Do not generate code.
    Do not gererate research.
    Do not review anything.

    Original Task:
    {state["task"]}

    Current State:
    ==============
    Research: 
    {state["research"]}

    Code:
    {state["code"]}

    Review:
    {state["review"]}

    Execution History:
    {state["history"]}

    -----------------
    Available workers:
    -----------------
    research
    coding
    review
    finish

    --------------
    Decision Rules:
    ---------------
    Follow these rules exactly and in this order:
    1. Choose research if research is needed and has not been completed.
    2. Choose coding when research is available but code is not available.
    3. Choose review when code is available but review is not available.
    4. Choose finish when research, code, and review are complete.

    -------------
    Output format:
    -------------
    Return ONLY one of these words.
    research
    coding
    review
    finish

    Do not return:
    - explanations
    - sentences
    - markdown
    - backticks
    - punctuation
    - additional words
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
    return response.choices[0].message.content.strip().lower()

"""
This function will take task as argument and checks which to choose for task.
Output will have state of all the agents.
"""
def manager_loop(task):
    state = create_state(task)
    while True:
        worker = choose_worker(state)
        print(
            f"\nManager selected: {worker}"
        )
        if worker == "research":
            state["research"] = research(
                state["task"]
            )
            # keep appending the completed task in history.
            state["history"].append(
                "research"
            )
        elif worker == "coding":
            state["code"] = write_code(
                state["task"],
                state["research"]
            )
            state["history"].append(
                "coding"
            )
        elif worker == "review":
            state["review"] = review(
                state["task"],
                state["code"]
            )
            state["history"].append(
                "review"
            )
        elif worker == "finish":
            break
        else:
            raise ValueError(
                f"Unknown worker:{worker}"
            )
    return state


def run_manager(task):
    print("\nManager -> Research Agent")
    research_result = research(task)

    print("\nManager -> Coding Agent")
    code_result = write_code(task,research_result)

    print("\nManager -> Reviewer Agent")
    review_result = review(task,code_result)

    return {
        "research": research_result,
        "code": code_result,
        "review": review_result
    }