from app.embedding.embedder import embed_texts

class Retriever:
    def __init__(self, vectorstore):
        self.vectorstore = vectorstore 

    def retrieve(self, query, top_k=5):

        query_embedding = embed_texts([query])[0]
        results = self.vectorstore.search(query_embedding, top_k)

        unique_results = []
        seen = set()

        for r in results:
            key = (r["source"], r["page"], r["chunk_id"])

            if key not in seen:
                seen.add(key)
                unique_results.append(r)

        return unique_results