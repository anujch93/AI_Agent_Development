import numpy as np
from embedding import create_embedding

def cosine_similarity(
        vector1,
        vector2
):
    v1 = np.array(vector1)
    v2 = np.array(vector2)

    return np.dot(v1,v2)/(
        np.linalg.norm(v1)*
        np.linalg.norm(v2)
    )

"""
query - question asked by user.
chunks - documents which are created into chunks.
top_k - top 5 results
"""
def semantic_search(
        query,
        chunks,
        top_k=5
):
    query_embedding = create_embedding(query)
    results = [] # contain the list of documents after the score comparision with user query and each

    """
    compare the score of user query with each chunk from the chunks list.
    """
    for chunk in chunks:
        # Step 1: user query is compared with each chunk and score is calculated.
        score = cosine_similarity(query_embedding,chunks["embedding"])
        # Step 2: add chunk to the list with calculated semantic score.
        results.append({
            "text": chunk["text"],
            "source": chunk["source"],
            "chunk_id": chunk["chunk_id"],
            "semantic_score": score # 5th item is added to the chunk dictionary.
        })
    
    # Step 3: sort top 5 documnets with heighest semantic score.
    # sorting is done in "descending order".
    results.sort(
        key=lambda item: item["semantic_score"],
        reverse=True
    )
    return results[:top_k] # Top 5 documents will be returned

"""
How many query keywords are exactly matching with the chunks keywords.

Chunk size - 200 words
Query size - 50 words
Matching size - 10 words 

Keyword score = 10/50 
"""
def keyword_score(
        query,
        text
):
    query_words = set(
        # returns the unique keywords from a sentence.
        query.lower().split()
    )
    text_words = set(
        text.lower().split()
    )
    # if query is empty return 0.0
    if not query_words:
        return 0.0

    # Using set interscetion to find the common words from "query" and "text"
    # use "&" operator for "intersection" to find the common from 2 sets.
    matches = (query_words & text_words)
    
    # Calculating keyword Score 
    return len(matches)/len(query_words)

"""
combination of "semantic score" and "keyword search".
"""
def hybrid_search(
        query,
        chunks,
        top_k=5,
        semantic_weight=0.7,
        keyword_weight=0.3
):
    query_embedding = create_embedding(query)
    results = []

    for chunk in chunks:
        # 1. find semantic score
        semantic_score = cosine_similarity(
            query_embedding,
            chunk["embedding"]
        )
        # 2. find keyword score
        keyword_score = keyword_score(
            query,
            chunk["text"]
        )
        # 3. combine semantic and keyword score to get hybrid score
        combined_score= (
            semantic_score*semantic_weight +
            keyword_score*keyword_weight
        )
        # 4. adding "semantic_score", "keyword_score" and "combined_score" to the chunk dictionary.
        results.append({
            "text": chunk["text"],
            "source": chunk["source"],
            "chunk_id": chunk["chunk_id"],
            "semantic_score": semantic_score,
            "keyword_score": keyword_score,
            "combined_score": combined_score
        })

    # sorting list of chunks based on combined_score in descending order. 
    results.sort(
        key=lambda item: item["combined_score"],
        reverse=True
    )
    return results[:top_k] # returning top 5 chunks