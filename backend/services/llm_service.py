import os
import json
from typing import List, Dict, Any
from groq import Groq
from dotenv import load_dotenv
from models import (
    Email, CategorizationResponse, ActionItemsResponse,
    SummarizationResponse, DraftResponse, DraftOption, ActionItem,
    ErrorResponse
)
from services.prompt_service import get_prompt_by_slug, build_prompt_context
from mock_data import get_email_by_id, get_inbox_summary

# Load environment variables
load_dotenv()

# Model to use
MODEL = "llama-3.3-70b-versatile"

# Lazy initialize Groq client
_client = None

def get_groq_client():
    """Get or create Groq client"""
    global _client
    if _client is None:
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY environment variable not set")
        _client = Groq(api_key=api_key)
    return _client


def _call_groq(prompt: str, json_mode: bool = True) -> str:
    """
    Call Groq API with the given prompt
    
    Args:
        prompt: The prompt to send to the LLM
        json_mode: Whether to enforce JSON response format
    
    Returns:
        The LLM response as a string
    """
    try:
        client = get_groq_client()
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "You are Nexus, a prompt-driven email productivity agent. You follow user-defined prompts strictly and return structured outputs as requested. You never send emails, only analyze and generate drafts."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            response_format={"type": "json_object"} if json_mode else None,
            temperature=0.3,
            max_tokens=2000
        )
        
        return response.choices[0].message.content
    
    except Exception as e:
        error_msg = f"Groq API error: {str(e)}"
        if json_mode:
            return json.dumps({"error": error_msg})
        return error_msg


def categorize_email(email_id: int) -> CategorizationResponse | ErrorResponse:
    """
    Categorize an email using the user-defined categorization prompt
    
    Args:
        email_id: ID of the email to categorize
    
    Returns:
        CategorizationResponse with category, reason, and urgency
    """
    # Get email
    email = get_email_by_id(email_id)
    if not email:
        return ErrorResponse(error=f"Email with ID {email_id} not found")
    
    # Get categorization prompt template
    prompt_template = get_prompt_by_slug("categorization")
    if not prompt_template:
        return ErrorResponse(error="Categorization prompt template not found")
    
    # Build context
    context = f"""Email from: {email.sender}
Subject: {email.subject}
Body: {email.body}
Timestamp: {email.timestamp}
Labels: {', '.join(email.labels)}"""
    
    instruction = "Categorize this email according to the rules in the prompt template. Return a JSON object with 'category', 'reason', and 'urgency' fields."
    
    full_prompt = build_prompt_context(
        prompt_template.template_text,
        context,
        instruction
    )
    
    # Call LLM
    response = _call_groq(full_prompt, json_mode=True)
    
    try:
        data = json.loads(response)
        if "error" in data:
            return ErrorResponse(error=data["error"])
        return CategorizationResponse(**data)
    except Exception as e:
        return ErrorResponse(error=f"Failed to parse categorization response: {str(e)}")


def extract_action_items(email_id: int) -> ActionItemsResponse | ErrorResponse:
    """
    Extract action items from an email using the user-defined action items prompt
    
    Args:
        email_id: ID of the email to process
    
    Returns:
        ActionItemsResponse with list of action items
    """
    # Get email
    email = get_email_by_id(email_id)
    if not email:
        return ErrorResponse(error=f"Email with ID {email_id} not found")
    
    # Get action items prompt template
    prompt_template = get_prompt_by_slug("action-items")
    if not prompt_template:
        return ErrorResponse(error="Action items prompt template not found")
    
    # Build context
    context = f"""Email from: {email.sender}
Subject: {email.subject}
Body: {email.body}"""
    
    instruction = "Extract all action items from this email. Return a JSON object with an 'action_items' array, where each item has 'task', 'deadline', and 'assignee' fields."
    
    full_prompt = build_prompt_context(
        prompt_template.template_text,
        context,
        instruction
    )
    
    # Call LLM
    response = _call_groq(full_prompt, json_mode=True)
    
    try:
        data = json.loads(response)
        if "error" in data:
            return ErrorResponse(error=data["error"])
        return ActionItemsResponse(**data)
    except Exception as e:
        return ErrorResponse(error=f"Failed to parse action items response: {str(e)}")


def summarize_email(email_id: int) -> SummarizationResponse | ErrorResponse:
    """
    Summarize an email using the user-defined summarization prompt
    
    Args:
        email_id: ID of the email to summarize
    
    Returns:
        SummarizationResponse with summary and tldr
    """
    # Get email
    email = get_email_by_id(email_id)
    if not email:
        return ErrorResponse(error=f"Email with ID {email_id} not found")
    
    # Get summarization prompt template
    prompt_template = get_prompt_by_slug("summarization")
    if not prompt_template:
        return ErrorResponse(error="Summarization prompt template not found")
    
    # Build context
    context = f"""Email from: {email.sender}
Subject: {email.subject}
Body: {email.body}"""
    
    instruction = "Summarize this email. Return a JSON object with 'summary' and 'tldr' fields."
    
    full_prompt = build_prompt_context(
        prompt_template.template_text,
        context,
        instruction
    )
    
    # Call LLM
    response = _call_groq(full_prompt, json_mode=True)
    
    try:
        data = json.loads(response)
        if "error" in data:
            return ErrorResponse(error=data["error"])
        return SummarizationResponse(**data)
    except Exception as e:
        return ErrorResponse(error=f"Failed to parse summarization response: {str(e)}")


def generate_draft_replies(email_id: int) -> DraftResponse | ErrorResponse:
    """
    Generate 3 draft replies (professional, friendly, brief) using the user-defined auto-reply prompt
    
    Args:
        email_id: ID of the email to reply to
    
    Returns:
        DraftResponse with 3 tone options
    """
    # Get email
    email = get_email_by_id(email_id)
    if not email:
        return ErrorResponse(error=f"Email with ID {email_id} not found")
    
    # Get auto-reply prompt template
    prompt_template = get_prompt_by_slug("auto-reply")
    if not prompt_template:
        return ErrorResponse(error="Auto-reply prompt template not found")
    
    # Build context
    context = f"""Email from: {email.sender}
Subject: {email.subject}
Body: {email.body}"""
    
    instruction = """Generate 3 draft email replies with different tones. Return a JSON object with an 'options' array containing 3 objects, each with 'tone', 'subject', 'body', and 'suggested_follow_ups' fields.

The three tones must be:
1. professional (≤250 words)
2. friendly (≤150 words)
3. brief (≤60 words)"""
    
    full_prompt = build_prompt_context(
        prompt_template.template_text,
        context,
        instruction
    )
    
    # Call LLM
    response = _call_groq(full_prompt, json_mode=True)
    
    try:
        data = json.loads(response)
        if "error" in data:
            return ErrorResponse(error=data["error"])
        return DraftResponse(**data)
    except Exception as e:
        return ErrorResponse(error=f"Failed to parse draft response: {str(e)}")


def chat_query(query: str, context_email_id: int = None) -> Dict[str, Any]:
    """
    Handle natural language chat queries about the inbox
    
    Args:
        query: The user's natural language question
        context_email_id: Optional specific email ID for context
    
    Returns:
        Dict with response text and referenced email IDs
    """
    # Build context
    if context_email_id:
        email = get_email_by_id(context_email_id)
        if email:
            context = f"""Selected Email:
From: {email.sender}
Subject: {email.subject}
Body: {email.body}
Timestamp: {email.timestamp}
Labels: {', '.join(email.labels)}"""
        else:
            context = get_inbox_summary(10)
    else:
        context = get_inbox_summary(10)
    
    # Build prompt for chat mode
    prompt = f"""You are Nexus, an email productivity agent in CHAT MODE. Answer the user's question about their inbox using natural language (NOT JSON).

{context}

User Query: {query}

Provide a helpful, conversational response. Reference specific emails by sender/subject when relevant. If the query requires structured data (like a draft), format it clearly but naturally.

Be concise, friendly, and cite which emails you're referencing."""
    
    # Call LLM in non-JSON mode
    response = _call_groq(prompt, json_mode=False)
    
    return {
        "response": response,
        "referenced_emails": []  # Could be enhanced to track referenced email IDs
    }
