# RAG Pipeline Implementation Guide

## Overview
This document provides detailed implementation steps for building the RAG (Retrieval-Augmented Generation) pipeline for the diet planning application.

## Architecture Components

### 1. Document Ingestion Pipeline

```python
# Example using LangChain with OpenAI and Vertex AI
from langchain.document_loaders import PyPDFLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from google.cloud import aiplatform
from openai import OpenAI

class DocumentIngestion:
    def __init__(self, openai_api_key, gcp_project, region="us-central1"):
        self.openai_client = OpenAI(api_key=openai_api_key)
        self.embeddings = OpenAIEmbeddings(openai_api_key=openai_api_key)
        aiplatform.init(project=gcp_project, location=region)
        
    def load_documents(self, file_paths):
        """Load documents from various sources"""
        documents = []
        for path in file_paths:
            if path.endswith('.pdf'):
                loader = PyPDFLoader(path)
            elif path.endswith('.txt'):
                loader = TextLoader(path)
            docs = loader.load()
            documents.extend(docs)
        return documents
    
    def chunk_documents(self, documents, chunk_size=1000, chunk_overlap=200):
        """Split documents into chunks with overlap"""
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len,
        )
        chunks = text_splitter.split_documents(documents)
        return chunks
    
    def add_metadata(self, chunks, metadata_fields):
        """Add metadata to chunks for filtering"""
        for i, chunk in enumerate(chunks):
            chunk.metadata.update(metadata_fields)
            chunk.metadata['chunk_id'] = i
        return chunks
    
    def embed_and_store_vertex_ai(self, chunks, index_endpoint_name, deployed_index_id):
        """Create embeddings and store in Vertex AI Vector Search"""
        from google.cloud import storage
        import json
        
        # Generate embeddings
        embeddings = []
        metadata_list = []
        for chunk in chunks:
            embedding = self.embeddings.embed_query(chunk.page_content)
            embeddings.append(embedding)
            metadata_list.append({
                "id": chunk.metadata.get("chunk_id", ""),
                "text": chunk.page_content,
                "source": chunk.metadata.get("source", "unknown"),
                "category": chunk.metadata.get("category", "general")
            })
        
        # Upload to GCS (required for Vertex AI)
        storage_client = storage.Client()
        bucket = storage_client.bucket("diet-plan-embeddings")
        blob = bucket.blob("embeddings/data.json")
        blob.upload_from_string(
            json.dumps([{
                "id": meta["id"],
                "embedding": emb,
                "metadata": meta
            } for emb, meta in zip(embeddings, metadata_list)]),
            content_type="application/json"
        )
        
        # Create and deploy index (one-time setup)
        # This would typically be done separately
        return f"gs://diet-plan-embeddings/embeddings/data.json"
```

### 2. Query Processing & Retrieval

```python
from langchain.llms import OpenAI
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate

class RAGQueryProcessor:
    def __init__(self, vectorstore, llm):
        self.vectorstore = vectorstore
        self.llm = llm
        
    def enhance_query(self, user_query, user_profile):
        """Enhance query with user context"""
        enhanced_query = f"""
        User Profile:
        - Profession: {user_profile.get('profession')}
        - Work Schedule: {user_profile.get('work_schedule')}
        - Dietary Preferences: {user_profile.get('dietary_preferences')}
        - Health Goals: {user_profile.get('health_goals')}
        - Allergies: {user_profile.get('allergies')}
        
        User Query: {user_query}
        
        Generate a personalized diet plan based on the above information.
        """
        return enhanced_query
    
    def retrieve_context(self, query, k=5, filters=None):
        """Retrieve relevant chunks from vector database"""
        if filters:
            results = self.vectorstore.similarity_search_with_score(
                query,
                k=k,
                filter=filters
            )
        else:
            results = self.vectorstore.similarity_search_with_score(query, k=k)
        return results
    
    def rerank_results(self, results, query):
        """Re-rank results using cross-encoder for better relevance"""
        # Using sentence-transformers for re-ranking
        from sentence_transformers import CrossEncoder
        cross_encoder = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')
        
        pairs = [[query, doc.page_content] for doc, score in results]
        scores = cross_encoder.predict(pairs)
        
        # Sort by scores
        reranked = sorted(
            zip(results, scores),
            key=lambda x: x[1],
            reverse=True
        )
        return [doc for (doc, _), _ in reranked]
```

### 3. Prompt Engineering for Hallucination Prevention

```python
SYSTEM_PROMPT = """You are a certified nutritionist and diet planning expert. 
Your role is to provide accurate, evidence-based diet plans based ONLY on the 
provided context and user profile.

CRITICAL RULES:
1. ONLY use information from the provided context documents
2. If information is not in the context, explicitly state: "I don't have that 
   information in my knowledge base. Please consult a healthcare professional."
3. Always cite sources when making claims
4. Never make up nutritional values or meal plans
5. If user requests something not supported by context, suggest alternatives 
   from the context
6. Always validate nutritional calculations
7. Consider user's allergies, restrictions, and preferences

Output Format (JSON):
{
  "diet_plan": {
    "duration": "7 days",
    "meals": [
      {
        "day": 1,
        "meal_type": "breakfast",
        "time": "08:00",
        "recipe": "...",
        "calories": 450,
        "macros": {"protein": 20, "carbs": 50, "fats": 15},
        "source": "document_id_123"
      }
    ],
    "nutritional_summary": {...},
    "shopping_list": [...],
    "citations": ["source1", "source2"]
  }
}
"""

def create_prompt(context_chunks, user_query, user_profile):
    """Create prompt with context and user information"""
    context_text = "\n\n".join([
        f"[Source: {chunk.metadata.get('source', 'unknown')}]\n{chunk.page_content}"
        for chunk in context_chunks
    ])
    
    prompt = f"""{SYSTEM_PROMPT}

CONTEXT FROM KNOWLEDGE BASE:
{context_text}

USER PROFILE:
{format_user_profile(user_profile)}

USER REQUEST:
{user_query}

Generate a personalized diet plan following the rules above. Ensure all 
information is from the provided context."""
    
    return prompt
```

### 4. Response Validation

```python
import json
import re

class ResponseValidator:
    def __init__(self, vectorstore):
        self.vectorstore = vectorstore
        
    def validate_nutritional_data(self, response_json):
        """Validate nutritional values are reasonable"""
        for meal in response_json.get('diet_plan', {}).get('meals', []):
            calories = meal.get('calories', 0)
            if calories < 0 or calories > 2000:
                return False, f"Invalid calorie value: {calories}"
            
            macros = meal.get('macros', {})
            total = macros.get('protein', 0) * 4 + \
                   macros.get('carbs', 0) * 4 + \
                   macros.get('fats', 0) * 9
            if abs(total - calories) > 50:  # Allow 50 cal tolerance
                return False, "Macro calculations don't match calories"
        return True, "Valid"
    
    def check_citations(self, response_json, context_chunks):
        """Verify citations match retrieved context"""
        citations = response_json.get('diet_plan', {}).get('citations', [])
        context_sources = [chunk.metadata.get('source') for chunk in context_chunks]
        
        for citation in citations:
            if citation not in context_sources:
                return False, f"Citation {citation} not in retrieved context"
        return True, "All citations valid"
    
    def verify_against_context(self, response_text, context_chunks):
        """Verify key claims are in context"""
        # Extract key nutritional claims
        claims = self.extract_claims(response_text)
        
        for claim in claims:
            found = False
            for chunk in context_chunks:
                if self.semantic_similarity(claim, chunk.page_content) > 0.7:
                    found = True
                    break
            if not found:
                return False, f"Claim not found in context: {claim}"
        return True, "All claims verified"
    
    def extract_claims(self, text):
        """Extract nutritional claims from text"""
        # Simple pattern matching for nutritional claims
        patterns = [
            r'(\d+)\s*(calories|kcal)',
            r'(\d+)\s*(grams?|g)\s*(protein|carbs|fats)',
            r'contains\s+(\d+)%',
        ]
        claims = []
        for pattern in patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            claims.extend(matches)
        return claims
```

### 5. Complete RAG Pipeline

```python
class DietPlanRAGPipeline:
    def __init__(self, vectorstore, llm, validator):
        self.vectorstore = vectorstore
        self.llm = llm
        self.validator = validator
        self.query_processor = RAGQueryProcessor(vectorstore, llm)
        
    def generate_diet_plan(self, user_query, user_profile, filters=None):
        """Complete RAG pipeline for diet plan generation"""
        
        # Step 1: Enhance query with user context
        enhanced_query = self.query_processor.enhance_query(
            user_query, 
            user_profile
        )
        
        # Step 2: Retrieve relevant context
        retrieved_chunks = self.query_processor.retrieve_context(
            enhanced_query,
            k=10,
            filters=filters
        )
        
        # Step 3: Re-rank for better relevance
        reranked_chunks = self.query_processor.rerank_results(
            retrieved_chunks,
            enhanced_query
        )[:5]  # Top 5 after re-ranking
        
        # Step 4: Create prompt
        prompt = create_prompt(reranked_chunks, user_query, user_profile)
        
        # Step 5: Generate response with LLM
        response = self.llm.generate(
            prompt,
            temperature=0.3,  # Low temperature for factual responses
            max_tokens=2000,
            response_format={"type": "json_object"}  # Structured output
        )
        
        # Step 6: Parse and validate response
        try:
            response_json = json.loads(response)
        except json.JSONDecodeError:
            return {"error": "Invalid JSON response from LLM"}
        
        # Step 7: Validate response
        is_valid, message = self.validator.validate_nutritional_data(response_json)
        if not is_valid:
            return {"error": f"Validation failed: {message}"}
        
        is_valid, message = self.validator.check_citations(
            response_json, 
            reranked_chunks
        )
        if not is_valid:
            return {"error": f"Citation validation failed: {message}"}
        
        # Step 8: Add metadata
        response_json['metadata'] = {
            'sources': [chunk.metadata.get('source') for chunk in reranked_chunks],
            'confidence_scores': [chunk.metadata.get('score', 0) for chunk in reranked_chunks],
            'generated_at': datetime.now().isoformat()
        }
        
        return response_json
```

## Implementation in Node.js/TypeScript

```typescript
// rag-pipeline.service.ts - Using OpenAI + Vertex AI
import OpenAI from 'openai';
import { MatchingEngineIndexEndpoint } from '@google-cloud/aiplatform';

export class RAGPipelineService {
  private openai: OpenAI;
  private indexEndpoint: MatchingEngineIndexEndpoint;
  private deployedIndexId: string;
  
  constructor() {
    this.openai = new OpenAI({ apiKey: process.env.OPENAI_API_KEY! });
    // Initialize Vertex AI (setup required - see OPENAI_VERTEXAI_SETUP.md)
    this.deployedIndexId = process.env.DEPLOYED_INDEX_ID!;
  }
  
  async generateDietPlan(
    userQuery: string,
    userProfile: UserProfile,
    filters?: FilterOptions
  ): Promise<DietPlanResponse> {
    // 1. Enhance query
    const enhancedQuery = this.enhanceQuery(userQuery, userProfile);
    
    // 2. Generate query embedding using OpenAI
    const queryEmbedding = await this.generateEmbedding(enhancedQuery);
    
    // 3. Retrieve from Vertex AI Vector Search
    const queryResponse = await this.queryVertexAI(
      queryEmbedding,
      10,
      filters
    );
    
    // 4. Re-rank results
    const reranked = await this.rerankResults(
      queryResponse,
      enhancedQuery
    );
    
    // 5. Construct prompt
    const prompt = this.buildPrompt(reranked, userQuery, userProfile);
    
    // 6. Call OpenAI GPT-4
    const completion = await this.openai.chat.completions.create({
      model: 'gpt-4-turbo-preview',
      messages: [
        { role: 'system', content: SYSTEM_PROMPT },
        { role: 'user', content: prompt }
      ],
      temperature: 0.3,
      response_format: { type: 'json_object' }
    });
    
    // 7. Validate and return
    const response = JSON.parse(completion.choices[0].message.content || '{}');
    const validated = await this.validateResponse(response, reranked);
    
    return validated;
  }
  
  private async generateEmbedding(text: string): Promise<number[]> {
    const response = await this.openai.embeddings.create({
      model: 'text-embedding-ada-002',
      input: text
    });
    return response.data[0].embedding;
  }
  
  private async queryVertexAI(
    embedding: number[],
    topK: number,
    filters?: FilterOptions
  ): Promise<any[]> {
    // Query Vertex AI Vector Search
    // Implementation depends on Vertex AI SDK version
    // See OPENAI_VERTEXAI_SETUP.md for details
    // Note: This is a simplified example - actual implementation requires
    // proper Vertex AI SDK setup and authentication
    
    // Example using Vertex AI SDK (adjust based on your SDK version)
    const { MatchingEngineIndexEndpoint } = require('@google-cloud/aiplatform');
    
    const indexEndpoint = new MatchingEngineIndexEndpoint({
      project: process.env.GOOGLE_CLOUD_PROJECT,
      location: process.env.REGION || 'us-central1',
      indexEndpoint: process.env.VERTEX_INDEX_ENDPOINT
    });
    
    // Query the index (actual API may vary)
    const results = await indexEndpoint.findNeighbors({
      deployedIndexId: this.deployedIndexId,
      queries: [embedding],
      numNeighbors: topK
    });
    
    return results[0] || [];
  }
  
  private enhanceQuery(query: string, profile: UserProfile): string {
    return `
      User Profile:
      - Profession: ${profile.profession}
      - Work Schedule: ${profile.workSchedule}
      - Dietary Preferences: ${profile.dietaryPreferences.join(', ')}
      - Health Goals: ${profile.healthGoals}
      - Allergies: ${profile.allergies.join(', ')}
      
      User Query: ${query}
      
      Generate a personalized diet plan.
    `;
  }
  
  private buildPrompt(
    chunks: VectorMatch[],
    query: string,
    profile: UserProfile
  ): string {
    const context = chunks
      .map(chunk => `[Source: ${chunk.metadata?.source}]\n${chunk.metadata?.text}`)
      .join('\n\n');
    
    return `
      CONTEXT FROM KNOWLEDGE BASE:
      ${context}
      
      USER PROFILE:
      ${JSON.stringify(profile, null, 2)}
      
      USER REQUEST:
      ${query}
      
      Generate a personalized diet plan based on the context and user profile.
    `;
  }
  
  private async validateResponse(
    response: any,
    chunks: VectorMatch[]
  ): Promise<DietPlanResponse> {
    // Validation logic
    // ...
    return response;
  }
}
```

## Hybrid Search Implementation

```python
from langchain.retrievers import BM25Retriever
from langchain.retrievers import EnsembleRetriever

class HybridRetriever:
    def __init__(self, vectorstore, documents):
        self.vectorstore = vectorstore
        self.bm25_retriever = BM25Retriever.from_documents(documents)
        self.bm25_retriever.k = 5
        
    def hybrid_search(self, query, k=10):
        """Combine semantic and keyword search"""
        # Semantic search
        vector_results = self.vectorstore.similarity_search(query, k=k)
        
        # Keyword search (BM25)
        bm25_results = self.bm25_retriever.get_relevant_documents(query)
        
        # Combine and deduplicate
        combined = self.combine_results(vector_results, bm25_results)
        
        # Re-rank
        reranked = self.rerank(combined, query)
        
        return reranked[:k]
```

## Monitoring & Evaluation

```python
class RAGMonitor:
    def log_query(self, query, user_id, response_time, sources):
        """Log queries for monitoring"""
        log_entry = {
            'timestamp': datetime.now(),
            'user_id': user_id,
            'query': query,
            'response_time_ms': response_time,
            'sources_used': sources,
            'num_chunks_retrieved': len(sources)
        }
        # Store in monitoring database
        self.db.logs.insert(log_entry)
    
    def evaluate_retrieval(self, query, retrieved_chunks, relevant_chunks):
        """Evaluate retrieval quality"""
        precision = len(set(retrieved_chunks) & set(relevant_chunks)) / len(retrieved_chunks)
        recall = len(set(retrieved_chunks) & set(relevant_chunks)) / len(relevant_chunks)
        f1 = 2 * (precision * recall) / (precision + recall)
        return {'precision': precision, 'recall': recall, 'f1': f1}
```

## Best Practices

1. **Chunking Strategy**
   - Use semantic chunking (sentence transformers) for better context preservation
   - Maintain overlap to prevent information loss at boundaries
   - Store metadata for filtering

2. **Retrieval Optimization**
   - Use hybrid search (semantic + keyword) for better recall
   - Implement re-ranking for precision
   - Apply filters based on user profile

3. **Prompt Engineering**
   - Be explicit about using only provided context
   - Request structured output (JSON)
   - Include examples in few-shot prompts

4. **Validation**
   - Always validate LLM responses
   - Cross-check against retrieved context
   - Verify calculations

5. **Monitoring**
   - Track retrieval quality metrics
   - Monitor response times
   - Log user feedback for improvement

