from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.chat_schema import ChatRequest, ChatResponse
from app.services.rag_service import get_chat_response

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest, db: Session = Depends(get_db)):
    try:
        answer, sources_used = get_chat_response(request.question, db)

        return ChatResponse(
            answer=answer,
            session_id=request.session_id,
            sources_used=sources_used
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"error: {str(e)}")