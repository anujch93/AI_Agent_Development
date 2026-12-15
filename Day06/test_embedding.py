from openai import OpenAI
from similarity import cosine_similarity

client = OpenAI(
    base_url = "http://localhost:11434/v1",
    api_key = "ollama"
)

text1 = "Python is a programming language."
text2 = "Python is used for software development."
text3 = "Pizza is delicious."

response1 = client.embeddings.create(
    model = "nomic-embed-text",
    input = text1
)

response2 = client.embeddings.create(
    model = "nomic-embed-text",
    input = text3
)

embedding1 = response1.data[0].embedding
embedding2 = response2.data[0].embedding

print(type(embedding1))
print(type(embedding2))

print(len(embedding1))
print(len(embedding2))

# Print the cosine similarity between the two embeddings
similarity = cosine_similarity(embedding1, embedding2)
print("Score:", similarity)

# Create embeddings for new text
def create_embedding(content):
    embedding1 = client.embeddings.create(
        model = "nomic-embed-text",
        input = content
    ).data[0].embedding
    return embedding1