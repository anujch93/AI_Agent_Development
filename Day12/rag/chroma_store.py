import chromadb

client = chromadb.PersistentClient(
    path="./chroma_db"
) 

# collection is similar to table in traditional db.
collection = (
    client.get_or_create_collection(
        name="documents"
    )
)

"""
Store document chunks in chromaDB.
chunks has 4 keys (text,source, chunk_id, embedding)
"""
def add_chunks(chunks):
    documents = []
    embeddings = []
    ids = []
    metadatas = []
    for chunk in chunks:
        documents.append(chunk["text"])
        embeddings.append(chunk["embedding"])
        ids.append(
            f"{chunk["source"]}_"
            f"{chunk["chunk_id"]}"
        )
        metadatas.append({
            "source": chunk["source"],
            "chunk_id": chunk["chunk_id"]
        })

        # insert data into chroma db or update them if the same id already exist.
        collection.upsert(
            ids= ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas
        )

"""
First user query is converted into embedding, 
then embedding query is passed to search function to retrieve the most relevant chunks for a user's query.
"""
def search(
        query_embedding,
        top_k=5                                                                                                                                                                                                     
): 
    return collection.query(
        query_embeddings=[
            query_embedding
        ],
        n_results=top_k
    )
