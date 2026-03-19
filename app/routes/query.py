from fastapi import APIRouter
from app.services.rag_service import RAGService 
from app.routes.upload import rag 

router = APIRouter()




@router.post("/query")
def query_rag(payload:dict):
    user_query = payload.get("query")
    result = rag.query(user_query)
    return result
