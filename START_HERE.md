# 🚀 Start Here - Full Stack Application

## Quick Start Guide

This guide will help you get both the backend and frontend running.

## Prerequisites Check

✅ **Already Completed:**
- OpenAI API key configured
- Google Cloud credentials set up
- Backend structure created
- Frontend structure created

## Step 1: Start the Backend

### Option A: Using the startup script (Recommended)
```bash
cd /Users/prudhvichintala/Desktop/diet-plan-app
chmod +x scripts/start_backend.sh
./scripts/start_backend.sh
```

### Option B: Manual start
```bash
cd backend
source venv/bin/activate
uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
```

**Backend will be available at:**
- API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

## Step 2: Start the Frontend (New Terminal)

### Option A: Using the startup script
```bash
cd /Users/prudhvichintala/Desktop/diet-plan-app
chmod +x scripts/start_frontend.sh
./scripts/start_frontend.sh
```

### Option B: Manual start
```bash
cd frontend
npm install  # First time only
npm start
```

**Frontend will be available at:**
- App: http://localhost:4200

## Step 3: Test the Application

1. **Open the frontend**: http://localhost:4200
2. **Navigate to "Generate Plan"**
3. **Fill in the form**:
   - Enter a query like "I need a vegetarian diet plan for weight loss"
   - Add your profile details (age, gender, height, weight)
4. **Click "Generate Plan"**
5. **View the results!**

## Testing the API Directly

### Test Health Endpoint
```bash
curl http://localhost:8000/health
```

### Test Diet Plan Generation
```bash
./scripts/test_diet_plan_generation.sh
```

Or manually:
```bash
curl -X POST "http://localhost:8000/api/diet-plans/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "user_query": "I need a vegetarian diet plan",
    "user_profile": {
      "dietary_preferences": ["vegetarian"],
      "health_goals": ["weight-loss"]
    }
  }'
```

## Project Structure

```
diet-plan-app/
├── backend/          # FastAPI backend (Port 8000)
├── frontend/         # Angular frontend (Port 4200)
├── scripts/          # Utility scripts
└── .env              # Environment variables
```

## Troubleshooting

### Backend Issues

**Port 8000 already in use:**
```bash
# Find and kill the process
lsof -ti:8000 | xargs kill -9
```

**Import errors:**
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
```

**Environment variables not loading:**
- Make sure `.env` file exists in project root
- Check that variables are set correctly

### Frontend Issues

**npm install fails:**
```bash
# Clear cache and retry
npm cache clean --force
npm install
```

**Angular CLI not found:**
```bash
npm install -g @angular/cli
```

**Port 4200 already in use:**
- Angular will automatically use the next available port
- Or kill the process: `lsof -ti:4200 | xargs kill -9`

### API Connection Issues

**Frontend can't connect to backend:**
1. Verify backend is running on port 8000
2. Check `frontend/src/environments/environment.ts` has correct API URL
3. Check CORS settings in backend (should allow localhost:4200)

## Development Workflow

1. **Start Backend** (Terminal 1)
   ```bash
   ./scripts/start_backend.sh
   ```

2. **Start Frontend** (Terminal 2)
   ```bash
   ./scripts/start_frontend.sh
   ```

3. **Make Changes**
   - Backend: Auto-reloads on file changes
   - Frontend: Auto-reloads on file changes

4. **Test Features**
   - Use the frontend UI
   - Or test API directly via curl/Postman
   - Check API docs at http://localhost:8000/docs

## Next Steps

Once everything is running:

1. ✅ Test the diet plan generation flow
2. ✅ Complete the onboarding process
3. ✅ Explore the API documentation
4. 🔄 Add more features (authentication, plan history, etc.)
5. 🔄 Set up Vertex AI index for RAG (optional)

## API Endpoints

- `GET /` - Root endpoint
- `GET /health` - Health check
- `GET /api/diet-plans/health` - Diet plans service health
- `POST /api/diet-plans/generate` - Generate diet plan

## Documentation

- Backend: See `backend/BACKEND_SETUP_COMPLETE.md`
- Frontend: See `frontend/FRONTEND_SETUP_COMPLETE.md`
- Project Structure: See `PROJECT_STRUCTURE.md`

---

**🎉 You're all set! Start both servers and begin building!**

