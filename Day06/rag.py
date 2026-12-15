# Import required libraries
from openai import OpenAI
from dotenv import load_dotenv
import os
from retriever import load_documents
from test_embedding import create_embedding
from similarity import cosine_similarity

# Step1.
# When program starts, load all the documents once.
documents = load_documents()

# Step2.
# create embeddings for all the files and store them in a dictionary. 
# key = filename, value = embedding vector.
document_embeddings = {}

for filename, content in documents.items():
    document_embeddings[filename] = create_embedding(content)

# Load configuration
load_dotenv()

# Create AI client
client = OpenAI(
    base_url = os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY"),
)

# Send a question to the AI model
print("="*50)
print("Ask AI assistant")
print("="*50)

while True:
    user_input = input("\nYou :")
    if user_input.lower() == "quit":
        print("\n Bye! Thanks for using AI assistant.")
        break
    
    # create embedding for the user question.
    question_embedding = create_embedding(user_input)

    # Step3.
    # Calculate the cosine similarity score. 
    # Compare question embedding and each document embedding.
    best_score = -1
    best_document = None

    for filename, embedding in document_embeddings.items():
        score = cosine_similarity(question_embedding,embedding)
        if score > best_score:
            best_score = score
            best_document = filename

    # Step4.
    # Retrieve best document contents.
    context = documents[best_document] # Eg. machine_learning.txt was selected

    # Prepare prompt which will have user question as well as document data.
    prompt = f"""
    Answer the question using only the following information.

    Context: 
    {context}

    Question:
    {user_input}
    """

    # Step5.
    # Pass the context to AI model a best selected document as a input.
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role":"system",
                "content": "Answer only from the provided context."
            },
            {
                "role":"user",
                "content":prompt
            }
        ]
    )
    print("\nAI :", response.choices[0].message.content)

