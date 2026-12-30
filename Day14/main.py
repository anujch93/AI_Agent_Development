from agent_manager import run_manager

def main():
    print("="*50)
    print("Intelligent Multi-Agent AI System")
    print("="*50)

    task = input("\nEnter your task: ")

    state = run_manager(task)

    print("\n"+"="*50)
    print("RESEARCH")
    print("\n" + "="*50)
    print("="*50)
    print(state["research"])

    print("\n"+"="*50)
    print("CODE")
    print("\n" + "="*50)
    print("="*50)
    print(state["code"])

    print("\n"+"="*50)
    print("REVIEW")
    print("\n" + "="*50)
    print("="*50)
    print(state["review"])

if __name__ == "__main__":
    main()