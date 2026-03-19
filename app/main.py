from fastapi import FastAPI 
from contextlib import asynccontextmanager

app = FastAPI()

from app.routes.health import router as health_routher 
from app.config import settings 
from app.logger import get_logger
from app.routes.test_llm import router as test_router
from app.routes.query import router as query_router
from app.routes.upload import router as upload_router
from fastapi.middleware.cors import CORSMiddleware

logger = get_logger(__name__)

app = FastAPI(title=settings.APP_NAME,
              description="Agentic RAG Knowledge Assistant",
              version = "1.0"
              )

app.include_router(health_routher)
app.include_router(test_router)
app.include_router(query_router)
app.include_router(upload_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for now (dev only)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting Agentic RAG API")
    
    yield
    
    logger.info("Shutting down Agentic RAG API")
