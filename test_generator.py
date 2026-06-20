from src.generator import generate_response
from src.rag_pipeline import retrieve

query = "How do I reset my password?"

context = retrieve(query)

response = generate_response(
    query=query,
    persona="Frustrated User",
    context=context
)

print(response)