from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

MODEL = "nomic-embed-text"

"""
Create embedding of texts.
"""
def create_embedding(text):
    response = client.embeddings.create(
        model=MODEL,
        input=text
    )
    return response.data[0].embedding

"""
Create embedding of chunks.
Initially each chunk have 3 info (text, source, chunk_id).
"""
def embed_chunks(chunks):
    """
    embedded_chunks is list of chunks with 4th item as embeded text.
    """
    embedded_chunks = [] 
    # Converting each chunk's text into embedding.
    # Storing embedding, to chunk dictionary.
    for chunk in chunks:
        embedding = create_embedding(
            chunk["text"]
        )
        embedded_chunks.append(
            {
                "text": chunk["text"],
                "source": chunk["source"],
                "chunk_id": chunk["chunk_id"],
                "embedding": embedding # Adding embedding of text in chunk dictionary.
            }
        )
    return embedded_chunks