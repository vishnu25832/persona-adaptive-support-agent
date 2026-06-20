from src.rag_pipeline import ingest_document

ingest_document("data/api_troubleshooting.md")
ingest_document("data/billing_policy.txt")
ingest_document("data/password_reset_guide.txt")

print("All documents added.")