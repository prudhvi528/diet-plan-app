"""
Diet Plan API routes
"""
from fastapi import APIRouter, HTTPException, Depends
from typing import Dict, Any, List
from pydantic import BaseModel
from src.services.rag_service import RAGService

router = APIRouter(prefix="/api/diet-plans", tags=["diet-plans"])

rag_service = RAGService()


class GeneratePlanRequest(BaseModel):
    """Request model for generating a diet plan"""
    user_query: str
    user_profile: Dict[str, Any]
    top_k: int = 10


class DietPlanResponse(BaseModel):
    """Response model for diet plan"""
    id: str
    title: str
    plan_data: Dict[str, Any]
    created_at: str


@router.post("/generate", response_model=Dict[str, Any])
async def generate_diet_plan(request: GeneratePlanRequest):
    """
    Generate a personalized diet plan using RAG pipeline
    
    Args:
        request: GeneratePlanRequest with user query and profile
        
    Returns:
        Generated diet plan
    """
    try:
        diet_plan = rag_service.generate_diet_plan(
            user_query=request.user_query,
            user_profile=request.user_profile,
            top_k=request.top_k
        )
        return {
            "success": True,
            "diet_plan": diet_plan
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating diet plan: {str(e)}")


@router.get("/health")
async def health_check():
    """Health check for diet plans service"""
    return {
        "status": "healthy",
        "service": "diet-plans",
        "rag_service_configured": rag_service.vertex_ai_service.is_configured()
    }

