# Quick Start Guide - Diet Planning App

## 🚀 Getting Started in 30 Minutes

This guide will help you set up a basic working prototype of the diet planning application.

## Prerequisites Checklist

- [ ] Node.js 18+ installed
- [ ] Angular CLI installed (`npm install -g @angular/cli`)
- [ ] PostgreSQL 15+ installed and running
- [ ] OpenAI API key (or alternative LLM provider)
- [ ] Pinecone account (or alternative vector DB)
- [ ] Git installed

## Step 1: Project Setup (5 minutes)

```bash
# Create project directory
mkdir diet-plan-app && cd diet-plan-app

# Create frontend
ng new frontend --routing --style=scss --skip-git
cd frontend
ng add @angular/material
npm install @ngrx/store @ngrx/effects @ngrx/store-devtools

# Create backend
cd ..
mkdir backend && cd backend
npm init -y
npm install express cors helmet dotenv
npm install @pinecone-database/pinecone openai
npm install pg
npm install jsonwebtoken bcrypt
npm install --save-dev @types/node @types/express typescript ts-node nodemon
```

## Step 2: Backend Setup (10 minutes)

### Create basic server structure

```bash
cd backend
mkdir src src/routes src/controllers src/services src/middleware
```

### Create `src/server.ts`

```typescript
import express from 'express';
import cors from 'cors';
import helmet from 'helmet';
import dotenv from 'dotenv';

dotenv.config();

const app = express();
const PORT = process.env.PORT || 3000;

app.use(helmet());
app.use(cors());
app.use(express.json());

app.get('/health', (req, res) => {
  res.json({ status: 'ok' });
});

app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});
```

### Create `tsconfig.json`

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "commonjs",
    "lib": ["ES2020"],
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules"]
}
```

### Create `.env`

```env
PORT=3000
OPENAI_API_KEY=your-openai-key-here
OPENAI_MODEL=gpt-4-turbo-preview
OPENAI_EMBEDDING_MODEL=text-embedding-ada-002

# Google Cloud / Vertex AI
GOOGLE_CLOUD_PROJECT=your-project-id
GOOGLE_APPLICATION_CREDENTIALS=./key.json
REGION=us-central1
VERTEX_INDEX_ENDPOINT=projects/your-project/locations/us-central1/indexEndpoints/your-endpoint
DEPLOYED_INDEX_ID=your-deployed-index-id

DATABASE_URL=postgresql://postgres:password@localhost:5432/dietplan
JWT_SECRET=your-secret-key-change-in-production
```

**Note**: For Vertex AI setup, see [OPENAI_VERTEXAI_SETUP.md](./OPENAI_VERTEXAI_SETUP.md) for detailed instructions.

### Update `package.json`

```json
{
  "scripts": {
    "dev": "nodemon --exec ts-node src/server.ts",
    "build": "tsc",
    "start": "node dist/server.js"
  }
}
```

## Step 3: Database Setup (5 minutes)

```bash
# Create database
createdb dietplan

# Run basic schema
psql -d dietplan -c "
CREATE TABLE users (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  email VARCHAR(255) UNIQUE NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE user_profiles (
  user_id UUID PRIMARY KEY REFERENCES users(id),
  name VARCHAR(255),
  profession VARCHAR(255),
  work_schedule JSONB,
  dietary_preferences JSONB,
  health_goals JSONB
);
"
```

## Step 4: Basic RAG Service (10 minutes)

### Create `src/services/rag.service.ts`

```typescript
import OpenAI from 'openai';
// Note: Vertex AI setup requires additional configuration
// See OPENAI_VERTEXAI_SETUP.md for complete setup

export class RAGService {
  private openai: OpenAI;
  // Vertex AI index endpoint (setup required)
  private indexEndpoint: any;
  private deployedIndexId: string;

  constructor() {
    this.openai = new OpenAI({
      apiKey: process.env.OPENAI_API_KEY!
    });
    this.deployedIndexId = process.env.DEPLOYED_INDEX_ID!;
    // Initialize Vertex AI (see setup guide)
  }

  async generateEmbedding(text: string): Promise<number[]> {
    const response = await this.openai.embeddings.create({
      model: 'text-embedding-ada-002',
      input: text
    });
    return response.data[0].embedding;
  }

  async retrieveContext(query: string, k: number = 5) {
    const queryEmbedding = await this.generateEmbedding(query);
    
    // Query Vertex AI Vector Search
    // Note: This is a simplified example
    // See OPENAI_VERTEXAI_SETUP.md for complete implementation
    const results = await this.queryVertexAI(queryEmbedding, k);

    return results.map((match: any) => ({
      text: match.metadata?.text || '',
      score: match.distance || 0,
      source: match.metadata?.source || 'unknown'
    }));
  }
  
  private async queryVertexAI(embedding: number[], k: number) {
    // Vertex AI query implementation
    // See OPENAI_VERTEXAI_SETUP.md for details
    // This requires proper Vertex AI SDK setup
    throw new Error('Vertex AI setup required - see OPENAI_VERTEXAI_SETUP.md');
  }

  async generateDietPlan(userQuery: string, userProfile: any) {
    // Retrieve relevant context
    const context = await this.retrieveContext(userQuery, 5);
    const contextText = context.map(c => c.text).join('\n\n');

    // Create prompt
    const systemPrompt = `You are a nutrition expert. Provide diet plans based ONLY on the provided context. 
    If information is not in the context, say so explicitly. Always cite sources.`;

    const userPrompt = `
Context from knowledge base:
${contextText}

User Profile:
- Profession: ${userProfile.profession}
- Dietary Preferences: ${JSON.stringify(userProfile.dietary_preferences)}
- Health Goals: ${JSON.stringify(userProfile.health_goals)}

User Request: ${userQuery}

Generate a personalized diet plan in JSON format with meals, nutritional info, and citations.
`;

    // Call LLM
    const completion = await this.openai.chat.completions.create({
      model: 'gpt-4',
      messages: [
        { role: 'system', content: systemPrompt },
        { role: 'user', content: userPrompt }
      ],
      temperature: 0.3,
      response_format: { type: 'json_object' }
    });

    return JSON.parse(completion.choices[0].message.content || '{}');
  }
}
```

### Create basic route

```typescript
// src/routes/diet-plan.routes.ts
import { Router } from 'express';
import { RAGService } from '../services/rag.service';

const router = Router();
const ragService = new RAGService();

router.post('/generate', async (req, res) => {
  try {
    await ragService.initialize();
    const { query, userProfile } = req.body;
    const dietPlan = await ragService.generateDietPlan(query, userProfile);
    res.json(dietPlan);
  } catch (error: any) {
    res.status(500).json({ error: error.message });
  }
});

export default router;
```

### Update server to use route

```typescript
// Add to src/server.ts
import dietPlanRouter from './routes/diet-plan.routes';

app.use('/api/diet-plans', dietPlanRouter);
```

## Step 5: Frontend Basic Setup (5 minutes)

### Create service

```typescript
// frontend/src/app/services/diet-plan.service.ts
import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class DietPlanService {
  private apiUrl = 'http://localhost:3000/api';

  constructor(private http: HttpClient) {}

  generateDietPlan(query: string, userProfile: any): Observable<any> {
    return this.http.post(`${this.apiUrl}/diet-plans/generate`, {
      query,
      userProfile
    });
  }
}
```

### Create basic component

```typescript
// frontend/src/app/components/diet-plan-generator/diet-plan-generator.component.ts
import { Component } from '@angular/core';
import { DietPlanService } from '../../services/diet-plan.service';

@Component({
  selector: 'app-diet-plan-generator',
  template: `
    <mat-card>
      <mat-card-header>
        <mat-card-title>Generate Diet Plan</mat-card-title>
      </mat-card-header>
      <mat-card-content>
        <button mat-raised-button color="primary" (click)="generatePlan()">
          Generate
        </button>
        <div *ngIf="dietPlan">
          <pre>{{ dietPlan | json }}</pre>
        </div>
      </mat-card-content>
    </mat-card>
  `
})
export class DietPlanGeneratorComponent {
  dietPlan: any;

  constructor(private dietPlanService: DietPlanService) {}

  generatePlan() {
    const userProfile = {
      profession: 'software_engineer',
      dietary_preferences: ['vegetarian'],
      health_goals: { primary: 'weight_loss' }
    };

    this.dietPlanService.generateDietPlan(
      'Generate a 7-day vegetarian diet plan for weight loss',
      userProfile
    ).subscribe(plan => {
      this.dietPlan = plan;
    });
  }
}
```

## Step 6: Test the Setup (5 minutes)

### Start backend

```bash
cd backend
npm run dev
```

### Start frontend

```bash
cd frontend
ng serve
```

### Test API

```bash
curl -X POST http://localhost:3000/api/diet-plans/generate \
  -H "Content-Type: application/json" \
  -d '{
    "query": "Generate a 7-day vegetarian diet plan",
    "userProfile": {
      "profession": "software_engineer",
      "dietary_preferences": ["vegetarian"],
      "health_goals": {"primary": "weight_loss"}
    }
  }'
```

## Step 7: Set Up Knowledge Base (Optional but Recommended)

### Create sample knowledge document

```bash
mkdir -p backend/knowledge_base
```

Create `backend/knowledge_base/sample_diet_guide.txt`:

```
Vegetarian Diet for Weight Loss

A vegetarian diet for weight loss should focus on:
- High protein sources: legumes, tofu, tempeh, quinoa
- Complex carbohydrates: whole grains, vegetables
- Healthy fats: avocados, nuts, seeds
- Calorie deficit: 500-750 calories below maintenance

Sample Meal Plan:
Breakfast: Oatmeal with berries and nuts (350 calories)
Lunch: Quinoa salad with vegetables and chickpeas (450 calories)
Dinner: Tofu stir-fry with brown rice (500 calories)
Snacks: Greek yogurt, fruits (200 calories)

Total: ~1500 calories per day
```

### Create ingestion script

```typescript
// scripts/ingest-knowledge.ts
import { Pinecone } from '@pinecone-database/pinecone';
import OpenAI from 'openai';
import * as fs from 'fs';

async function ingestKnowledge() {
  const pinecone = new Pinecone({ apiKey: process.env.PINECONE_API_KEY! });
  const openai = new OpenAI({ apiKey: process.env.OPENAI_API_KEY! });
  const index = pinecone.index('diet-knowledge-base');

  // Read document
  const text = fs.readFileSync('./knowledge_base/sample_diet_guide.txt', 'utf-8');
  
  // Split into chunks (simple approach)
  const chunks = text.split('\n\n').filter(chunk => chunk.trim().length > 0);
  
  // Create embeddings and store
  for (let i = 0; i < chunks.length; i++) {
    const embedding = await openai.embeddings.create({
      model: 'text-embedding-ada-002',
      input: chunks[i]
    });
    
    await index.upsert([{
      id: `chunk-${i}`,
      values: embedding.data[0].embedding,
      metadata: {
        text: chunks[i],
        source: 'sample_diet_guide.txt',
        chunk_index: i
      }
    }]);
  }
  
  console.log('Knowledge base ingested!');
}

ingestKnowledge();
```

Run it:
```bash
ts-node scripts/ingest-knowledge.ts
```

## Next Steps

1. ✅ Basic setup complete
2. Add authentication
3. Implement user profile management
4. Enhance RAG pipeline with re-ranking
5. Add response validation
6. Build complete UI
7. Add mobile support with Ionic

## Troubleshooting

### Backend won't start
- Check if port 3000 is available
- Verify environment variables are set
- Check TypeScript compilation errors

### Frontend won't compile
- Run `npm install` in frontend directory
- Check Angular version compatibility

### RAG not working
- Verify OpenAI API key is correct
- Check Vertex AI index endpoint is set up correctly
- Ensure Google Cloud credentials are configured
- Verify knowledge base is ingested to Vertex AI
- See OPENAI_VERTEXAI_SETUP.md for detailed troubleshooting

### Database connection issues
- Verify PostgreSQL is running
- Check DATABASE_URL in .env
- Test connection: `psql $DATABASE_URL`

## Resources

- See [DIET_PLAN_APP_DESIGN.md](./DIET_PLAN_APP_DESIGN.md) for complete architecture
- See [RAG_PIPELINE_IMPLEMENTATION.md](./RAG_PIPELINE_IMPLEMENTATION.md) for detailed RAG setup
- See [TECHNICAL_ARCHITECTURE.md](./TECHNICAL_ARCHITECTURE.md) for full implementation

---

**Congratulations!** You now have a basic working prototype. Continue with the full implementation following the detailed design documents.

