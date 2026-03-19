from app.retrieval.retriever import Retriever
from app.vectorstore.faiss_store import FAISSStore
from app.ingestion.pipeline import load_document
from app.embedding.embedder import embed_texts
from app.llm.client import ask_llm


class RAGService:
    def __init__(self):
        self.vectorstore = None
        self.retriever = None
    
    def load_document(self,file_path):
        chunks = load_document(file_path)
        texts = [chunk.text for chunk in chunks]
        embeddings = embed_texts(texts)
        dimensions = len(embeddings[0])
        self.vectorstore = FAISSStore(dimensions)
        self.vectorstore.add_embeddings(embeddings,chunks)
        self.retriever = Retriever(self.vectorstore)

    def query(self,user_query):

        if not self.retriever:
            return {"error": "No document Uploaded yet"}
        
        retrieved_chunks = self.retriever.retrieve(user_query)

        context = "\n\n".join([chunk["text"] for chunk in retrieved_chunks])

        response = ask_llm(user_query,context)

        unique_sources = []
        seen = set()

        for chunk in retrieved_chunks:
            key = (chunk["source"], chunk["page"])

            if key not in seen:
                seen.add(key)
                unique_sources.append({
                    "source": chunk["source"],
                    "page": chunk["page"]
                })

        return {
            "answer": response.answer,
            "confidence": response.confidence,
            "sources": unique_sources
        }



