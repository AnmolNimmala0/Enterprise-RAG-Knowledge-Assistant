from app.ingestion.pipeline import load_document

chunks = load_document("docs/This is what AI engineers use to really stress test RAG systems..pdf")

print("Total chunks:", len(chunks))
for chunk in chunks[:5]:
    print(chunk)