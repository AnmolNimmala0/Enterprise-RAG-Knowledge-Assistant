from app.ingestion.schema import DocumentChunk 

def chunk_text(pages,source,chunk_size = 100 , chunk_overlap = 20):

    chunks = []

    chunk_id = 0 

    for page in pages: 

        text = page["text"]
        words = text.split()
        
    start = 0

    while start < len(words):
        end = start + chunk_size

        chunk_words = words[start:end]
        chunk_text = " ".join(chunk_words)

        chunks.append(
                DocumentChunk(
                    text=chunk_text,
                    metadata={
                        "source": source,
                        "page": page["page"],
                        "chunk_id": chunk_id
                    }
                )
            )

        chunk_id += 1

        start += chunk_size - chunk_overlap


    return chunks 