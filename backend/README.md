# Backend - Diet Plan App

## Technology Stack
- **Framework**: FastAPI (Python)
- **Database**: PostgreSQL
- **Vector DB**: Vertex AI Vector Search
- **LLM**: OpenAI GPT-4
- **Authentication**: JWT

## Project Structure
```
backend/
├── src/
│   ├── api/          # API routes and endpoints
│   ├── services/     # Business logic
│   ├── models/       # Database models
│   ├── utils/        # Utility functions
│   └── config/       # Configuration files
├── tests/            # Test files
├── scripts/          # Utility scripts
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

## Setup

1. Create virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables (copy from .env.example)

4. Run the server:
```bash
uvicorn src.api.main:app --reload
```

## API Documentation

Once the server is running, visit:
- API Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
