from datetime import datetime
from typing import List
from models import PromptBrain


# Default prompt templates
DEFAULT_PROMPTS = [
    PromptBrain(
        name="Email Categorization",
        slug="categorization",
        category="Categorization",
        template_text="""Categorize this email into one of the following categories: Important, To-Do, Newsletter, Spam.

Rules:
- Important: Emails from clients, leadership, or containing urgent keywords (URGENT, ASAP, CRITICAL)
- To-Do: Emails with action items, deadlines, or tasks assigned to you
- Newsletter: Marketing emails, announcements, promotions, automated messages
- Spam: Unsolicited promotional content, suspicious emails

Also determine urgency level:
- High: Contains deadlines within 48 hours, marked as URGENT, from CEO/clients
- Medium: Contains deadlines within 1 week, requires action
- Low: Informational, no immediate action required

Return the category, reason for categorization, and urgency level.""",
        is_default=True,
        last_modified=datetime.now()
    ),
    
    PromptBrain(
        name="Action Item Extraction",
        slug="action-items",
        category="Action Items",
        template_text="""Extract all action items from this email.

An action item is:
- A task that needs to be completed
- Something assigned to someone
- Has a clear deliverable

For each action item, identify:
- Task description (what needs to be done)
- Deadline (if mentioned, in YYYY-MM-DD format)
- Assignee (who is responsible, if mentioned)

Look for keywords like:
- "please", "need to", "must", "should", "action item", "to-do"
- "by [date]", "due [date]", "deadline"
- "assigned to", "responsible for"

Return a list of action items with task, deadline, and assignee fields.""",
        is_default=True,
        last_modified=datetime.now()
    ),
    
    PromptBrain(
        name="Auto-Reply Draft",
        slug="auto-reply",
        category="Auto-Reply",
        template_text="""Generate three different email reply drafts with different tones: professional, friendly, and brief.

Guidelines:
- Professional tone: Formal, business-appropriate, detailed (≤250 words)
- Friendly tone: Warm, personable, conversational (≤150 words)
- Brief tone: Concise, to-the-point, efficient (≤60 words)

For each draft:
- Create an appropriate subject line (usually "Re: [original subject]")
- Write the email body in the specified tone
- Suggest 2-3 follow-up actions or next steps

Maintain professionalism in all tones while adjusting formality level.
Address the main points from the original email.
Be helpful and constructive.""",
        is_default=True,
        last_modified=datetime.now()
    ),
    
    PromptBrain(
        name="Email Summarization",
        slug="summarization",
        category="Summarization",
        template_text="""Summarize this email in two formats:

1. Summary (2-3 sentences): A comprehensive summary covering the main points, key information, and any action items or deadlines.

2. TL;DR (1 sentence): An ultra-concise summary capturing the core message.

Focus on:
- Main purpose of the email
- Key information or requests
- Important deadlines or action items
- Critical details that require attention

Be objective and factual. Don't add interpretation or opinion.""",
        is_default=True,
        last_modified=datetime.now()
    ),
]


# In-memory storage
PROMPTS_DB = {prompt.slug: prompt for prompt in DEFAULT_PROMPTS}


def get_all_prompts() -> List[PromptBrain]:
    """Get all prompt templates"""
    return list(PROMPTS_DB.values())


def get_prompt_by_slug(slug: str) -> PromptBrain:
    """Get specific prompt by slug"""
    return PROMPTS_DB.get(slug)


def create_prompt(prompt: PromptBrain) -> PromptBrain:
    """Create new prompt template"""
    prompt.last_modified = datetime.now()
    PROMPTS_DB[prompt.slug] = prompt
    return prompt


def update_prompt(slug: str, updates: dict) -> PromptBrain:
    """Update existing prompt template"""
    if slug not in PROMPTS_DB:
        return None
    
    prompt = PROMPTS_DB[slug]
    
    if "name" in updates and updates["name"]:
        prompt.name = updates["name"]
    if "template_text" in updates and updates["template_text"]:
        prompt.template_text = updates["template_text"]
    if "is_default" in updates and updates["is_default"] is not None:
        prompt.is_default = updates["is_default"]
    
    prompt.last_modified = datetime.now()
    PROMPTS_DB[slug] = prompt
    
    return prompt


def delete_prompt(slug: str) -> bool:
    """Delete prompt template"""
    if slug in PROMPTS_DB and not PROMPTS_DB[slug].is_default:
        del PROMPTS_DB[slug]
        return True
    return False


def build_prompt_context(prompt_template: str, context: str, instruction: str) -> str:
    """Build RAG-lite context injection for LLM"""
    return f"""PROMPT_TEMPLATE:
{prompt_template}

CONTEXT:
{context}

INSTRUCTION:
{instruction}

Execute the instruction using the prompt template rules applied to the provided context. Follow the template strictly."""
