from src.rag_pipeline import retrieve

results = retrieve(
    "How do I reset my password?"
)

print(results)