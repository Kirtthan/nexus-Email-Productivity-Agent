from fastapi import APIRouter, HTTPException
from typing import List, Optional
from models import Email
from mock_data import get_all_emails, get_email_by_id, filter_emails
from services.llm_service import (
    categorize_email,
    extract_action_items,
    summarize_email,
    generate_draft_replies
)

router = APIRouter(prefix="/api/emails", tags=["emails"])


@router.get("/", response_model=List[Email])
async def list_emails(
    sender: Optional[str] = None,
    category: Optional[str] = None,
    is_read: Optional[bool] = None
):
    """
    List all emails with optional filters
    
    Query params:
    - sender: Filter by sender email
    - category: Filter by category
    - is_read: Filter by read status
    """
    if sender or category or is_read is not None:
        return filter_emails(sender=sender, category=category, is_read=is_read)
    return get_all_emails()


@router.get("/{email_id}", response_model=Email)
async def get_email(email_id: int):
    """Get a specific email by ID"""
    email = get_email_by_id(email_id)
    if not email:
        raise HTTPException(status_code=404, detail=f"Email {email_id} not found")
    return email


@router.post("/{email_id}/categorize")
async def categorize(email_id: int):
    """
    Categorize an email using the Prompt Brain categorization template
    
    Returns: CategorizationResponse with category, reason, urgency
    """
    result = categorize_email(email_id)
    
    # Check if it's an error response
    if hasattr(result, 'error'):
        raise HTTPException(status_code=400, detail=result.error)
    
    return result


@router.post("/{email_id}/extract-actions")
async def extract_actions(email_id: int):
    """
    Extract action items from an email using the Prompt Brain action items template
    
    Returns: ActionItemsResponse with list of action items
    """
    result = extract_action_items(email_id)
    
    if hasattr(result, 'error'):
        raise HTTPException(status_code=400, detail=result.error)
    
    return result


@router.post("/{email_id}/summarize")
async def summarize(email_id: int):
    """
    Summarize an email using the Prompt Brain summarization template
    
    Returns: SummarizationResponse with summary and tldr
    """
    result = summarize_email(email_id)
    
    if hasattr(result, 'error'):
        raise HTTPException(status_code=400, detail=result.error)
    
    return result


@router.post("/{email_id}/draft")
async def draft_reply(email_id: int):
    """
    Generate 3 draft replies (professional, friendly, brief) using the Prompt Brain auto-reply template
    
    Returns: DraftResponse with 3 tone options
    """
    result = generate_draft_replies(email_id)
    
    if hasattr(result, 'error'):
        raise HTTPException(status_code=400, detail=result.error)
    
    return result
