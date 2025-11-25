from fastapi import APIRouter, HTTPException
from typing import List
from models import PromptBrain, PromptBrainCreate, PromptBrainUpdate
from services.prompt_service import (
    get_all_prompts,
    get_prompt_by_slug,
    create_prompt,
    update_prompt,
    delete_prompt
)

router = APIRouter(prefix="/api/prompts", tags=["prompts"])


@router.get("/", response_model=List[PromptBrain])
async def list_prompts():
    """List all prompt templates"""
    return get_all_prompts()


@router.get("/{slug}", response_model=PromptBrain)
async def get_prompt(slug: str):
    """Get a specific prompt template by slug"""
    prompt = get_prompt_by_slug(slug)
    if not prompt:
        raise HTTPException(status_code=404, detail=f"Prompt '{slug}' not found")
    return prompt


@router.post("/", response_model=PromptBrain)
async def create_new_prompt(prompt: PromptBrainCreate):
    """Create a new prompt template"""
    # Check if slug already exists
    existing = get_prompt_by_slug(prompt.slug)
    if existing:
        raise HTTPException(status_code=400, detail=f"Prompt with slug '{prompt.slug}' already exists")
    
    new_prompt = PromptBrain(**prompt.dict())
    return create_prompt(new_prompt)


@router.put("/{slug}", response_model=PromptBrain)
async def update_existing_prompt(slug: str, updates: PromptBrainUpdate):
    """Update an existing prompt template"""
    updated = update_prompt(slug, updates.dict(exclude_unset=True))
    if not updated:
        raise HTTPException(status_code=404, detail=f"Prompt '{slug}' not found")
    return updated


@router.delete("/{slug}")
async def delete_existing_prompt(slug: str):
    """Delete a prompt template (cannot delete default prompts)"""
    success = delete_prompt(slug)
    if not success:
        raise HTTPException(
            status_code=400,
            detail=f"Cannot delete prompt '{slug}' - either not found or is a default prompt"
        )
    return {"message": f"Prompt '{slug}' deleted successfully"}
