from state import(
    create_state,
    add_action,
    record_observation,
    next_step,
    can_continue,
    finish
)

# function name is being passed as an argument.
async def run_agent_loop(
        user_request,
        planner,
        execute_action,
        format_answer,
        tools,
        tool_registry
):
    state = create_state(user_request)

    # While can_continue: This is the heart of our agent
    while can_continue(state):
        # Planner decides what to do next.
        action = planner(state, tools)
        print("planner selcted:",action)
        if action["tool"] == "FINISH":
            answer = format_answer(state)
            finish(state, answer)
            break
        
        # We execute that action.
        observation = await execute_action(
            action,
            state,
            tool_registry
        )
        
        # We add that action in state.
        add_action(
            state,
            action
        )

        # We remember what happened.
        record_observation(
            state,
            action,
            observation
        )

        # we move to the iteration
        next_step(state)
    return state
