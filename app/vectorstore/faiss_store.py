import faiss 
import numpy as np 

class FAISSStore:
    def __init__(self,dimensions):
        self.index = faiss.IndexFlatL2(dimensions)
        self.dimensions = dimensions
        self.metadata_store = []


    def add_embeddings(self,embeddings,chunks):
        vectors = np.array(embeddings).astype('float32')
        self.index.add(vectors)
        for chunk in chunks:
            self.metadata_store.append({
                "text": chunk.text,
                "source": chunk.metadata["source"],
                "page": chunk.metadata["page"],
                "chunk_id": chunk.metadata["chunk_id"]
            })
    
    def search(self,query_vector,top_k=3):
        query = np.array([query_vector]).astype('float32')
        ditances,indices = self.index.search(query,top_k)

        results = []

        for idx in indices[0]:
            results.append(self.metadata_store[idx])
        return results 
    
    