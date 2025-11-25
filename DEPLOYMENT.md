# Deploying Nexus to Render

This guide walks you through deploying the Nexus Email Productivity Agent to Render.

## Prerequisites

- GitHub account with the repository pushed
- Render account (sign up at [render.com](https://render.com))
- Groq API key

## Deployment Steps

### 1. Deploy Using render.yaml (Recommended)

The project includes a `render.yaml` file that automatically configures both services.

1. **Go to Render Dashboard**
   - Visit [dashboard.render.com](https://dashboard.render.com)
   - Click **"New"** → **"Blueprint"**

2. **Connect Repository**
   - Select your GitHub repository: `Kirtthan/nexus-Email-Productivity-Agent`
   - Render will detect the `render.yaml` file

3. **Configure Environment Variables**
   - For `nexus-backend` service, add:
     - `GROQ_API_KEY`: Your Groq API key

4. **Deploy**
   - Click **"Apply"**
   - Render will deploy both backend and frontend automatically

### 2. Manual Deployment (Alternative)

If you prefer manual setup:

#### Backend Web Service

1. Click **"New"** → **"Web Service"**
2. Connect your repository
3. Configure:
   - **Name**: `nexus-backend`
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r backend/requirements.txt`
   - **Start Command**: `cd backend && uvicorn main:app --host 0.0.0.0 --port $PORT`
   - **Environment Variables**:
     - `GROQ_API_KEY`: Your Groq API key

#### Frontend Static Site

1. Click **"New"** → **"Static Site"**
2. Connect your repository
3. Configure:
   - **Name**: `nexus-frontend`
   - **Build Command**: `cd frontend && npm install && npm run build`
   - **Publish Directory**: `frontend/dist`
   - **Environment Variables**:
     - `VITE_API_URL`: Your backend URL (e.g., `https://nexus-backend.onrender.com`)

## Post-Deployment

### Verify Backend

Visit your backend URL: `https://nexus-backend.onrender.com`

You should see:
```json
{
  "message": "Nexus Email Productivity Agent API",
  "version": "1.0.0",
  "docs": "/docs"
}
```

### Verify Frontend

Visit your frontend URL: `https://nexus-frontend.onrender.com`

The application should load with the email inbox interface.

### Test Features

1. **Email List**: Should display mock emails
2. **Email Detail**: Click an email to view details
3. **Categorization**: Test email categorization
4. **Chat**: Try the chat interface
5. **Draft Generation**: Generate draft replies

## Troubleshooting

### Backend Issues

- **Check Logs**: Go to backend service → Logs tab
- **Health Check**: Visit `/health` endpoint
- **API Docs**: Visit `/docs` for interactive API documentation

### Frontend Issues

- **Build Logs**: Check static site build logs
- **API Connection**: Open browser console to check for CORS or connection errors
- **Environment Variable**: Ensure `VITE_API_URL` is set correctly

### CORS Errors

If you see CORS errors, verify:
- Backend CORS settings include your frontend URL
- Frontend is using correct backend URL

## Free Tier Limitations

Render's free tier includes:
- ✅ 750 hours/month of runtime
- ✅ Automatic HTTPS
- ⚠️ Services spin down after 15 minutes of inactivity
- ⚠️ First request after spin-down may take 30-60 seconds

## Updating Deployment

To update your deployment:

1. **Push to GitHub**: `git push origin main`
2. **Auto-Deploy**: Render automatically redeploys on new commits
3. **Manual Deploy**: Or trigger manual deploy from Render dashboard

## Custom Domain (Optional)

To use a custom domain:

1. Go to your service settings
2. Click **"Custom Domain"**
3. Add your domain and configure DNS records

---

**Need Help?** Check [Render Documentation](https://render.com/docs) or open an issue on GitHub.
