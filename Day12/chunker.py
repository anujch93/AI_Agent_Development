"""
text - the text which has to be devided into chunks.
source - name of the file/document whose text will be divided.
chunk_size - each chunks will be of 200 words
overalp - 50 words will keep on overlapping.
"""
def create_chunks(
    text,
    source,
    chunk_size=200,
    overlap=50
):
    words = text.split() # list of words.
    chunks = []
    start = 0
    chunk_id = 0 # define each chunk with chunk identifier.

    # In each iteration, we will create a chunk and tore in the list.
    while start < len(words):
        end = start + chunk_size
        # Step 1: Creating chunk one by one
        chunk_text = "".join(
            words[start:end]
        )
        # Step 2: Storing each chunk in list/array
        """
        each chunk will have 3 informations.
        1. text
        2. source 
        3. chunk_id
        """
        chunks.append({
            "text": chunk_text,
            "source": source,
            "chunk_id": chunk_id
        })
        chunk_id += 1 # chunk_id will be created incremental order.
        start += chunk_size - overlap

    return chunks

