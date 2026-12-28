"""
matching if chunk_id matches with retrieved chunk_id
"""
def evaluate_retrival(
        results,
        expected_chunk_id
):
    retrieved_ids = [results["chunk_id"]
                    for result in results
                    ]
    # returns true or false
    return (expected_chunk_id in retrieved_ids)