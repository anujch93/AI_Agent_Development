def create_state(user_request, max_steps=5):
    return {
        "user_request": user_request,
        "tasks": [], # tasks list
        "current_task": None, # which task currently running
        "results": [],
        "current_step": 0,
        "max_steps": max_steps,
        "actions": [], # List of action already executed
        "observations": [], #result of action
        "memories": [],
        "finished": False,
        "final_answer": ""
    }

# add memory
def add_memory(state, memory):
    state["memories"].append(memory)

# store the task with status, initially status is pending.
def add_task(state, task):
    state["tasks"].append({
        "task": task,
        "status": "pending"
    })

# Change the status of completed task.
# Whenever a task is completed we will run this function to update its status as "completed"
def complete_task(state, task):
    # Normalize the task received from the planner.
    # This makes the comparision tolerant of:
    # "Generate password"
    # "generate password"
    # "generate_password"

    normalize_task = (task.strip().lower().replace("_"," "))

    for item in state["tasks"]:
        normalized_existing_task = (item["task"].strip().lower().replace("_"," "))

        if normalized_existing_task == normalize_task:
            item["status"] = "completed"
            return True
    return False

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

def add_result(state, result):
    state["results"].append(result)

# Returns the pending task list.
def get_pending_tasks(state):
    return [
        item["task"] # 2. append, task with status "pending" 
        for item in state["tasks"]
        if item["status"] == "pending" # 1. this will execute 
    ]

# Returns Bool value, if all tasks are completed or not.
def all_tasks_completed(state):
    if not state["tasks"]:
        return False
    return all(
        item["status"] == "completed" # 2. execute second
        for item in state["tasks"] # 1. execute first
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
