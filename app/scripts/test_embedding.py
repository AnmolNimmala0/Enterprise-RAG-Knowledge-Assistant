from app.ingestion.pipeline import load_document
from app.embedding.embedder import embed_texts


chunks = load_document("docs/This is what AI engineers use to really stress test RAG systems..pdf")

embeddings = embed_texts([chunk.text for chunk in chunks])

print("Chunks:", len(chunks))
print("Embedding dimension:", len(embeddings[0]))