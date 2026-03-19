from fastapi import APIRouter, File , UploadFile 
import shutil 
import os 
from app.services.rag_service import RAGService 

router = APIRouter()

rag = RAGService()

UPLOAD_DIR = "docs"
os.makedirs(UPLOAD_DIR,exist_ok=True)

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    rag.load_document(file_path)

    return {"message": "File uploaded and processed"}