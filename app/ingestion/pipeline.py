from app.ingestion.chunker import chunk_text
from app.ingestion.cleaner import clean_text
from app.ingestion.loader import load_pdf 
import os 


def load_document(file_path:str):

    pages = load_pdf(file_path)

    for page in pages:
        page["text"] = clean_text(page["text"])

    source = os.path.basename(file_path)

    chunks = chunk_text(pages, source)


    return chunks
