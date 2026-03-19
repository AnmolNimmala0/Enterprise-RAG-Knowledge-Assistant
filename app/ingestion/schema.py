from typing import Dict
from pydantic import BaseModel

class DocumentChunk(BaseModel):
    text : str
    metadata: dict