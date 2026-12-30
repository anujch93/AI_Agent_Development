# Flow of Multi-Agent System:
-----------------------------

# Manager selects the next agent to perform task.

        Agent Manager (Maintainng the state of agents)
            |
        Workers/Agents
            |
-------------------------
|       |       |       |
Agent1 Agent2 Agent3  Agent4
        |
        Planner
        |
        Tool
        |
        State (maintaining state of individual agent)