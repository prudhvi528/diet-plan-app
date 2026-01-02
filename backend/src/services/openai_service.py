"""
OpenAI service for embeddings and chat completions
"""
import os
from openai import OpenAI
from typing import List, Dict, Any
from src.config.settings import settings


class OpenAIService:
    """Service for interacting with OpenAI API"""
    
    def __init__(self):
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self.embedding_model = settings.OPENAI_EMBEDDING_MODEL
        self.chat_model = settings.OPENAI_MODEL
    
    def generate_embedding(self, text: str) -> List[float]:
        """
        Generate embedding for a text string
        
        Args:
            text: Input text to embed
            
        Returns:
            List of floats representing the embedding vector
        """
        try:
            response = self.client.embeddings.create(
                model=self.embedding_model,
                input=text
            )
            return response.data[0].embedding
        except Exception as e:
            raise Exception(f"Error generating embedding: {str(e)}")
    
    def generate_embeddings_batch(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for multiple texts
        
        Args:
            texts: List of text strings to embed
            
        Returns:
            List of embedding vectors
        """
        try:
            response = self.client.embeddings.create(
                model=self.embedding_model,
                input=texts
            )
            return [item.embedding for item in response.data]
        except Exception as e:
            raise Exception(f"Error generating batch embeddings: {str(e)}")
    
    def chat_completion(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.3,
        max_tokens: int = 2000,
        response_format: Dict[str, str] = None
    ) -> str:
        """
        Generate chat completion using GPT-4
        
        Args:
            messages: List of message dictionaries with 'role' and 'content'
            temperature: Sampling temperature (0-2)
            max_tokens: Maximum tokens in response
            response_format: Optional response format (e.g., {"type": "json_object"})
            
        Returns:
            Generated text response
        """
        try:
            params = {
                "model": self.chat_model,
                "messages": messages,
                "temperature": temperature,
                "max_tokens": max_tokens
            }
            
            if response_format:
                params["response_format"] = response_format
            
            response = self.client.chat.completions.create(**params)
            return response.choices[0].message.content
        except Exception as e:
            raise Exception(f"Error in chat completion: {str(e)}")
    
    def generate_diet_plan(
        self,
        user_profile: Dict[str, Any],
        context: str = "",
        system_prompt: str = None
    ) -> Dict[str, Any]:
        """
        Generate a diet plan using GPT-4 with RAG context
        
        Args:
            user_profile: User profile dictionary
            context: Retrieved context from knowledge base
            system_prompt: Optional custom system prompt
            
        Returns:
            Generated diet plan as dictionary
        """
        if system_prompt is None:
            system_prompt = """You are a professional nutritionist and diet planner. 
            Generate personalized diet plans based on user profiles and nutritional knowledge.
            Always provide accurate, safe, and practical dietary recommendations."""
        
        messages = [
            {"role": "system", "content": system_prompt},
            {
                "role": "user",
                "content": f"""
                User Profile:
                {self._format_user_profile(user_profile)}
                
                Context from Knowledge Base:
                {context}
                
                Please generate a personalized diet plan in JSON format with the following structure:
                {{
                    "title": "Plan title",
                    "duration_days": 7,
                    "daily_calories": <number>,
                    "meals": [
                        {{
                            "day": 1,
                            "meal_type": "breakfast",
                            "meal_name": "Meal name",
                            "ingredients": [...],
                            "nutrition": {{"calories": <number>, "protein": <number>, "carbs": <number>, "fats": <number>}}
                        }}
                    ]
                }}
                """
            }
        ]
        
        response = self.chat_completion(
            messages=messages,
            response_format={"type": "json_object"}
        )
        
        import json
        return json.loads(response)
    
    def _format_user_profile(self, profile: Dict[str, Any]) -> str:
        """Format user profile for prompt"""
        lines = []
        for key, value in profile.items():
            if value:
                lines.append(f"- {key}: {value}")
        return "\n".join(lines)

