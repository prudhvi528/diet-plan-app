"""
Vertex AI service for vector search
"""
from google.cloud import aiplatform
from typing import List, Dict, Any, Optional
from src.config.settings import settings


class VertexAIService:
    """Service for interacting with Vertex AI Vector Search"""
    
    def __init__(self):
        """Initialize Vertex AI"""
        aiplatform.init(
            project=settings.GOOGLE_CLOUD_PROJECT,
            location=settings.REGION
        )
        self.project = settings.GOOGLE_CLOUD_PROJECT
        self.region = settings.REGION
        self.index_endpoint = settings.VERTEX_INDEX_ENDPOINT
        self.deployed_index_id = settings.DEPLOYED_INDEX_ID
    
    def find_neighbors(
        self,
        query_embedding: List[float],
        top_k: int = 10,
        filter_dict: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """
        Find nearest neighbors in the vector index
        
        Args:
            query_embedding: Query embedding vector
            top_k: Number of results to return
            filter_dict: Optional filter dictionary
            
        Returns:
            List of nearest neighbor results with metadata
        """
        if not self.index_endpoint or not self.deployed_index_id:
            raise Exception("Vertex AI index endpoint not configured. Set VERTEX_INDEX_ENDPOINT and DEPLOYED_INDEX_ID in .env")
        
        try:
            # Get the index endpoint
            index_endpoint = aiplatform.MatchingEngineIndexEndpoint(
                index_endpoint_name=self.index_endpoint
            )
            
            # Perform search
            results = index_endpoint.find_neighbors(
                deployed_index_id=self.deployed_index_id,
                queries=[query_embedding],
                num_neighbors=top_k
            )
            
            # Format results
            formatted_results = []
            for neighbor in results[0]:
                formatted_results.append({
                    "id": neighbor.id,
                    "distance": neighbor.distance,
                    "metadata": neighbor.metadata if hasattr(neighbor, 'metadata') else {}
                })
            
            return formatted_results
            
        except Exception as e:
            raise Exception(f"Error in vector search: {str(e)}")
    
    def is_configured(self) -> bool:
        """Check if Vertex AI is properly configured"""
        return bool(self.index_endpoint and self.deployed_index_id)

