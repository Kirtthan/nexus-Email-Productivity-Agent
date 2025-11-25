from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import emails, prompts, chat

# Initialize FastAPI app
app = FastAPI(
    title="Nexus - Email Productivity Agent API",
    description="Prompt-driven email productivity agent with Groq API integration",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://*.onrender.com"  # Allow Render frontend
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routes
app.include_router(emails.router)
app.include_router(prompts.router)
app.include_router(chat.router)


@app.get("/")
async def root():
    """API root endpoint"""
    return {
        "message": "Nexus Email Productivity Agent API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
