# Diet Planning Application - Complete Design & Implementation Guide

## 📋 Overview

This repository contains comprehensive design documents, architecture specifications, and implementation guides for building a personalized diet planning application using LLM and RAG (Retrieval-Augmented Generation) technology.

## 🎯 Project Goals

- Create a mobile and web application for personalized diet plans
- Use LLM and Knowledge Bases to provide accurate, personalized recommendations
- Implement RAG pipeline to avoid hallucination
- Understand user food habits, fitness habits, and interests
- Provide suggestions based on profession, timings, and personal details

## 📚 Documentation Structure

### 1. [DIET_PLAN_APP_DESIGN.md](./DIET_PLAN_APP_DESIGN.md)
   - Complete system architecture
   - User flow diagrams
   - RAG pipeline flow
   - Knowledge base structure
   - Hallucination prevention strategies
   - Database schema
   - API endpoints
   - Angular application structure
   - Implementation phases

### 2. [RAG_PIPELINE_IMPLEMENTATION.md](./RAG_PIPELINE_IMPLEMENTATION.md)
   - Detailed RAG pipeline implementation
   - Document ingestion pipeline
   - Query processing & retrieval
   - Prompt engineering
   - Response validation
   - Code examples (Python & TypeScript)
   - Hybrid search implementation
   - Monitoring & evaluation

### 3. [TECHNICAL_ARCHITECTURE.md](./TECHNICAL_ARCHITECTURE.md)
   - Frontend architecture (Angular)
   - Backend architecture (Node.js/Python)
   - Database setup
   - Vector database configuration
   - Testing strategy
   - Deployment guide
   - Performance optimization
   - Security considerations

## 🛠️ Technology Stack

### Frontend
- **Framework**: Angular (latest)
- **Language**: TypeScript
- **Styling**: HTML, SCSS
- **UI Components**: Angular Material Design
- **State Management**: NgRx
- **Mobile**: Ionic/Capacitor

### Backend
- **API**: Node.js/Express or Python/FastAPI
- **LLM**: OpenAI GPT-4 Turbo (primary)
- **Vector Database**: Vertex AI Vector Search (primary)
- **Embeddings**: OpenAI text-embedding-ada-002
- **Database**: PostgreSQL
- **Authentication**: JWT

### RAG Pipeline
- **Framework**: LangChain or LlamaIndex
- **Chunking**: Semantic chunking with overlap
- **Retrieval**: Hybrid search (semantic + keyword)
- **Re-ranking**: Cross-encoder models

## 🚀 Quick Start

### Prerequisites
- Node.js 18+ or Python 3.9+
- PostgreSQL 15+
- Angular CLI
- **OpenAI API key** (for GPT-4 and embeddings)
- **Google Cloud account** with Vertex AI enabled
- Google Cloud SDK (`gcloud`) installed

### Setup Steps

1. **Clone and navigate to project**
   ```bash
   cd diet-plan-app
   ```

2. **Set up Frontend (Angular)**
   ```bash
   ng new diet-plan-frontend --routing --style=scss
   cd diet-plan-frontend
   ng add @angular/material
   npm install @ngrx/store @ngrx/effects
   ```

3. **Set up Backend**
   ```bash
   # Node.js option
   mkdir backend && cd backend
   npm init -y
   npm install express cors helmet
   npm install @pinecone-database/pinecone openai
   
   # OR Python option
   mkdir backend && cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install fastapi uvicorn
   pip install langchain openai pinecone-client
   ```

4. **Set up Database**
   ```bash
   # Run PostgreSQL migrations
   psql -U postgres -d dietplan -f migrations/001_create_tables.sql
   ```

5. **Configure Environment Variables**
   ```bash
   # Create .env file
   OPENAI_API_KEY=your-key
   GOOGLE_CLOUD_PROJECT=your-project-id
   GOOGLE_APPLICATION_CREDENTIALS=./key.json
   DATABASE_URL=postgresql://user:pass@localhost/dietplan
   ```
   
   **Important**: See [OPENAI_VERTEXAI_SETUP.md](./OPENAI_VERTEXAI_SETUP.md) for complete setup instructions for OpenAI and Vertex AI.

6. **Set up Vertex AI Vector Search**
   ```bash
   # Follow detailed guide
   # See OPENAI_VERTEXAI_SETUP.md for complete instructions
   
   # Run knowledge base ingestion script (after Vertex AI setup)
   python scripts/setup_knowledge_base.py
   ```

## 📊 Key Features

### 1. Personalized Onboarding
- Collect user details (profession, timings, personal info)
- Understand food habits and preferences
- Capture fitness habits and interests
- Store comprehensive user profile

### 2. Intelligent Diet Plan Generation
- RAG-based plan generation
- Context-aware recommendations
- Profession-specific adaptations
- Preference-based meal selection

### 3. Hallucination Prevention
- Strict prompt engineering
- Response validation
- Source attribution
- Confidence scoring
- Post-processing checks

### 4. Interactive Refinement
- User feedback collection
- Preference learning
- Plan adaptation
- Iterative improvement

## 🔄 RAG Pipeline Flow

```
User Query → Query Enhancement → Vector Search → Context Retrieval 
→ Prompt Construction → LLM Generation → Validation → Response
```

## 📱 Application Flow

1. **Registration & Onboarding**
   - Basic information
   - Professional details
   - Lifestyle preferences
   - Fitness & health
   - Food habits

2. **Diet Plan Generation**
   - User requests plan
   - RAG pipeline activation
   - Personalized plan generation
   - Plan presentation

3. **Interaction & Refinement**
   - User reviews plan
   - Provides feedback
   - Profile updates
   - Plan refinement

## 🎨 UI/UX Considerations

- **Material Design**: Modern, accessible interface
- **Responsive**: Works on mobile and web
- **Progressive**: Loads content progressively
- **Interactive**: Real-time feedback and updates
- **Accessible**: WCAG 2.1 compliant

## 🔒 Security & Privacy

- Encrypted health data
- Secure authentication
- HTTPS everywhere
- GDPR compliance
- HIPAA considerations (if applicable)

## 📈 Performance Optimization

- Caching strategies
- Async processing
- CDN for static assets
- Database indexing
- Vector DB optimization

## 🧪 Testing

- Unit tests for services
- Integration tests for API
- E2E tests for critical flows
- RAG pipeline evaluation
- User acceptance testing

## 📦 Deployment

- Docker containerization
- Kubernetes orchestration (optional)
- CI/CD pipeline
- Environment management
- Monitoring & logging

## 📝 Next Steps

1. Choose specific LLM provider
2. Select vector database
3. Gather knowledge base documents
4. Set up development environment
5. Create detailed wireframes
6. Define success metrics
7. Start Phase 1 implementation

## 🤝 Contributing

This is a design and implementation guide. To contribute:

1. Review the design documents
2. Follow the architecture patterns
3. Implement according to specifications
4. Add tests for new features
5. Update documentation

## 📄 License

This is a design document repository. License terms depend on your project requirements.

## 🔗 Resources

- [Angular Documentation](https://angular.io/docs)
- [Angular Material](https://material.angular.io/)
- [LangChain Documentation](https://python.langchain.com/)
- [Vertex AI Vector Search Guide](https://cloud.google.com/vertex-ai/docs/matching-engine/overview)
- [OpenAI API Reference](https://platform.openai.com/docs)
- [OpenAI + Vertex AI Setup Guide](./OPENAI_VERTEXAI_SETUP.md)

## 📧 Support

For questions or clarifications about the design, please refer to the detailed documents in this repository.

---

**Note**: This is a comprehensive design document. Implementation should follow the phases outlined in the design document, starting with Phase 1: Foundation.

