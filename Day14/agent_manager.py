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

MAX_REVISION = 3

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

    Revision Count:
    {state["revision_count"]}

    Maximum Revisions:
    {MAX_REVISION}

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
    2. Choose coding when research is available and code is not available.
    3. If review.status is "needs_revision", choose coding so the code can be revised.
    4. If code exists and there is no review, choose review.
    5. If the previous review requested revision and new code has been generated, choose review again.
    6. If the latest review status is "approved", choose finish.
    7. If the maximum revision count has been reached, choose finish.
    
    Return ONLY one word:
    Output format:
    -------------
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
    return (response.choices[0].message.content.strip().lower())

"""
This function will take task as argument and checks which to choose for task.
Output will have state of all the agents.
"""
def run_manager(task):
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
            if (state["review"] and state["revision_count"] >= MAX_REVISION):
                print("Maximum revision reached.")
                break

            feedback = ""
            if state["review"]:
                feedback = state["review"].get(
                    "feedback"
                )
            state["revision_count"] += 1

            state["code"] = write_code(
                state["task"],
                state["research"],
                feedback
            )
            state["review"] = ""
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
