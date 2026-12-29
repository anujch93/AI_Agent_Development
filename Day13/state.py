def create_state(user_request, max_steps=5):
    return {
        "user_request": user_request,
        "current_step": 0,
        "max_steps": max_steps,
        "actions": [], # List of action already executed
        "observations": [], #result of action
        "finished": False,
        "final_answer": ""
    }

# kepping track of previous actions help the planner to avoid repeating same task.
def add_action(state, action):
    state["actions"].append(action)

# whenever any task is executed we will get the result. that is observation.
def record_observation(state, action, observation):
    state["observations"].append(
        {
            "step":state["current_step"],
            "action": action,
            "observation": observation
        }
    )

def next_step(state):
    state["current_step"] += 1

def can_continue(state):
    return (
        not state["finished"] 
        and state["current_step"] < state["max_steps"]
    )

# stores final answer and marks execution as finished.
def finish(state, answer):
    state["final_answer"] = answer
    state["finished"] = True
