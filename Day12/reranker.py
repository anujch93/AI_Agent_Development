import os
from openai import OpenAI
from dotenv import load_dotenv


# load environment
load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

"""
Re-ranking decides which candidates are most relevant.
"""
def rerank(
        query,
        candidates,
        top_k=3
):
    scored = []

    for candidate in candidates:
        prompt = f"""
        You are a document relevance evaluater.

        User Query:
        {query}

        Document:
        {candidate["text"]}
        Give a relevance score from 0 to 100
        100 = directly answers the query
        0 = completely irrelevant
        Return only the number.
        """
        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0
        )

        score_text = (response.choices[0].message.content.strip())

        try:
            score = float(score_text)
        except ValueError:
            score = 0

        scored.append({
            **candidate,
            "rerank_score":score
        })

    scored.sort(
        key=lambda item: item["rerank_score"],
        reverse=True
    )
    return scored[:top_k]