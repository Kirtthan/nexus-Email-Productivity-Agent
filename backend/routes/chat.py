from fastapi import APIRouter
from models import ChatRequest, ChatResponse
from services.llm_service import chat_query

router = APIRouter(prefix="/api/chat", tags=["chat"])


@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Handle natural language chat queries about the inbox
    
    Chat Mode supports queries like:
    - "Show me all urgent emails"
    - "What tasks do I need to do?"
    - "Summarize this email"
    - "Draft a reply declining the meeting"
    - "What emails are from John?"
    """
    result = chat_query(request.query, request.context_email_id)
    return ChatResponse(**result)
