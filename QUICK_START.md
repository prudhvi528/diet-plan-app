# 🚀 Quick Start - Get Running in 5 Minutes

## What's Ready

✅ **Backend**: FastAPI server with RAG pipeline  
✅ **Frontend**: Angular app with professional design  
✅ **Scripts**: Startup and test scripts created  
✅ **Configuration**: Environment variables set up  

## Start Everything

### Terminal 1: Backend
```bash
cd /Users/prudhvichintala/Desktop/diet-plan-app
./scripts/start_backend.sh
```

Wait for: `Uvicorn running on http://0.0.0.0:8000`

### Terminal 2: Frontend
```bash
cd /Users/prudhvichintala/Desktop/diet-plan-app
./scripts/start_frontend.sh
```

Wait for: `** Angular Live Development Server is listening on localhost:4200 **`

### Open Browser
Visit: **http://localhost:4200**

## Test the Flow

1. **Dashboard** → See welcome screen
2. **Click "Generate Plan"** → Go to generator
3. **Fill the form**:
   - Query: "I need a vegetarian diet plan for weight loss"
   - Add your details (age, gender, height, weight)
4. **Click "Generate Plan"** → Wait for AI to create your plan
5. **View Results** → See your personalized diet plan!

## Quick API Test

While backend is running, test the API:

```bash
# Health check
curl http://localhost:8000/health

# Generate a plan
curl -X POST "http://localhost:8000/api/diet-plans/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "user_query": "vegetarian diet for weight loss",
    "user_profile": {
      "dietary_preferences": ["vegetarian"],
      "health_goals": ["weight-loss"]
    }
  }'
```

## API Documentation

Visit: **http://localhost:8000/docs**

Interactive Swagger UI to test all endpoints!

## Troubleshooting

### Backend won't start?
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
```

### Frontend won't start?
```bash
cd frontend
npm install
npm start
```

### Port already in use?
```bash
# Kill process on port 8000
lsof -ti:8000 | xargs kill -9

# Kill process on port 4200
lsof -ti:4200 | xargs kill -9
```

## What's Next?

- ✅ Test the full flow
- ✅ Customize the design
- ✅ Add authentication
- ✅ Set up Vertex AI index (for RAG)
- ✅ Add more features

---

**🎉 You're ready to go! Start both servers and begin testing!**

