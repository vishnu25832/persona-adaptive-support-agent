from rag_pipeline import get_embedding

embedding = get_embedding(
    "How do I reset my password?"
)

print(len(embedding))