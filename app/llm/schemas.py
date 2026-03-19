from pydantic import BaseModel 
from typing import List 

class LLMResponse(BaseModel):
    answer : str
    confidence : float 

    