from memory import(
    create_database,
    save_memory,
    search_semantic_memories
)

create_database()

save_memory(
    "My name is Anuj.",
    "Nice to meet you, Anuj."
)

save_memory(
    "I am learning AI agent.",
    "MCP allows AI applications to use tools."
)

results = search_semantic_memories(
    "What is my name"
)

print("\nRelevant memories")
print("-----------------")

for result in results:
    print("\n Score:",result["score"])
    print("\n User:",result["user_message"])
    print("\n Assistant:",result["assistant_message"])