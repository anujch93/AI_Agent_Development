from agents.research_agent import research
from agents.coding_agent import write_code
from agents.reviewer_agent import review

def run_manager(task):
    print("\n Manager -> Research Agent")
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
