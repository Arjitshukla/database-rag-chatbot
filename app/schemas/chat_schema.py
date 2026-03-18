from pydantic import BaseModel, Field
from typing import Optional


class ChatRequest(BaseModel):
    question: str = Field(
        ...,               # ← Need this ,it can not be empty 
        min_length=3,      # ← only 3 characters 
        max_length=1000,   # ← max 1000 characters
        description="User's question for the chatbot"
    )
    session_id: Optional[str] = Field(
        None,
        description="Optional session ID for tracking"
    )


class ChatResponse(BaseModel):
    answer: str
    session_id: Optional[str] = None
    sources_used: int = Field(description="Number of chunks used in the answer")


class HealthResponse(BaseModel):
    status: str
    version: str
    vector_store_loaded: bool