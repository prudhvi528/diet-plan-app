# Technical Architecture & Implementation Details

## Frontend Architecture (Angular)

### Project Setup

```bash
# Create Angular project
ng new diet-plan-app --routing --style=scss

# Install Angular Material
ng add @angular/material

# Install additional dependencies
npm install @angular/flex-layout
npm install @ngrx/store @ngrx/effects
npm install @capacitor/core @capacitor/cli
npm install @ionic/angular
```

### Core Services Structure

```typescript
// services/diet-plan.service.ts
import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class DietPlanService {
  private apiUrl = 'http://localhost:3000/api';
  
  constructor(private http: HttpClient) {}
  
  generateDietPlan(request: DietPlanRequest): Observable<DietPlan> {
    return this.http.post<DietPlan>(
      `${this.apiUrl}/diet-plans/generate`,
      request
    );
  }
  
  getDietPlan(id: string): Observable<DietPlan> {
    return this.http.get<DietPlan>(`${this.apiUrl}/diet-plans/${id}`);
  }
  
  refineDietPlan(id: string, feedback: UserFeedback): Observable<DietPlan> {
    return this.http.post<DietPlan>(
      `${this.apiUrl}/diet-plans/${id}/refine`,
      feedback
    );
  }
}
```

### State Management (NgRx)

```typescript
// store/diet-plan/diet-plan.actions.ts
import { createAction, props } from '@ngrx/store';
import { DietPlan, DietPlanRequest } from '../models';

export const generateDietPlan = createAction(
  '[Diet Plan] Generate',
  props<{ request: DietPlanRequest }>()
);

export const generateDietPlanSuccess = createAction(
  '[Diet Plan] Generate Success',
  props<{ dietPlan: DietPlan }>()
);

export const generateDietPlanFailure = createAction(
  '[Diet Plan] Generate Failure',
  props<{ error: string }>()
);

// store/diet-plan/diet-plan.effects.ts
import { Injectable } from '@angular/core';
import { Actions, createEffect, ofType } from '@ngrx/effects';
import { map, catchError, switchMap } from 'rxjs/operators';
import { of } from 'rxjs';
import { DietPlanService } from '../../services';

@Injectable()
export class DietPlanEffects {
  generateDietPlan$ = createEffect(() =>
    this.actions$.pipe(
      ofType(generateDietPlan),
      switchMap(({ request }) =>
        this.dietPlanService.generateDietPlan(request).pipe(
          map(dietPlan => generateDietPlanSuccess({ dietPlan })),
          catchError(error => of(generateDietPlanFailure({ 
            error: error.message 
          })))
        )
      )
    )
  );
  
  constructor(
    private actions$: Actions,
    private dietPlanService: DietPlanService
  ) {}
}
```

### Component Example

```typescript
// components/diet-plan-generator/diet-plan-generator.component.ts
import { Component, OnInit } from '@angular/core';
import { Store } from '@ngrx/store';
import { Observable } from 'rxjs';
import { generateDietPlan } from '../../store/diet-plan/diet-plan.actions';
import { selectDietPlan, selectLoading } from '../../store/diet-plan/diet-plan.selectors';

@Component({
  selector: 'app-diet-plan-generator',
  templateUrl: './diet-plan-generator.component.html',
  styleUrls: ['./diet-plan-generator.component.scss']
})
export class DietPlanGeneratorComponent implements OnInit {
  dietPlan$: Observable<DietPlan | null>;
  loading$: Observable<boolean>;
  
  constructor(private store: Store) {
    this.dietPlan$ = this.store.select(selectDietPlan);
    this.loading$ = this.store.select(selectLoading);
  }
  
  generatePlan(request: DietPlanRequest) {
    this.store.dispatch(generateDietPlan({ request }));
  }
}
```

```html
<!-- diet-plan-generator.component.html -->
<mat-card>
  <mat-card-header>
    <mat-card-title>Generate Your Diet Plan</mat-card-title>
  </mat-card-header>
  
  <mat-card-content>
    <form [formGroup]="planForm" (ngSubmit)="onSubmit()">
      <mat-form-field>
        <mat-label>Plan Duration</mat-label>
        <mat-select formControlName="duration">
          <mat-option value="7">7 Days</mat-option>
          <mat-option value="30">30 Days</mat-option>
        </mat-select>
      </mat-form-field>
      
      <button mat-raised-button color="primary" type="submit" 
              [disabled]="loading$ | async">
        Generate Plan
      </button>
    </form>
    
    <div *ngIf="loading$ | async">
      <mat-spinner></mat-spinner>
      <p>Generating your personalized diet plan...</p>
    </div>
    
    <app-diet-plan-viewer 
      *ngIf="dietPlan$ | async as plan"
      [dietPlan]="plan">
    </app-diet-plan-viewer>
  </mat-card-content>
</mat-card>
```

## Backend Architecture

### Node.js/Express Implementation

```typescript
// server.ts
import express from 'express';
import cors from 'cors';
import helmet from 'helmet';
import { dietPlanRouter } from './routes/diet-plan.routes';
import { userRouter } from './routes/user.routes';
import { ragService } from './services/rag.service';

const app = express();

app.use(helmet());
app.use(cors());
app.use(express.json());

app.use('/api/diet-plans', dietPlanRouter);
app.use('/api/user', userRouter);

app.listen(3000, () => {
  console.log('Server running on port 3000');
});
```

```typescript
// routes/diet-plan.routes.ts
import { Router } from 'express';
import { dietPlanController } from '../controllers/diet-plan.controller';
import { authMiddleware } from '../middleware/auth.middleware';

const router = Router();

router.post('/generate', 
  authMiddleware,
  dietPlanController.generate
);

router.get('/:id', 
  authMiddleware,
  dietPlanController.getById
);

router.post('/:id/refine',
  authMiddleware,
  dietPlanController.refine
);

export { router as dietPlanRouter };
```

```typescript
// controllers/diet-plan.controller.ts
import { Request, Response } from 'express';
import { ragService } from '../services/rag.service';
import { userService } from '../services/user.service';

export const dietPlanController = {
  async generate(req: Request, res: Response) {
    try {
      const userId = req.user.id;
      const { duration, goals } = req.body;
      
      // Get user profile
      const userProfile = await userService.getProfile(userId);
      
      // Generate query
      const query = `Generate a ${duration}-day diet plan for ${goals}`;
      
      // Call RAG pipeline
      const dietPlan = await ragService.generateDietPlan(
        query,
        userProfile
      );
      
      // Save to database
      const savedPlan = await dietPlanService.save(userId, dietPlan);
      
      res.json(savedPlan);
    } catch (error) {
      res.status(500).json({ error: error.message });
    }
  },
  
  async refine(req: Request, res: Response) {
    try {
      const { id } = req.params;
      const { feedback } = req.body;
      
      // Get existing plan
      const existingPlan = await dietPlanService.getById(id);
      
      // Update user preferences based on feedback
      await userService.updatePreferences(req.user.id, feedback);
      
      // Regenerate with updated preferences
      const refinedPlan = await ragService.refineDietPlan(
        existingPlan,
        feedback
      );
      
      res.json(refinedPlan);
    } catch (error) {
      res.status(500).json({ error: error.message });
    }
  }
};
```

### Python/FastAPI Alternative

```python
# main.py
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer
from pydantic import BaseModel
from services.rag_service import RAGService
from services.user_service import UserService

app = FastAPI()
security = HTTPBearer()
rag_service = RAGService()
user_service = UserService()

class DietPlanRequest(BaseModel):
    duration: int
    goals: str

@app.post("/api/diet-plans/generate")
async def generate_diet_plan(
    request: DietPlanRequest,
    current_user: dict = Depends(get_current_user)
):
    # Get user profile
    user_profile = await user_service.get_profile(current_user["id"])
    
    # Generate query
    query = f"Generate a {request.duration}-day diet plan for {request.goals}"
    
    # Call RAG pipeline
    diet_plan = await rag_service.generate_diet_plan(
        query,
        user_profile
    )
    
    return diet_plan
```

## Database Setup

### PostgreSQL Schema

```sql
-- migrations/001_create_tables.sql
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE user_profiles (
    user_id UUID PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
    name VARCHAR(255),
    age INTEGER,
    gender VARCHAR(50),
    height_cm DECIMAL(5,2),
    weight_kg DECIMAL(5,2),
    bmi DECIMAL(4,2),
    profession VARCHAR(255),
    work_schedule JSONB,
    activity_level VARCHAR(50),
    health_goals JSONB,
    medical_conditions TEXT[],
    allergies TEXT[],
    dietary_restrictions TEXT[],
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE user_preferences (
    user_id UUID PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
    food_preferences JSONB,
    cooking_skill_level VARCHAR(50),
    meal_timing_preferences JSONB,
    snacking_habits JSONB,
    water_intake_goal INTEGER,
    eating_out_frequency VARCHAR(50),
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE diet_plans (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    plan_type VARCHAR(50),
    start_date DATE,
    end_date DATE,
    goals JSONB,
    meals JSONB,
    generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(50) DEFAULT 'active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_diet_plans_user_id ON diet_plans(user_id);
CREATE INDEX idx_diet_plans_status ON diet_plans(status);
```

## Vector Database Setup (Pinecone)

```python
# setup_vector_db.py
import pinecone
from langchain.document_loaders import DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Pinecone

# Initialize Pinecone
pinecone.init(api_key="your-api-key", environment="your-environment")
index_name = "diet-knowledge-base"

# Create index if it doesn't exist
if index_name not in pinecone.list_indexes():
    pinecone.create_index(
        index_name,
        dimension=1536,  # OpenAI embedding dimension
        metric="cosine"
    )

# Load documents
loader = DirectoryLoader("./knowledge_base", glob="**/*.pdf")
documents = loader.load()

# Split documents
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)
chunks = text_splitter.split_documents(documents)

# Add metadata
for i, chunk in enumerate(chunks):
    chunk.metadata.update({
        "chunk_id": i,
        "document_type": "nutrition_guide",
        "category": "general"
    })

# Create embeddings and store
embeddings = OpenAIEmbeddings()
vectorstore = Pinecone.from_documents(
    chunks,
    embeddings,
    index_name=index_name
)
```

## Environment Configuration

```typescript
// environments/environment.ts
export const environment = {
  production: false,
  apiUrl: 'http://localhost:3000/api',
  openaiApiKey: process.env['OPENAI_API_KEY'],
  pineconeApiKey: process.env['PINECONE_API_KEY'],
  databaseUrl: process.env['DATABASE_URL']
};
```

```python
# .env
OPENAI_API_KEY=your-openai-key
PINECONE_API_KEY=your-pinecone-key
PINECONE_ENVIRONMENT=your-environment
DATABASE_URL=postgresql://user:password@localhost/dietplan
JWT_SECRET=your-jwt-secret
```

## Testing Strategy

### Unit Tests

```typescript
// services/diet-plan.service.spec.ts
import { TestBed } from '@angular/core/testing';
import { HttpClientTestingModule } from '@angular/common/http/testing';
import { DietPlanService } from './diet-plan.service';

describe('DietPlanService', () => {
  let service: DietPlanService;
  
  beforeEach(() => {
    TestBed.configureTestingModule({
      imports: [HttpClientTestingModule]
    });
    service = TestBed.inject(DietPlanService);
  });
  
  it('should generate diet plan', (done) => {
    const request = { duration: 7, goals: 'weight_loss' };
    service.generateDietPlan(request).subscribe(plan => {
      expect(plan).toBeDefined();
      expect(plan.meals.length).toBeGreaterThan(0);
      done();
    });
  });
});
```

### Integration Tests

```python
# tests/test_rag_pipeline.py
import pytest
from services.rag_service import RAGService

@pytest.fixture
def rag_service():
    return RAGService()

def test_diet_plan_generation(rag_service):
    user_profile = {
        "profession": "software_engineer",
        "work_schedule": {"type": "night_shift"},
        "dietary_preferences": ["vegetarian"],
        "health_goals": "weight_loss"
    }
    
    query = "Generate a 7-day vegetarian diet plan for weight loss"
    result = rag_service.generate_diet_plan(query, user_profile)
    
    assert result is not None
    assert "meals" in result
    assert len(result["meals"]) > 0
    assert all(meal.get("calories") > 0 for meal in result["meals"])
```

## Deployment

### Docker Setup

```dockerfile
# Dockerfile
FROM node:18-alpine

WORKDIR /app

COPY package*.json ./
RUN npm ci --only=production

COPY . .

EXPOSE 3000

CMD ["node", "dist/server.js"]
```

```yaml
# docker-compose.yml
version: '3.8'

services:
  api:
    build: .
    ports:
      - "3000:3000"
    environment:
      - DATABASE_URL=postgresql://postgres:password@db:5432/dietplan
      - OPENAI_API_KEY=${OPENAI_API_KEY}
    depends_on:
      - db
  
  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=dietplan
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=password
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

## Performance Optimization

1. **Caching**: Cache frequently accessed user profiles and diet plans
2. **Async Processing**: Use message queues for long-running diet plan generation
3. **CDN**: Serve static assets via CDN
4. **Database Indexing**: Index frequently queried fields
5. **Vector DB Optimization**: Use appropriate similarity metrics and indexing

## Security Considerations

1. **Authentication**: JWT tokens with refresh mechanism
2. **Authorization**: Role-based access control
3. **Data Encryption**: Encrypt sensitive health data at rest
4. **API Rate Limiting**: Prevent abuse
5. **Input Validation**: Validate all user inputs
6. **SQL Injection Prevention**: Use parameterized queries
7. **CORS**: Configure CORS properly

