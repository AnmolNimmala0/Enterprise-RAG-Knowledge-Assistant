from app.ingestion.pipeline import load_document
from app.embedding.embedder import embed_texts
from app.vectorstore.faiss_store import FAISSStore
from app.retrieval.retriever import Retriever


chunks = load_document("docs/This is what AI engineers use to really stress test RAG systems..pdf")

texts = [chunk.text for chunk in chunks]
metadata = [chunk.metadata for chunk in chunks]

embeddings = embed_texts(texts)

dimension = len(embeddings[0])

vectorstore = FAISSStore(dimension)

vectorstore.add_embeddings(embeddings, chunks)

retriever = Retriever(vectorstore)

query = "How do we evaluate RAG systems?"

results = retriever.retrieve(query)

print("Query:", query)
print("Retrieved chunks:", results)