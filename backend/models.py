from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field


# ============================================================================
# EMAIL MODELS
# ============================================================================

class ActionItem(BaseModel):
    """Action item extracted from an email"""
    task: str
    deadline: Optional[str] = None  # YYYY-MM-DD format or null
    assignee: Optional[str] = None


class Email(BaseModel):
    """Email model representing an inbox message"""
    id: int
    sender: str
    recipients: List[str]
    subject: str
    body: str
    timestamp: datetime
    thread_id: Optional[str] = None
    labels: List[str] = Field(default_factory=list)
    category: Optional[str] = None
    action_items: List[ActionItem] = Field(default_factory=list)
    raw_text: Optional[str] = None
    is_read: bool = False


# ============================================================================
# PROMPT BRAIN MODELS
# ============================================================================

class PromptBrain(BaseModel):
    """User-defined prompt template"""
    name: str
    slug: str  # Unique identifier (e.g., "categorization", "action-items")
    category: str  # "Categorization", "Action Items", "Auto-Reply", "Summarization"
    template_text: str
    is_default: bool = False
    last_modified: datetime = Field(default_factory=datetime.now)


class PromptBrainCreate(BaseModel):
    """Request model for creating a prompt"""
    name: str
    slug: str
    category: str
    template_text: str
    is_default: bool = False


class PromptBrainUpdate(BaseModel):
    """Request model for updating a prompt"""
    name: Optional[str] = None
    template_text: Optional[str] = None
    is_default: Optional[bool] = None


# ============================================================================
# DRAFT MODELS
# ============================================================================

class DraftOption(BaseModel):
    """Single draft reply option"""
    tone: str  # "professional", "friendly", "brief"
    subject: str
    body: str
    suggested_follow_ups: List[str] = Field(default_factory=list)


class Draft(BaseModel):
    """Draft email response"""
    id: int
    email_id: int
    subject: str
    body: str
    tone: str
    generated_by_prompt_id: Optional[str] = None
    metadata: dict = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=datetime.now)


class DraftResponse(BaseModel):
    """Response containing multiple draft options"""
    options: List[DraftOption]


# ============================================================================
# AGENT RESPONSE MODELS (Structured Mode)
# ============================================================================

class CategorizationResponse(BaseModel):
    """Response for email categorization"""
    category: str
    reason: str
    urgency: str  # "low", "medium", "high"


class ActionItemsResponse(BaseModel):
    """Response for action item extraction"""
    action_items: List[ActionItem]


class SummarizationResponse(BaseModel):
    """Response for email summarization"""
    summary: str
    tldr: str


# ============================================================================
# CHAT MODE MODELS
# ============================================================================

class ChatRequest(BaseModel):
    """Request for chat mode query"""
    query: str
    context_email_id: Optional[int] = None  # If specific email is selected


class ChatResponse(BaseModel):
    """Response for chat mode query"""
    response: str
    referenced_emails: List[int] = Field(default_factory=list)


# ============================================================================
# ERROR MODELS
# ============================================================================

class ErrorResponse(BaseModel):
    """Error response model"""
    error: str
