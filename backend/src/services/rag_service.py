"""
RAG (Retrieval-Augmented Generation) service
Combines OpenAI embeddings, Vertex AI vector search, and GPT-4
"""
from typing import List, Dict, Any, Optional
from src.services.openai_service import OpenAIService
from src.services.vertex_ai_service import VertexAIService


class RAGService:
    """RAG pipeline service"""
    
    def __init__(self):
        self.openai_service = OpenAIService()
        self.vertex_ai_service = VertexAIService()
    
    def retrieve_context(
        self,
        query: str,
        top_k: int = 10,
        filter_dict: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """
        Retrieve relevant context from knowledge base
        
        Args:
            query: User query string
            top_k: Number of results to retrieve
            filter_dict: Optional filters for search
            
        Returns:
            List of relevant context documents
        """
        # Generate query embedding
        query_embedding = self.openai_service.generate_embedding(query)
        
        # Search in vector database
        if self.vertex_ai_service.is_configured():
            results = self.vertex_ai_service.find_neighbors(
                query_embedding=query_embedding,
                top_k=top_k,
                filter_dict=filter_dict
            )
            return results
        else:
            # Fallback: return empty if Vertex AI not configured
            return []
    
    def generate_diet_plan(
        self,
        user_query: str,
        user_profile: Dict[str, Any],
        top_k: int = 10
    ) -> Dict[str, Any]:
        """
        Generate diet plan using RAG pipeline
        
        Args:
            user_query: User's diet plan request
            user_profile: User profile information
            top_k: Number of context documents to retrieve
            
        Returns:
            Generated diet plan
        """
        # Step 1: Enhance query with user context
        enhanced_query = self._enhance_query(user_query, user_profile)
        
        # Step 2: Retrieve relevant context
        context_results = self.retrieve_context(enhanced_query, top_k=top_k)
        
        # Step 3: Format context for prompt
        context_text = self._format_context(context_results)
        
        # Step 4: Generate diet plan with context
        diet_plan = self.openai_service.generate_diet_plan(
            user_profile=user_profile,
            context=context_text
        )
        
        return diet_plan
    
    def _enhance_query(self, query: str, user_profile: Dict[str, Any]) -> str:
        """Enhance query with user context"""
        profile_parts = []
        
        if user_profile.get("profession"):
            profile_parts.append(f"Profession: {user_profile['profession']}")
        if user_profile.get("dietary_preferences"):
            prefs = user_profile["dietary_preferences"]
            if isinstance(prefs, list):
                profile_parts.append(f"Dietary preferences: {', '.join(prefs)}")
        if user_profile.get("health_goals"):
            goals = user_profile["health_goals"]
            if isinstance(goals, list):
                profile_parts.append(f"Health goals: {', '.join(goals)}")
        if user_profile.get("allergies"):
            allergies = user_profile["allergies"]
            if isinstance(allergies, list):
                profile_parts.append(f"Allergies: {', '.join(allergies)}")
        
        enhanced = f"{query}"
        if profile_parts:
            enhanced += " " + " ".join(profile_parts)
        
        return enhanced
    
    def _format_context(self, context_results: List[Dict[str, Any]]) -> str:
        """Format retrieved context for prompt"""
        if not context_results:
            return "No specific context available. Use general nutritional knowledge."
        
        context_parts = []
        for i, result in enumerate(context_results, 1):
            metadata = result.get("metadata", {})
            text = metadata.get("text", metadata.get("content", ""))
            source = metadata.get("source", "knowledge base")
            
            context_parts.append(f"[Source {i}: {source}]\n{text}")
        
        return "\n\n".join(context_parts)

