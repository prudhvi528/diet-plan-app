# OpenAI & Vertex AI Vector Search Setup Guide

## Overview
This guide provides detailed setup and implementation instructions for using **OpenAI** as the LLM provider and **Vertex AI Vector Search** as the vector database.

## Prerequisites

1. **OpenAI Account**
   - Sign up at https://platform.openai.com
   - Generate API key
   - Set up billing (pay-as-you-go)

2. **Google Cloud Account**
   - Sign up at https://cloud.google.com
   - Create a new project
   - Enable billing
   - Enable Vertex AI API

## Part 1: OpenAI Setup

### 1.1 Get API Key

1. Go to https://platform.openai.com/api-keys
2. Click "Create new secret key"
3. Copy and save the key securely (starts with `sk-`)

### 1.2 Install OpenAI SDK

**Python:**
```bash
pip install openai
```

**Node.js/TypeScript:**
```bash
npm install openai
```

### 1.3 Environment Configuration

Create `.env` file:
```env
OPENAI_API_KEY=sk-your-api-key-here
OPENAI_MODEL=gpt-4-turbo-preview  # or gpt-4
OPENAI_EMBEDDING_MODEL=text-embedding-ada-002  # or text-embedding-3-small
```

### 1.4 Basic OpenAI Integration

**Python:**
```python
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Generate embeddings
def generate_embedding(text: str) -> list[float]:
    response = client.embeddings.create(
        model="text-embedding-ada-002",
        input=text
    )
    return response.data[0].embedding

# Generate diet plan
def generate_diet_plan(prompt: str) -> dict:
    response = client.chat.completions.create(
        model="gpt-4-turbo-preview",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
        response_format={"type": "json_object"}
    )
    return json.loads(response.choices[0].message.content)
```

**TypeScript:**
```typescript
import OpenAI from 'openai';

const openai = new OpenAI({
  apiKey: process.env.OPENAI_API_KEY
});

// Generate embeddings
async function generateEmbedding(text: string): Promise<number[]> {
  const response = await openai.embeddings.create({
    model: 'text-embedding-ada-002',
    input: text
  });
  return response.data[0].embedding;
}

// Generate diet plan
async function generateDietPlan(prompt: string): Promise<any> {
  const completion = await openai.chat.completions.create({
    model: 'gpt-4-turbo-preview',
    messages: [
      { role: 'system', content: SYSTEM_PROMPT },
      { role: 'user', content: prompt }
    ],
    temperature: 0.3,
    response_format: { type: 'json_object' }
  });
  return JSON.parse(completion.choices[0].message.content || '{}');
}
```

## Part 2: Vertex AI Vector Search Setup

### 2.1 Google Cloud Setup

1. **Create Project**
   ```bash
   gcloud projects create diet-plan-app --name="Diet Plan App"
   gcloud config set project diet-plan-app
   ```

2. **Enable APIs**
   ```bash
   gcloud services enable aiplatform.googleapis.com
   gcloud services enable storage-component.googleapis.com
   ```

3. **Set Up Authentication**
   ```bash
   # Create service account
   gcloud iam service-accounts create vector-search-sa \
     --display-name="Vector Search Service Account"
   
   # Grant permissions
   gcloud projects add-iam-policy-binding diet-plan-app \
     --member="serviceAccount:vector-search-sa@diet-plan-app.iam.gserviceaccount.com" \
     --role="roles/aiplatform.user"
   
   # Create and download key
   gcloud iam service-accounts keys create key.json \
     --iam-account=vector-search-sa@diet-plan-app.iam.gserviceaccount.com
   ```

4. **Set Environment Variables**
   ```bash
   export GOOGLE_APPLICATION_CREDENTIALS="path/to/key.json"
   export GOOGLE_CLOUD_PROJECT="diet-plan-app"
   export REGION="us-central1"  # or your preferred region
   ```

### 2.2 Install Vertex AI SDK

**Python:**
```bash
pip install google-cloud-aiplatform
pip install google-cloud-storage
```

**Node.js:**
```bash
npm install @google-cloud/aiplatform
npm install @google-cloud/storage
```

### 2.3 Create Vector Search Index

**Python Implementation:**

```python
from google.cloud import aiplatform
from google.cloud import storage
import json

# Initialize Vertex AI
aiplatform.init(project="diet-plan-app", location="us-central1")

# Create index endpoint
def create_index_endpoint():
    """Create an index endpoint for vector search"""
    index_endpoint = aiplatform.MatchingEngineIndexEndpoint.create(
        display_name="diet-knowledge-index-endpoint",
        description="Index endpoint for diet knowledge base",
        network="projects/diet-plan-app/global/networks/default"
    )
    return index_endpoint

# Create index
def create_index(embedding_dim=1536):
    """Create a vector search index"""
    index = aiplatform.MatchingEngineIndex.create(
        display_name="diet-knowledge-index",
        description="Vector index for diet planning knowledge base",
        contents_delta_uri="gs://diet-plan-bucket/embeddings",
        dimensions=embedding_dim,
        approximate_neighbors_count=10,
        distance_measure_type="DOT_PRODUCT_DISTANCE",
        index_update_method="BATCH_UPDATE"
    )
    return index

# Deploy index to endpoint
def deploy_index(index, index_endpoint):
    """Deploy index to endpoint"""
    index_endpoint.deploy_index(
        index=index,
        deployed_index_id="diet-knowledge-deployed-index",
        min_replica_count=1,
        max_replica_count=1
    )
```

### 2.4 Ingest Documents to Vertex AI

```python
from google.cloud import storage
from google.cloud import aiplatform
import numpy as np

def upload_embeddings_to_gcs(embeddings, metadata, bucket_name):
    """Upload embeddings to Google Cloud Storage"""
    storage_client = storage.Client()
    bucket = storage_client.bucket(bucket_name)
    
    # Format data for Vertex AI
    data = []
    for i, (embedding, meta) in enumerate(zip(embeddings, metadata)):
        data.append({
            "id": f"chunk_{i}",
            "embedding": embedding,
            "metadata": meta
        })
    
    # Upload as JSON
    blob = bucket.blob("embeddings/data.json")
    blob.upload_from_string(
        json.dumps(data),
        content_type="application/json"
    )
    
    return f"gs://{bucket_name}/embeddings/data.json"

def create_and_upload_index(embeddings, metadata):
    """Complete pipeline to create index"""
    # 1. Upload to GCS
    bucket_name = "diet-plan-embeddings"
    gcs_uri = upload_embeddings_to_gcs(embeddings, metadata, bucket_name)
    
    # 2. Create index
    index = create_index(embedding_dim=len(embeddings[0]))
    
    # 3. Import data
    index.import_data(
        gcs_source_uri=gcs_uri,
        import_config={
            "data_item_labels": {
                "source": "knowledge_base"
            }
        }
    )
    
    return index
```

### 2.5 Query Vertex AI Vector Search

```python
from google.cloud import aiplatform

def query_vector_search(query_embedding, index_endpoint, deployed_index_id, top_k=10):
    """Query the vector search index"""
    # Get the deployed index
    index_endpoint = aiplatform.MatchingEngineIndexEndpoint(
        index_endpoint_name=index_endpoint.resource_name
    )
    
    # Perform search
    results = index_endpoint.find_neighbors(
        deployed_index_id=deployed_index_id,
        queries=[query_embedding],
        num_neighbors=top_k
    )
    
    return results[0]  # Return first query results
```

**TypeScript Implementation:**

```typescript
import { MatchingEngineIndexEndpoint } from '@google-cloud/aiplatform';
import { Storage } from '@google-cloud/storage';

// Initialize
const aiplatform = require('@google-cloud/aiplatform');
const storage = new Storage();

// Query function
async function queryVectorSearch(
  queryEmbedding: number[],
  indexEndpoint: string,
  deployedIndexId: string,
  topK: number = 10
): Promise<any[]> {
  const client = new aiplatform.v1.IndexEndpointServiceClient();
  
  const request = {
    indexEndpoint: indexEndpoint,
    deployedIndexId: deployedIndexId,
    queries: [queryEmbedding],
    numNeighbors: topK
  };
  
  const [response] = await client.findNeighbors(request);
  return response.nearestNeighbors[0].neighbors;
}
```

## Part 3: Complete RAG Pipeline Integration

### 3.1 Combined Implementation

```python
from openai import OpenAI
from google.cloud import aiplatform
import os

class OpenAIVertexAIRAGPipeline:
    def __init__(self):
        # Initialize OpenAI
        self.openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        
        # Initialize Vertex AI
        aiplatform.init(
            project=os.getenv("GOOGLE_CLOUD_PROJECT"),
            location=os.getenv("REGION", "us-central1")
        )
        self.index_endpoint = aiplatform.MatchingEngineIndexEndpoint(
            index_endpoint_name=os.getenv("VERTEX_INDEX_ENDPOINT")
        )
        self.deployed_index_id = os.getenv("DEPLOYED_INDEX_ID")
    
    def generate_embedding(self, text: str) -> list[float]:
        """Generate embedding using OpenAI"""
        response = self.openai_client.embeddings.create(
            model="text-embedding-ada-002",
            input=text
        )
        return response.data[0].embedding
    
    def retrieve_context(self, query: str, top_k: int = 10) -> list:
        """Retrieve relevant context from Vertex AI"""
        # Generate query embedding
        query_embedding = self.generate_embedding(query)
        
        # Query Vertex AI
        results = self.index_endpoint.find_neighbors(
            deployed_index_id=self.deployed_index_id,
            queries=[query_embedding],
            num_neighbors=top_k
        )
        
        return results[0]
    
    def generate_diet_plan(self, user_query: str, user_profile: dict) -> dict:
        """Complete RAG pipeline"""
        # 1. Enhance query
        enhanced_query = self.enhance_query(user_query, user_profile)
        
        # 2. Retrieve context
        context_results = self.retrieve_context(enhanced_query, top_k=10)
        
        # 3. Build prompt
        context_text = "\n\n".join([
            f"[Source: {r.metadata.get('source', 'unknown')}]\n{r.metadata.get('text', '')}"
            for r in context_results
        ])
        
        prompt = f"""
        {SYSTEM_PROMPT}
        
        CONTEXT FROM KNOWLEDGE BASE:
        {context_text}
        
        USER PROFILE:
        {json.dumps(user_profile, indent=2)}
        
        USER REQUEST:
        {user_query}
        
        Generate a personalized diet plan in JSON format.
        """
        
        # 4. Call OpenAI
        response = self.openai_client.chat.completions.create(
            model="gpt-4-turbo-preview",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            response_format={"type": "json_object"}
        )
        
        return json.loads(response.choices[0].message.content)
    
    def enhance_query(self, query: str, profile: dict) -> str:
        """Enhance query with user context"""
        return f"""
        User Profile:
        - Profession: {profile.get('profession')}
        - Work Schedule: {profile.get('work_schedule')}
        - Dietary Preferences: {profile.get('dietary_preferences')}
        - Health Goals: {profile.get('health_goals')}
        - Allergies: {profile.get('allergies', [])}
        
        User Query: {query}
        """
```

### 3.2 TypeScript Implementation

```typescript
import OpenAI from 'openai';
import { MatchingEngineIndexEndpoint } from '@google-cloud/aiplatform';

export class OpenAIVertexAIRAGService {
  private openai: OpenAI;
  private indexEndpoint: MatchingEngineIndexEndpoint;
  private deployedIndexId: string;
  
  constructor() {
    this.openai = new OpenAI({
      apiKey: process.env.OPENAI_API_KEY
    });
    
    // Initialize Vertex AI (setup required)
    this.deployedIndexId = process.env.DEPLOYED_INDEX_ID!;
  }
  
  async generateEmbedding(text: string): Promise<number[]> {
    const response = await this.openai.embeddings.create({
      model: 'text-embedding-ada-002',
      input: text
    });
    return response.data[0].embedding;
  }
  
  async retrieveContext(query: string, topK: number = 10): Promise<any[]> {
    const queryEmbedding = await this.generateEmbedding(query);
    
    // Query Vertex AI (implementation depends on SDK version)
    const results = await this.queryVertexAI(queryEmbedding, topK);
    return results;
  }
  
  async generateDietPlan(
    userQuery: string,
    userProfile: UserProfile
  ): Promise<DietPlan> {
    const enhancedQuery = this.enhanceQuery(userQuery, userProfile);
    const context = await this.retrieveContext(enhancedQuery);
    
    const prompt = this.buildPrompt(context, userQuery, userProfile);
    
    const completion = await this.openai.chat.completions.create({
      model: 'gpt-4-turbo-preview',
      messages: [
        { role: 'system', content: SYSTEM_PROMPT },
        { role: 'user', content: prompt }
      ],
      temperature: 0.3,
      response_format: { type: 'json_object' }
    });
    
    return JSON.parse(completion.choices[0].message.content || '{}');
  }
  
  private enhanceQuery(query: string, profile: UserProfile): string {
    return `
      User Profile:
      - Profession: ${profile.profession}
      - Dietary Preferences: ${profile.dietaryPreferences.join(', ')}
      - Health Goals: ${JSON.stringify(profile.healthGoals)}
      
      User Query: ${query}
    `;
  }
  
  private buildPrompt(
    context: any[],
    query: string,
    profile: UserProfile
  ): string {
    const contextText = context
      .map(c => `[Source: ${c.metadata?.source}]\n${c.metadata?.text}`)
      .join('\n\n');
    
    return `
      ${SYSTEM_PROMPT}
      
      CONTEXT FROM KNOWLEDGE BASE:
      ${contextText}
      
      USER PROFILE:
      ${JSON.stringify(profile, null, 2)}
      
      USER REQUEST:
      ${query}
    `;
  }
}
```

## Part 4: Environment Configuration

### 4.1 Complete .env File

```env
# OpenAI Configuration
OPENAI_API_KEY=sk-your-key-here
OPENAI_MODEL=gpt-4-turbo-preview
OPENAI_EMBEDDING_MODEL=text-embedding-ada-002

# Google Cloud Configuration
GOOGLE_CLOUD_PROJECT=diet-plan-app
GOOGLE_APPLICATION_CREDENTIALS=./key.json
REGION=us-central1

# Vertex AI Configuration
VERTEX_INDEX_ENDPOINT=projects/diet-plan-app/locations/us-central1/indexEndpoints/123456789
DEPLOYED_INDEX_ID=diet-knowledge-deployed-index

# GCS Bucket for embeddings
GCS_BUCKET_NAME=diet-plan-embeddings

# Database
DATABASE_URL=postgresql://user:password@localhost:5432/dietplan
```

## Part 5: Cost Considerations

### OpenAI Costs
- **GPT-4 Turbo**: ~$0.01 per 1K input tokens, ~$0.03 per 1K output tokens
- **text-embedding-ada-002**: $0.0001 per 1K tokens
- **Estimated**: ~$0.10-0.50 per diet plan generation

### Vertex AI Vector Search Costs
- **Index Storage**: $0.10 per GB per month
- **Query Operations**: $0.10 per 1K queries
- **Index Updates**: $0.10 per 1K updates
- **Estimated**: ~$20-50/month for moderate usage

## Part 6: Best Practices

1. **Caching**: Cache embeddings and frequent queries
2. **Batch Processing**: Batch embedding generation when possible
3. **Error Handling**: Implement retry logic with exponential backoff
4. **Monitoring**: Track API usage and costs
5. **Rate Limiting**: Implement rate limiting to control costs
6. **Index Updates**: Schedule periodic index updates for new documents

## Part 7: Troubleshooting

### Common Issues

1. **Authentication Errors**
   - Verify GOOGLE_APPLICATION_CREDENTIALS path
   - Check service account permissions
   - Ensure APIs are enabled

2. **Index Not Found**
   - Verify index endpoint name
   - Check deployed index ID
   - Ensure index is deployed

3. **OpenAI Rate Limits**
   - Implement exponential backoff
   - Use request queuing
   - Consider upgrading tier

4. **High Latency**
   - Use regional endpoints
   - Optimize embedding dimensions
   - Cache frequently accessed data

## Resources

- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Vertex AI Vector Search Guide](https://cloud.google.com/vertex-ai/docs/matching-engine/overview)
- [Google Cloud Setup](https://cloud.google.com/docs/get-started)
- [OpenAI Pricing](https://openai.com/pricing)
- [Vertex AI Pricing](https://cloud.google.com/vertex-ai/pricing)

