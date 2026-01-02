# Flow Diagrams - Diet Planning Application

## Complete System Flow

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         USER INTERACTION FLOW                            │
└─────────────────────────────────────────────────────────────────────────┘

                    ┌──────────────┐
                    │   User Opens │
                    │     App      │
                    └──────┬───────┘
                           │
                    ┌──────▼──────────────┐
                    │  Authentication    │
                    │  (Login/Register)  │
                    └──────┬──────────────┘
                           │
                    ┌──────▼──────────────────────┐
                    │  Onboarding Flow            │
                    │  ┌──────────────────────┐   │
                    │  │ Step 1: Basic Info   │   │
                    │  │ - Name, Age, Gender  │   │
                    │  │ - Height, Weight     │   │
                    │  └──────────┬───────────┘   │
                    │             │                │
                    │  ┌──────────▼───────────┐   │
                    │  │ Step 2: Profession   │   │
                    │  │ - Job Type           │   │
                    │  │ - Work Schedule      │   │
                    │  └──────────┬───────────┘   │
                    │             │                │
                    │  ┌──────────▼───────────┐   │
                    │  │ Step 3: Preferences  │   │
                    │  │ - Food Preferences   │   │
                    │  │ - Allergies          │   │
                    │  └──────────┬───────────┘   │
                    │             │                │
                    │  ┌──────────▼───────────┐   │
                    │  │ Step 4: Fitness      │   │
                    │  │ - Exercise Routine   │   │
                    │  │ - Health Goals       │   │
                    │  └──────────┬───────────┘   │
                    │             │                │
                    │  ┌──────────▼───────────┐   │
                    │  │ Step 5: Food Habits  │   │
                    │  │ - Meal Timing        │   │
                    │  │ - Snacking Habits    │   │
                    │  └──────────┬───────────┘   │
                    └─────────────┼────────────────┘
                                  │
                    ┌─────────────▼────────────────┐
                    │  Profile Saved to Database   │
                    └─────────────┬────────────────┘
                                  │
                    ┌─────────────▼────────────────┐
                    │      Dashboard View          │
                    │  ┌────────────────────────┐  │
                    │  │  Generate Diet Plan    │  │
                    │  │  View Past Plans      │  │
                    │  │  Edit Profile         │  │
                    │  └────────────────────────┘  │
                    └─────────────┬────────────────┘
                                  │
                    ┌─────────────▼────────────────┐
                    │  User Clicks "Generate Plan" │
                    └─────────────┬────────────────┘
                                  │
                    ┌─────────────▼────────────────┐
                    │    RAG Pipeline Activated    │
                    │    (See RAG Flow Below)      │
                    └─────────────┬────────────────┘
                                  │
                    ┌─────────────▼────────────────┐
                    │   Diet Plan Generated        │
                    │   - Meal Plans               │
                    │   - Recipes                  │
                    │   - Nutritional Info         │
                    │   - Shopping List             │
                    └─────────────┬────────────────┘
                                  │
                    ┌─────────────▼────────────────┐
                    │   User Reviews Plan          │
                    │   - Likes/Dislikes           │
                    │   - Provides Feedback        │
                    └─────────────┬────────────────┘
                                  │
                    ┌─────────────▼────────────────┐
                    │   Profile Updated            │
                    │   (Learning from feedback)   │
                    └──────────────────────────────┘
```

## RAG Pipeline Detailed Flow

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         RAG PIPELINE FLOW                                │
└─────────────────────────────────────────────────────────────────────────┘

STEP 1: QUERY RECEIVED
┌─────────────────────────────────────┐
│  User Query:                         │
│  "I need a 7-day plan for weight    │
│   loss, I'm a software engineer      │
│   working night shifts"              │
└──────────────┬──────────────────────┘
               │
               ▼
STEP 2: QUERY ENHANCEMENT
┌─────────────────────────────────────┐
│  Extract Entities:                   │
│  - Duration: 7 days                  │
│  - Goal: weight loss                 │
│  - Profession: software engineer     │
│  - Schedule: night shifts           │
│                                      │
│  Retrieve User Profile:              │
│  - Dietary preferences               │
│  - Allergies                         │
│  - Historical preferences            │
└──────────────┬──────────────────────┘
               │
               ▼
STEP 3: EMBEDDING GENERATION
┌─────────────────────────────────────┐
│  Enhanced Query:                     │
│  "7-day vegetarian diet plan for    │
│   weight loss, night shift worker,   │
│   software engineer, no allergies"  │
│                                      │
│  Generate Embedding Vector          │
│  (1536 dimensions)                  │
└──────────────┬──────────────────────┘
               │
               ▼
STEP 4: VECTOR SEARCH
┌─────────────────────────────────────┐
│  Query Vector DB (Pinecone)         │
│  - Cosine similarity search         │
│  - Top K retrieval (K=10)           │
│  - Apply filters:                   │
│    * Diet type: vegetarian          │
│    * Goal: weight loss              │
│    * Profession: desk job           │
└──────────────┬──────────────────────┘
               │
               ▼
STEP 5: HYBRID SEARCH (Optional)
┌─────────────────────────────────────┐
│  Combine Results:                    │
│  - Semantic search results          │
│  - Keyword search (BM25) results    │
│                                      │
│  Re-rank with Cross-Encoder:         │
│  - Better relevance scoring         │
│  - Top 5 chunks selected            │
└──────────────┬──────────────────────┘
               │
               ▼
STEP 6: CONTEXT AUGMENTATION
┌─────────────────────────────────────┐
│  Combine Contexts:                   │
│  ┌──────────────────────────────┐   │
│  │ Retrieved Knowledge Chunks   │   │
│  │ - Nutrition guidelines        │   │
│  │ - Meal planning strategies    │   │
│  │ - Night shift diet tips       │   │
│  └──────────────────────────────┘   │
│  ┌──────────────────────────────┐   │
│  │ User Profile Data            │   │
│  │ - Preferences                │   │
│  │ - Restrictions               │   │
│  │ - Goals                       │   │
│  └──────────────────────────────┘   │
└──────────────┬──────────────────────┘
               │
               ▼
STEP 7: PROMPT CONSTRUCTION
┌─────────────────────────────────────┐
│  System Prompt:                      │
│  "You are a nutrition expert.        │
│   Only use information from context. │
│   Cite sources. Avoid hallucination."│
│                                      │
│  Context: [Retrieved chunks]         │
│  User Profile: [User data]           │
│  User Query: [Original query]        │
└──────────────┬──────────────────────┘
               │
               ▼
STEP 8: LLM GENERATION
┌─────────────────────────────────────┐
│  Call LLM (GPT-4/Claude):           │
│  - Temperature: 0.3 (low)           │
│  - Max tokens: 2000                 │
│  - Response format: JSON            │
│                                      │
│  Generate:                           │
│  - Meal plans                        │
│  - Recipes                           │
│  - Nutritional breakdown             │
│  - Citations                         │
└──────────────┬──────────────────────┘
               │
               ▼
STEP 9: VALIDATION
┌─────────────────────────────────────┐
│  Validate Response:                  │
│  ┌──────────────────────────────┐    │
│  │ ✓ JSON structure valid       │    │
│  │ ✓ Nutritional values checked │    │
│  │ ✓ Citations verified         │    │
│  │ ✓ Claims match context       │    │
│  │ ✓ No contradictions          │    │
│  └──────────────────────────────┘    │
└──────────────┬──────────────────────┘
               │
               ▼
STEP 10: RESPONSE FORMATTING
┌─────────────────────────────────────┐
│  Format for UI:                      │
│  - Structure meal data               │
│  - Add metadata                      │
│  - Include confidence scores         │
│  - Prepare citations                 │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│  Return to User                      │
│  - Personalized diet plan            │
│  - Source references                 │
│  - Confidence indicators             │
└─────────────────────────────────────┘
```

## Data Flow Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         DATA FLOW DIAGRAM                                │
└─────────────────────────────────────────────────────────────────────────┘

FRONTEND (Angular)
┌─────────────────────────────────────┐
│  User Input                          │
│  - Profile data                      │
│  - Diet plan request                │
│  - Feedback                          │
└──────────────┬──────────────────────┘
               │ HTTP/REST
               ▼
API GATEWAY (Express/FastAPI)
┌─────────────────────────────────────┐
│  - Authentication                    │
│  - Request validation                │
│  - Rate limiting                     │
└──────────────┬──────────────────────┘
               │
               ├──────────────────────┐
               │                      │
               ▼                      ▼
    ┌──────────────────┐    ┌──────────────────┐
    │  User Service    │    │  RAG Service     │
    │  - Profile CRUD  │    │  - Query process │
    │  - Preferences   │    │  - LLM call      │
    └────────┬─────────┘    └────────┬─────────┘
             │                      │
             │                      │
             ▼                      ▼
    ┌──────────────────┐    ┌──────────────────┐
    │  PostgreSQL      │    │  Vector DB       │
    │  - User data     │    │  - Knowledge     │
    │  - Profiles      │    │  - Embeddings    │
    │  - Plans         │    │                  │
    └──────────────────┘    └────────┬─────────┘
                                     │
                                     ▼
                            ┌──────────────────┐
                            │  LLM API         │
                            │  (OpenAI/Claude) │
                            └──────────────────┘
```

## Knowledge Base Ingestion Flow

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    KNOWLEDGE BASE INGESTION FLOW                          │
└─────────────────────────────────────────────────────────────────────────┘

┌──────────────────────┐
│  Source Documents    │
│  - PDF files         │
│  - Text files        │
│  - Web articles      │
│  - Research papers   │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  Document Loader     │
│  - Parse format      │
│  - Extract text      │
│  - Extract metadata  │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  Text Splitter      │
│  - Chunk size: 1000 │
│  - Overlap: 200     │
│  - Preserve context │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  Metadata Addition   │
│  - Document type     │
│  - Category          │
│  - Tags              │
│  - Source URL        │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  Embedding Generator│
│  - OpenAI embeddings │
│  - 1536 dimensions   │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  Vector Database     │
│  - Store vectors     │
│  - Store metadata    │
│  - Index for search  │
└──────────────────────┘
```

## User Feedback Loop

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         FEEDBACK LOOP                                     │
└─────────────────────────────────────────────────────────────────────────┘

┌──────────────────────┐
│  User Reviews Plan   │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  Collect Feedback    │
│  - Likes             │
│  - Dislikes          │
│  - Ratings           │
│  - Comments          │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  Analyze Feedback    │
│  - Extract patterns  │
│  - Identify trends   │
│  - Update preferences│
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  Update User Profile │
│  - Preference scores │
│  - Avoidance list    │
│  - Preference list   │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  Refine Next Plan    │
│  - Use updated       │
│    preferences       │
│  - Avoid disliked    │
│    items             │
│  - Prioritize liked  │
│    items             │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  Improved Plan       │
│  (Better match)      │
└──────────────────────┘
```

## Error Handling Flow

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         ERROR HANDLING FLOW                               │
└─────────────────────────────────────────────────────────────────────────┘

┌──────────────────────┐
│  Request Received    │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  Try Process         │
└──────────┬───────────┘
           │
           ├───────────────┐
           │               │
           ▼               ▼
    ┌──────────┐    ┌──────────┐
    │ Success  │    │  Error   │
    └────┬─────┘    └────┬─────┘
         │               │
         │               ▼
         │      ┌──────────────────┐
         │      │  Error Type?     │
         │      └────┬──────────────┘
         │           │
         │      ┌────┴────────────────────┐
         │      │                          │
         │      ▼                          ▼
         │  ┌──────────┐            ┌──────────┐
         │  │ Retryable│            │ Fatal    │
         │  │ Error    │            │ Error    │
         │  └────┬─────┘            └────┬─────┘
         │       │                       │
         │       ▼                       ▼
         │  ┌──────────┐            ┌──────────┐
         │  │ Retry    │            │ Log &    │
         │  │ (3x max) │            │ Return   │
         │  └────┬─────┘            │ Error    │
         │       │                  └──────────┘
         │       │
         │       └──────────┐
         │                  │
         └──────────────────┘
                  │
                  ▼
         ┌──────────────────┐
         │  Return Response │
         └──────────────────┘
```

## Mobile App Flow

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         MOBILE APP FLOW                                   │
└─────────────────────────────────────────────────────────────────────────┘

┌──────────────────────┐
│  App Launch          │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  Check Auth          │
│  - Token valid?      │
│  - Refresh if needed │
└──────────┬───────────┘
           │
           ├───────────────┐
           │               │
           ▼               ▼
    ┌──────────┐    ┌──────────┐
    │ Logged In│    │ Not Auth │
    └────┬─────┘    └────┬──────┘
         │               │
         │               ▼
         │      ┌──────────────────┐
         │      │  Login/Register  │
         │      └────┬─────────────┘
         │           │
         │           ▼
         │      ┌──────────────────┐
         │      │  Onboarding     │
         │      └────┬─────────────┘
         │           │
         └───────────┘
                  │
                  ▼
         ┌──────────────────┐
         │  Main Dashboard  │
         │  - Current Plan  │
         │  - Quick Actions  │
         │  - Notifications  │
         └──────────┬───────┘
                    │
         ┌──────────┴──────────┐
         │                     │
         ▼                     ▼
┌──────────────┐      ┌──────────────┐
│ View Plan    │      │ Generate New │
│ - Meals      │      │ Plan         │
│ - Recipes    │      │              │
│ - Shopping   │      │              │
└──────────────┘      └──────────────┘
```

These diagrams provide a visual representation of all major flows in the application. Use them as reference when implementing the system.

