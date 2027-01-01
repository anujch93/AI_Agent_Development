from llm import call_llm
from validation import validate_task
from logger import logger

from workers.research_agent import research
from workers.coding_agent import write_code
from workers.reviewer_agent import review
from agent.state import create_state

from config import MAX_REVISIONS

"""
This function helps choosing the next agent to run.
"""
def choose_worker(state):
    prompt = f"""
    You are the Agent Manager.
    Your job is to decide which worker should execute NEXT based on current state.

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
    {MAX_REVISIONS}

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
    1. If Research is empty, choose research.
    2. If Research exists and Code is empty, choose coding.
    3. If a Review exists with status "needs_revision" and the Revision count is below the maximum, choose coding.
    4. If code exists and there is no review, choose review.
    5. If the previous review requested revision and new code has been generated, choose review again.
    6. If the latest review status is "approved", choose finish.
    7. If the maximum revision count has been reached, choose finish.
    
    Return ONLY one word:
    --------------------
    research
    coding
    review
    finish
    
    Do not return:
    ---------------
    - explanations
    - sentences
    - markdown
    - backticks
    - punctuation
    - additional words
    """
    response = call_llm(
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    return response.strip().lower()

"""
This function will take task as argument and checks which to choose for task.
Output will have state of all the agents.
"""
def run_manager(task):
    task = validate_task(task)
    state = create_state(task)

    logger.info(
        f"Starting manager for task: {task}"
    )

    while True:
        worker = choose_worker(state)
        logger.info(
            f"\nManager selected: {worker}"
        )

        if worker == "research":
            state["research"] = research(
                state["task"]
            )
            # keep appending the completed task in history.
            state["history"].append("research")

        elif worker == "coding":
            if (state["review"] and state["revision_count"] >= MAX_REVISIONS):
                logger.warning(f"Maximum steps reached: {MAX_REVISIONS}")
                break

            feedback = ""
            if state["review"]:
                feedback = state["review"].get("feedback", "")
                
            state["revision_count"] += 1

            state["code"] = write_code(
                state["task"],
                state["research"],
                feedback
            )
            state["review"] = ""
            state["history"].append("coding")

        elif worker == "review":
            state["review"] = review(
                state["task"],
                state["code"]
            )
            state["history"].append("review")

        elif worker == "finish":
            logger.info(
                f"Manager finished the workflow."
            )
            break
        
        else:
            raise ValueError(
                f"Unknown worker: {worker}"
            )
    return state
