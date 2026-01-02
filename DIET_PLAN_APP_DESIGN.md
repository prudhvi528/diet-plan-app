# Diet Planning Application - Design Document

## Overview
A personalized diet planning application that uses LLM and RAG (Retrieval-Augmented Generation) to provide customized diet plans based on user profiles, preferences, and habits.

## Technology Stack

### Frontend
- **Framework**: Angular (latest version)
- **Language**: TypeScript
- **Styling**: HTML, SCSS
- **UI Components**: Angular Material Design
- **State Management**: NgRx or RxJS Services
- **Mobile**: Ionic or Capacitor for mobile deployment

### Backend
- **API Framework**: Node.js/Express or Python/FastAPI
- **LLM Integration**: OpenAI GPT-4 (primary choice)
- **Vector Database**: Vertex AI Vector Search (primary choice), or Pinecone/Weaviate/ChromaDB
- **Embeddings**: OpenAI text-embedding-ada-002 or text-embedding-3-small/large
- **Database**: PostgreSQL (user data) + Vector DB (knowledge base)
- **Authentication**: JWT or OAuth 2.0

### RAG Pipeline
- **Document Processing**: LangChain, LlamaIndex
- **Chunking Strategy**: Semantic chunking with overlap
- **Retrieval**: Hybrid search (semantic + keyword)
- **Re-ranking**: Cross-encoder models for better relevance

---

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        CLIENT LAYER                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Web App    │  │  Mobile App  │  │  Admin Panel │      │
│  │  (Angular)  │  │  (Ionic)      │  │  (Angular)   │      │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘      │
└─────────┼──────────────────┼──────────────────┼─────────────┘
          │                  │                  │
          └──────────────────┼──────────────────┘
                             │
┌────────────────────────────┼─────────────────────────────────┐
│                    API GATEWAY LAYER                          │
│  ┌──────────────────────────────────────────────────────┐   │
│  │         REST API / GraphQL (Express/FastAPI)         │   │
│  │  - Authentication & Authorization                     │   │
│  │  - Request Routing                                    │   │
│  │  - Rate Limiting                                      │   │
│  └───────────────────────┬──────────────────────────────┘   │
└──────────────────────────┼───────────────────────────────────┘
                           │
┌──────────────────────────┼───────────────────────────────────┐
│                    APPLICATION LAYER                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐       │
│  │   User       │  │   Diet Plan  │  │   RAG       │       │
│  │   Service    │  │   Service    │  │   Service   │       │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘       │
└─────────┼──────────────────┼──────────────────┼─────────────┘
          │                  │                  │
┌─────────┼──────────────────┼──────────────────┼─────────────┐
│                    DATA LAYER                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │  PostgreSQL  │  │  Vector DB   │  │  File Storage│      │
│  │  (User Data) │  │  (Knowledge) │  │  (Documents) │      │
│  └──────────────┘  └──────┬───────┘  └──────────────┘      │
└───────────────────────────┼──────────────────────────────────┘
                            │
┌───────────────────────────┼──────────────────────────────────┐
│                    EXTERNAL SERVICES                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   LLM API    │  │  Embeddings  │  │  Nutrition   │      │
│  │  (OpenAI/    │  │  API         │  │  API (opt.)  │      │
│  │   Claude)    │  │              │  │              │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└──────────────────────────────────────────────────────────────┘
```

---

## User Flow Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    USER JOURNEY FLOW                         │
└─────────────────────────────────────────────────────────────┘

1. REGISTRATION & ONBOARDING
   ┌─────────────┐
   │   Sign Up   │
   └──────┬──────┘
          │
   ┌──────▼──────────────────────────────────────┐
   │  Collect Basic Information                  │
   │  - Name, Age, Gender                        │
   │  - Email, Password                          │
   │  - Height, Weight, BMI                      │
   └──────┬──────────────────────────────────────┘
          │
   ┌──────▼──────────────────────────────────────┐
   │  Professional Details                       │
   │  - Profession/Job Type                      │
   │  - Work Schedule (9-5, Night Shift, etc.)   │
   │  - Activity Level at Work                   │
   └──────┬──────────────────────────────────────┘
          │
   ┌──────▼──────────────────────────────────────┐
   │  Lifestyle & Preferences                    │
   │  - Food Preferences (Veg/Non-veg/Vegan)     │
   │  - Allergies & Restrictions                 │
   │  - Cuisine Preferences                      │
   │  - Cooking Skill Level                      │
   └──────┬──────────────────────────────────────┘
          │
   ┌──────▼──────────────────────────────────────┐
   │  Fitness & Health                           │
   │  - Current Fitness Routine                  │
   │  - Exercise Frequency                       │
   │  - Health Goals (Weight Loss/Gain/Maintain) │
   │  - Medical Conditions                       │
   └──────┬──────────────────────────────────────┘
          │
   ┌──────▼──────────────────────────────────────┐
   │  Food Habits Analysis                       │
   │  - Meal Timing Preferences                  │
   │  - Snacking Habits                          │
   │  - Water Intake                             │
   │  - Eating Out Frequency                     │
   └──────┬──────────────────────────────────────┘
          │
   ┌──────▼──────────────────────────────────────┐
   │  Generate Initial Profile                   │
   │  (Store in PostgreSQL)                      │
   └──────┬──────────────────────────────────────┘
          │
          ▼
2. DIET PLAN GENERATION
   ┌─────────────────────────────────────────────┐
   │  User Requests Diet Plan                    │
   │  - Duration (7 days, 30 days, etc.)         │
   │  - Specific Goals (if any)                  │
   └──────┬──────────────────────────────────────┘
          │
   ┌──────▼──────────────────────────────────────┐
   │  RAG Pipeline Activation                    │
   │  (See RAG Flow Diagram Below)               │
   └──────┬──────────────────────────────────────┘
          │
   ┌──────▼──────────────────────────────────────┐
   │  Personalized Diet Plan Generated           │
   │  - Meal Plans                               │
   │  - Recipes                                  │
   │  - Nutritional Information                  │
   │  - Shopping Lists                           │
   └──────┬──────────────────────────────────────┘
          │
          ▼
3. INTERACTION & REFINEMENT
   ┌─────────────────────────────────────────────┐
   │  User Reviews Plan                          │
   └──────┬──────────────────────────────────────┘
          │
   ┌──────▼──────────────────────────────────────┐
   │  User Provides Feedback                     │
   │  - Likes/Dislikes                           │
   │  - Modifications Needed                     │
   │  - Questions                                │
   └──────┬──────────────────────────────────────┘
          │
   ┌──────▼──────────────────────────────────────┐
   │  Update User Profile                        │
   │  (Learning from interactions)               │
   └──────┬──────────────────────────────────────┘
          │
   ┌──────▼──────────────────────────────────────┐
   │  Refine Plan (Iterative)                    │
   └─────────────────────────────────────────────┘
```

---

## RAG Pipeline Flow

```
┌─────────────────────────────────────────────────────────────┐
│                    RAG PIPELINE FLOW                          │
└─────────────────────────────────────────────────────────────┘

STEP 1: QUERY UNDERSTANDING
┌─────────────────────────────────────┐
│  User Query/Request                 │
│  "I need a 7-day plan for weight    │
│   loss, I'm a software engineer     │
│   working night shifts"             │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│  Query Enhancement                  │
│  - Extract entities                 │
│  - Identify intent                  │
│  - Add user context from profile    │
└──────────────┬──────────────────────┘
               │
               ▼
STEP 2: CONTEXT RETRIEVAL
┌─────────────────────────────────────┐
│  Generate Query Embedding           │
│  (Using embedding model)            │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│  Vector Similarity Search            │
│  - Search in Vector DB              │
│  - Retrieve top K chunks            │
│  - Apply filters (diet type, etc.)  │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│  Hybrid Search (Optional)            │
│  - Combine semantic + keyword       │
│  - Re-rank results                  │
└──────────────┬──────────────────────┘
               │
               ▼
STEP 3: CONTEXT AUGMENTATION
┌─────────────────────────────────────┐
│  Retrieve User Profile              │
│  - Personal details                 │
│  - Preferences                      │
│  - Historical data                  │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│  Combine Contexts                    │
│  - Retrieved knowledge chunks       │
│  - User profile                     │
│  - Query intent                     │
└──────────────┬──────────────────────┘
               │
               ▼
STEP 4: LLM GENERATION
┌─────────────────────────────────────┐
│  Construct Prompt                   │
│  - System instructions              │
│  - Retrieved context                │
│  - User query                       │
│  - Output format constraints        │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│  LLM Call                           │
│  - Use GPT-4/Claude                 │
│  - Temperature: 0.3 (low)           │
│  - Max tokens: Controlled           │
└──────────────┬──────────────────────┘
               │
               ▼
STEP 5: HALLUCINATION PREVENTION
┌─────────────────────────────────────┐
│  Response Validation                │
│  - Fact-check against KB            │
│  - Verify nutritional data          │
│  - Check consistency                │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│  Citation & Source Attribution      │
│  - Link to source documents         │
│  - Confidence scores                │
└──────────────┬──────────────────────┘
               │
               ▼
STEP 6: RESPONSE FORMATTING
┌─────────────────────────────────────┐
│  Structure Response                 │
│  - Parse JSON/structured format     │
│  - Format for UI display            │
│  - Add metadata                     │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│  Return to User                      │
│  - Diet plan                        │
│  - Recipes                          │
│  - Nutritional breakdown            │
└─────────────────────────────────────┘
```

---

## Knowledge Base Structure

### Document Categories

1. **Nutritional Science**
   - Macronutrients (proteins, carbs, fats)
   - Micronutrients (vitamins, minerals)
   - Calorie calculations
   - Metabolic processes

2. **Diet Plans & Patterns**
   - Weight loss diets
   - Weight gain diets
   - Maintenance diets
   - Special diets (Keto, Mediterranean, etc.)

3. **Profession-Specific Guidelines**
   - Desk jobs (sedentary)
   - Physical labor
   - Night shifts
   - Traveling professionals

4. **Recipe Database**
   - Recipes with nutritional info
   - Cooking instructions
   - Ingredient substitutions
   - Meal prep guides

5. **Health & Medical**
   - Dietary restrictions
   - Allergies
   - Medical conditions
   - Drug-food interactions

6. **Cultural & Preference-Based**
   - Regional cuisines
   - Vegetarian/Vegan options
   - Religious dietary laws

### Chunking Strategy

- **Size**: 500-1000 tokens per chunk
- **Overlap**: 100-200 tokens
- **Metadata**: 
  - Document type
  - Category
  - Tags (profession, diet-type, etc.)
  - Source URL/reference

---

## Hallucination Prevention Strategies

### 1. **Strict Prompt Engineering**
```
System Prompt Template:
"You are a nutrition expert. Only provide information that is 
supported by the provided context. If information is not in 
the context, explicitly state 'I don't have that information 
in my knowledge base.' Always cite sources."
```

### 2. **Response Validation**
- Cross-reference generated content with retrieved chunks
- Verify nutritional values against trusted databases
- Check for contradictions

### 3. **Structured Output**
- Use JSON schema for responses
- Enforce required fields
- Validate against schema before returning

### 4. **Confidence Scoring**
- Assign confidence scores to each claim
- Flag low-confidence responses
- Request clarification for ambiguous queries

### 5. **Source Attribution**
- Always include source references
- Link to original documents
- Show retrieval confidence scores

### 6. **Temperature Control**
- Use low temperature (0.1-0.3) for factual responses
- Higher temperature only for creative suggestions

### 7. **Post-Processing Checks**
- Validate nutritional calculations
- Check for impossible combinations
- Verify meal timing logic

---

## Database Schema

### User Profile
```sql
users (
  id UUID PRIMARY KEY,
  email VARCHAR UNIQUE,
  password_hash VARCHAR,
  created_at TIMESTAMP,
  updated_at TIMESTAMP
)

user_profiles (
  user_id UUID REFERENCES users(id),
  name VARCHAR,
  age INTEGER,
  gender VARCHAR,
  height_cm DECIMAL,
  weight_kg DECIMAL,
  bmi DECIMAL,
  profession VARCHAR,
  work_schedule JSONB, -- {type: "night_shift", hours: [22, 6]}
  activity_level VARCHAR,
  health_goals JSONB, -- {primary: "weight_loss", target: 5}
  medical_conditions TEXT[],
  allergies TEXT[],
  dietary_restrictions TEXT[],
  updated_at TIMESTAMP
)

user_preferences (
  user_id UUID REFERENCES users(id),
  food_preferences JSONB, -- {type: "vegetarian", cuisines: ["indian", "mediterranean"]}
  cooking_skill_level VARCHAR,
  meal_timing_preferences JSONB,
  snacking_habits JSONB,
  water_intake_goal INTEGER,
  eating_out_frequency VARCHAR
)

diet_plans (
  id UUID PRIMARY KEY,
  user_id UUID REFERENCES users(id),
  plan_type VARCHAR, -- "7_day", "30_day", "custom"
  start_date DATE,
  end_date DATE,
  goals JSONB,
  meals JSONB, -- Structured meal plan
  generated_at TIMESTAMP,
  status VARCHAR -- "active", "completed", "paused"
)

user_feedback (
  id UUID PRIMARY KEY,
  user_id UUID REFERENCES users(id),
  diet_plan_id UUID REFERENCES diet_plans(id),
  meal_id UUID,
  rating INTEGER,
  feedback_text TEXT,
  likes TEXT[],
  dislikes TEXT[],
  created_at TIMESTAMP
)
```

---

## API Endpoints

### Authentication
- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `POST /api/auth/refresh` - Refresh token

### User Profile
- `GET /api/user/profile` - Get user profile
- `PUT /api/user/profile` - Update user profile
- `POST /api/user/preferences` - Update preferences

### Diet Plans
- `POST /api/diet-plans/generate` - Generate new plan
- `GET /api/diet-plans/:id` - Get specific plan
- `GET /api/diet-plans` - List user's plans
- `PUT /api/diet-plans/:id` - Update plan
- `POST /api/diet-plans/:id/refine` - Refine existing plan

### Feedback
- `POST /api/feedback` - Submit feedback
- `GET /api/feedback/:planId` - Get feedback for plan

### Knowledge Base (Admin)
- `POST /api/admin/kb/upload` - Upload documents
- `GET /api/admin/kb/documents` - List documents
- `DELETE /api/admin/kb/documents/:id` - Delete document

---

## Angular Application Structure

```
src/
├── app/
│   ├── core/
│   │   ├── services/
│   │   │   ├── auth.service.ts
│   │   │   ├── diet-plan.service.ts
│   │   │   ├── user-profile.service.ts
│   │   │   └── api.service.ts
│   │   ├── guards/
│   │   │   └── auth.guard.ts
│   │   └── interceptors/
│   │       └── auth.interceptor.ts
│   ├── features/
│   │   ├── onboarding/
│   │   │   ├── components/
│   │   │   │   ├── basic-info/
│   │   │   │   ├── professional-details/
│   │   │   │   ├── preferences/
│   │   │   │   └── fitness-habits/
│   │   │   └── onboarding.module.ts
│   │   ├── dashboard/
│   │   │   ├── components/
│   │   │   │   ├── plan-overview/
│   │   │   │   ├── meal-card/
│   │   │   │   └── nutrition-summary/
│   │   │   └── dashboard.module.ts
│   │   ├── diet-plan/
│   │   │   ├── components/
│   │   │   │   ├── plan-generator/
│   │   │   │   ├── meal-details/
│   │   │   │   ├── recipe-view/
│   │   │   │   └── shopping-list/
│   │   │   └── diet-plan.module.ts
│   │   └── profile/
│   │       ├── components/
│   │       │   ├── profile-edit/
│   │       │   └── preferences-edit/
│   │       └── profile.module.ts
│   ├── shared/
│   │   ├── components/
│   │   │   ├── loading-spinner/
│   │   │   ├── error-message/
│   │   │   └── confirmation-dialog/
│   │   ├── models/
│   │   │   ├── user.model.ts
│   │   │   ├── diet-plan.model.ts
│   │   │   └── meal.model.ts
│   │   └── pipes/
│   ├── app-routing.module.ts
│   ├── app.component.ts
│   └── app.module.ts
├── assets/
│   ├── images/
│   └── icons/
├── environments/
│   ├── environment.ts
│   └── environment.prod.ts
└── styles/
    ├── _variables.scss
    ├── _mixins.scss
    └── styles.scss
```

---

## Implementation Phases

### Phase 1: Foundation (Weeks 1-2)
- [ ] Set up Angular project with Material Design
- [ ] Set up backend API structure
- [ ] Implement authentication
- [ ] Create database schema
- [ ] Basic user profile management

### Phase 2: Knowledge Base Setup (Weeks 3-4)
- [ ] Set up vector database
- [ ] Create document ingestion pipeline
- [ ] Implement chunking and embedding
- [ ] Build knowledge base with initial documents
- [ ] Test retrieval accuracy

### Phase 3: RAG Pipeline (Weeks 5-6)
- [ ] Implement query processing
- [ ] Build retrieval system
- [ ] Integrate LLM API
- [ ] Add response validation
- [ ] Implement citation system

### Phase 4: Diet Plan Generation (Weeks 7-8)
- [ ] Build diet plan generation logic
- [ ] Create meal planning algorithms
- [ ] Implement personalization engine
- [ ] Add nutritional calculations
- [ ] Generate shopping lists

### Phase 5: UI Development (Weeks 9-10)
- [ ] Build onboarding flow
- [ ] Create dashboard
- [ ] Design meal plan UI
- [ ] Implement recipe viewer
- [ ] Add feedback mechanisms

### Phase 6: Mobile & Polish (Weeks 11-12)
- [ ] Set up Ionic/Capacitor
- [ ] Optimize for mobile
- [ ] Add push notifications
- [ ] Performance optimization
- [ ] Testing & bug fixes

---

## Key Considerations

### Personalization
1. **User Profiling**: Continuously update user profile based on interactions
2. **Preference Learning**: Track likes/dislikes and adjust recommendations
3. **Context Awareness**: Consider time of day, season, location
4. **Adaptive Plans**: Modify plans based on user progress and feedback

### Scalability
- Use caching for frequently accessed data
- Implement rate limiting
- Consider CDN for static assets
- Use message queues for async processing

### Security
- Encrypt sensitive health data
- Implement proper authentication
- Use HTTPS everywhere
- Regular security audits

### Compliance
- HIPAA compliance (if handling medical data)
- GDPR compliance for user data
- Food safety regulations
- Nutritional labeling requirements

---

## Technology Choices

### LLM Provider: OpenAI
- **Model**: GPT-4 or GPT-4 Turbo for diet plan generation
- **Embeddings**: text-embedding-ada-002 or text-embedding-3-small/large
- **Benefits**: 
  - High quality responses
  - Structured output support (JSON mode)
  - Reliable API
  - Good documentation
- **API Endpoint**: https://api.openai.com/v1

### Vector Database: Vertex AI Vector Search
- **Service**: Google Cloud Vertex AI Vector Search (formerly Matching Engine)
- **Benefits**:
  - Scalable and managed service
  - Low latency
  - Integration with Google Cloud ecosystem
  - Built-in filtering and metadata support
- **Alternative**: Pinecone, Weaviate, or ChromaDB for simpler setup

## Next Steps

1. ✅ **LLM Provider**: OpenAI (selected)
2. ✅ **Vector Database**: Vertex AI Vector Search (selected)
3. **Set up Google Cloud Project** and enable Vertex AI API
4. **Set up OpenAI API key** and account
5. **Gather initial knowledge base documents**
6. **Set up development environment**
7. **Create detailed wireframes for UI**
8. **Define success metrics**

---

## Resources & Tools

- **LangChain**: RAG framework
- **LlamaIndex**: Data framework for LLM apps
- **Angular Material**: UI components
- **Ionic**: Mobile framework
- **PostgreSQL**: Relational database
- **Vertex AI Vector Search**: Vector database (primary)
- **OpenAI API**: LLM (GPT-4) and embeddings (text-embedding-ada-002)
- **Google Cloud Platform**: For Vertex AI services

