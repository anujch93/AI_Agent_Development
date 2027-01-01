def create_state(task):
    return {
        "task":task,
        "research":"",
        "code":"",
        "review":"",
        "history":[], # Execution History
        "revision_count":0
    }