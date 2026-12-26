from agent.memory_extractor import extract_memory

memory = extract_memory(
    "what is the current time?",
    "current time is 26th december, 2026, 7:30 PM"
)

print("Extracted Memory1:")
print(memory)

memory2 = extract_memory(
    "I'm anuj, I'm learning Agentic AI",
    "Hi Anuj, Agentic AI is useful thing to learn. Do you want my help?"
)
print("Extracted Memory2:")
print(memory2)