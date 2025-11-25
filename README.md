# Nexus - Prompt-Driven Email Productivity Agent

A premium email productivity agent with dynamic prompt-driven behavior, Kozowood-inspired UI, and Groq API integration.

## Features

✨ **Dual Operation Modes**
- **Structured Mode**: JSON-only outputs for categorization, action items, summarization, and draft generation
- **Chat Mode**: Natural language conversational interface for inbox queries

🎨 **Premium Kozowood UI**
- Earthy, airy color palette (Cream, Clay, Sand, Blue accents)
- Smooth animations and micro-interactions
- Clean 2-column layout
- Typography: Outfit (headings) + Inter (body)

🧠 **Prompt Brain System**
- User-defined prompt templates
- Dynamic behavior based on prompts
- Custom categorization rules
- Personalized auto-reply tones

📧 **Email Processing**
- Intelligent categorization
- Action item extraction
- Email summarization
- Draft reply generation (3 tone options)
- Thread context awareness

🔒 **Safety First**
- Never sends emails automatically
- All outputs saved as drafts
- Secure API key handling

## Setup

### Prerequisites
- Python 3.9+
- Node.js 18+
- Groq API key

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd nexus
```

2. **Backend Setup**
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # On Windows
pip install -r requirements.txt
```

3. **Configure Environment**
Create `backend/.env`:
```
GROQ_API_KEY=your_groq_api_key_here
```

4. **Frontend Setup**
```bash
cd frontend
npm install
```

### Running the Application

1. **Start Backend** (in `backend/` directory)
```bash
uvicorn main:app --reload --port 8000
```

2. **Start Frontend** (in `frontend/` directory)
```bash
npm run dev
```

3. **Access Application**
Open http://localhost:5173 in your browser

## Architecture

### Backend (FastAPI)
- `main.py` - Application entry point
- `models.py` - Pydantic data models
- `services/` - Business logic (LLM, Prompt, Email services)
- `routes/` - API endpoints

### Frontend (React + Vite)
- `components/` - UI components
- `services/` - API client
- `styles/` - Design system and CSS

## Prompt Brain Usage

1. Navigate to the **Prompt Brain** panel
2. Select a prompt template (Categorization, Action Items, Auto-Reply, Summarization)
3. Edit the template text to define custom behavior
4. Save changes
5. The agent's behavior will immediately adapt to your new rules

### Example: Custom Categorization
```
Categorize emails into: VIP Client, Internal Team, Low Priority, Archive
VIP Client = emails from Fortune 500 companies
Internal Team = @mycompany.com
Low Priority = newsletters, promotions
Archive = older than 30 days
```

## API Endpoints

### Emails
- `GET /api/emails` - List all emails
- `GET /api/emails/{id}` - Get specific email
- `POST /api/emails/{id}/categorize` - Categorize email
- `POST /api/emails/{id}/extract-actions` - Extract action items
- `POST /api/emails/{id}/summarize` - Summarize email
- `POST /api/emails/{id}/draft` - Generate draft replies

### Prompt Brain
- `GET /api/prompts` - List all prompts
- `POST /api/prompts` - Create prompt
- `PUT /api/prompts/{slug}` - Update prompt

### Chat
- `POST /api/chat` - Natural language query

## License

MIT
