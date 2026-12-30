from agent_manager import run_manager

def main():
    print("="*50)
    print("Multi-Agent AI System")
    print("="*50)
    task = input("\nEnter your task: ")
    result = run_manager(task)
    print("\n"+"="*50)

if __name__ == "__main__":
    main()