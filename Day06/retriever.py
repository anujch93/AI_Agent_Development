from pathlib import Path

# load all the text files from the knowledge folder.
def load_documents():
    documents = {}
    folder = Path("knowledge")
    for file in folder.glob("*.txt"):
        documents[file.name] = file.read_text(
            encoding ="utf-8"
        )
    return documents

# retrieve the document based on the question
def retrieve(question):
    documents = load_documents()
    question = question.lower()
    for filename, content in documents.items():
        if question in content.lower():
            return filename, content
    return None, None

