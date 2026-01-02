# Project Structure

This document describes the project structure for the Diet Plan Application.

## Directory Layout

```
diet-plan-app/
├── backend/                 # Backend API (Python/FastAPI)
│   ├── src/
│   │   ├── api/           # API routes and endpoints
│   │   ├── services/       # Business logic services
│   │   ├── models/         # Database models
│   │   ├── utils/         # Utility functions
│   │   └── config/        # Configuration
│   ├── tests/             # Backend tests
│   ├── scripts/           # Backend utility scripts
│   ├── requirements.txt   # Python dependencies
│   └── README.md
│
├── frontend/                # Frontend application (Angular)
│   ├── src/
│   │   ├── app/
│   │   │   ├── core/      # Core services, guards
│   │   │   ├── features/   # Feature modules
│   │   │   └── shared/    # Shared components
│   │   ├── assets/
│   │   └── environments/
│   └── README.md
│
├── scripts/                 # Project-wide utility scripts
│   ├── setup_backend.sh
│   ├── setup_frontend.sh
│   └── README.md
│
├── tests/                  # Integration and E2E tests
│   ├── backend/
│   ├── frontend/
│   ├── integration/
│   └── e2e/
│
├── docs/                   # Additional documentation
│
├── .env                    # Environment variables (not in git)
├── .gitignore
├── key.json                # Google Cloud credentials (not in git)
├── README.md              # Main project README
├── ACTION_PLAN.md         # Action plan and next steps
├── ACCOUNT_SETUP_GUIDE.md # Account setup instructions
└── [other design docs]    # Design and architecture documents
```

## Backend Structure

### `backend/src/api/`
Contains FastAPI route handlers and endpoints:
- `main.py` - Main FastAPI application
- `routes/` - API route modules (auth, users, diet-plans, etc.)

### `backend/src/services/`
Business logic services:
- `rag_service.py` - RAG pipeline service
- `openai_service.py` - OpenAI integration
- `vertex_ai_service.py` - Vertex AI integration
- `diet_plan_service.py` - Diet plan generation logic
- `user_service.py` - User management

### `backend/src/models/`
Database models (SQLAlchemy):
- `user.py` - User model
- `diet_plan.py` - Diet plan model
- `meal.py` - Meal model

### `backend/src/config/`
Configuration files:
- `settings.py` - Application settings
- `database.py` - Database configuration

## Frontend Structure

### `frontend/src/app/core/`
Core application functionality:
- `services/` - Core services (API, Auth)
- `guards/` - Route guards
- `interceptors/` - HTTP interceptors

### `frontend/src/app/features/`
Feature modules:
- `onboarding/` - User onboarding flow
- `dashboard/` - Main dashboard
- `diet-plan/` - Diet plan views and generation
- `profile/` - User profile management

### `frontend/src/app/shared/`
Shared components and utilities:
- `components/` - Reusable components
- `models/` - TypeScript models/interfaces
- `pipes/` - Custom pipes

## Next Steps

1. **Backend Setup**:
   ```bash
   cd backend
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Frontend Setup**:
   ```bash
   cd frontend
   ng new frontend --routing --style=scss
   ng add @angular/material
   ```

3. **Database Setup**:
   - Install PostgreSQL
   - Create database
   - Run migrations

4. **Start Development**:
   - Backend: `uvicorn src.api.main:app --reload`
   - Frontend: `ng serve`

