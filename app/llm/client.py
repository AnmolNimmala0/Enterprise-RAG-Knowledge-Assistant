import ollama 
from app.llm.schemas import LLMResponse 
from app.llm.prompts import SYSTEM_PROMPT
import torch
import re 
import json 
#load the model 



def ask_llm(question:str , context:str) -> LLMResponse:

    prompt = f"""
        You are a strict AI assistant for a Retrieval-Augmented Generation (RAG) system.

        Rules:
        1. Answer ONLY using the provided context
        2. If the answer is not in the context, say: "I don't know"
        3. Do NOT make up information
        4. Do NOT generate sources
        5. Return ONLY valid JSON (no extra text)

        Output format:
        {{
        "answer": "...",
        "confidence": 0.0
        }}

Context:
{context}

Question:
{question}

"""
    
    response = ollama.chat(
        model = "phi3",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    text_output = response["message"]["content"]

    # Extract JSON from the model output
    json_match = re.search(r"\{.*\}", text_output, re.DOTALL)

    if not json_match:
        raise ValueError("Model did not return JSON")

    json_str = json_match.group()

    data = json.loads(json_str)

    # Validate using Pydantic schema
    return LLMResponse(**data)
    