from chunker import create_chunks
from embedding import(
    embed_chunks,
    create_embedding
)

from rag.chroma_store import(
    add_chunks,
    search as chroma_search
)

from retriever import keyword_score
from reranker import rerank

"""
This function builds the RAG knowledge base for a document.
It receives, 
text: The actual document content.
source: The name or identifier of the document.
"""
def build_rag(
        text,
        source
):
    # Step1: create chunk
    chunks = create_chunks(
        text,
        source=source,
        chunk_size=200,
        overlap=50
    )

    # Step2: embed chunk
    embedded_chunks = embed_chunks(chunks)

    # Step3: The embedded chunks are now added to chromaDB
    add_chunks(embedded_chunks)
    return embedded_chunks

"""
Retrive the chunks from chromaDB, which chunks are most relevant to the query.
"""
def retrieve(
        query,
        top_k=5
):
    query_embedding = create_embedding(query)

    semantic_results = chroma_search(
        query_embedding,
        top_k=top_k
    )
    # store those top 5 chunks which are matching with the query.
    candidates = []

    """
        1. ChromaDB returns the retrieved documents.
        2. The [0] will return the result of first query we asked from the chromaDB.
        3. ChromaDB can handle multiple queries at once so result of each queries stored in nested list
    """
    documents = (
        semantic_results["documents"][0]
    )

    metadatas = (
        semantic_results["metadatas"][0]
    )
    """
    ChromaDB also returns a distance value. 
    distance means how far each chunk is from the query in the vector space.
    """
    distances = (
        semantic_results["distances"][0]
    )

    # extract the text, metadata, distance and semantic_score from each chunk.
    for i in range(len(documents)):
        text = documents[i]
        metadata = metadatas[i]
        distance = distances[i]

        """
        - if distance is 0 (i.e, less) the semantic score is higher. 
        - Means query is exactly matching with retrieved chunk. 
        """
        semantic_score = 1 / (1 + distance)
        keyword_score_val = keyword_score(query,text)

        # Combined score/hybrid search score
        combined_score = 0.7*semantic_score + 0.3*keyword_score_val

        """
        Each chunk stores 6 data.
        """
        candidates.append(
            {
                "text": text,
                "source": metadata["source"],
                "chunk_id": metadata["chunk_id"],
                "semantic_score": semantic_score,
                "keyword_score": keyword_score,
                "combined_score": combined_score
            }
        )

    # Sort candidates in reverse orderd. so that top score chunk will be first.  
    candidates.sort(
        key=lambda item: item["combined_score"],
        reverse=True
    )

    candidates = candidates[:top_k]

    print("\nRetrieved Sources Candidates:")
    for candidate in candidates:
        print(
            f"_ "
            f"{candidate["source"]}"
            f"(chunk "
            f"{candidate["chunk_id"]})"
        )

    return rerank(
        query,
        candidates,
        top_k=3
    )
