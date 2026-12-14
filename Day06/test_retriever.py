from retriever import load_documents, retrieve

documents = load_documents()

for name, text in documents.items():
    print(name) # file name
    print(text) # content
    print("-"*40)

print("\nTesting the retriever function *****\n")
filename, content = retrieve("coding language")
print(filename)
print()
# print(content)
