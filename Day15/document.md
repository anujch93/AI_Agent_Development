# Prod app architecture
------------------

# Each layer will interact with lower layer.

            User
            |
            main.py
            |
            Input Validation
            |
            Agent Engine
            |
        -----------------
        |               |
        Manager         State
        |
        Planner
        |
    ------------------------------
    |              |             |
    Research     Coding      Reviewer
    |
    Tools
    |
    -----------------
    |       |       |
    MCP     Files   APIs


            LLM Layer
                |
        ------------------------
        |           |          |
        Retry   Timeout     Logging
                    |
                 Ollama