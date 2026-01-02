"""
Diet Plan model
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, JSON, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from src.models.user import Base


class DietPlan(Base):
    """Diet Plan model"""
    __tablename__ = "diet_plans"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Plan metadata
    title = Column(String, nullable=True)
    description = Column(Text, nullable=True)
    
    # Plan data (stored as JSON)
    plan_data = Column(JSON, nullable=False)  # Full plan structure
    
    # Nutritional summary
    daily_calories = Column(Integer, nullable=True)
    daily_protein = Column(Float, nullable=True)
    daily_carbs = Column(Float, nullable=True)
    daily_fats = Column(Float, nullable=True)
    
    # Plan settings
    duration_days = Column(Integer, default=7)  # 7-day, 14-day, 30-day plan
    meal_count = Column(Integer, default=3)  # Number of meals per day
    
    # Status
    status = Column(String, default="active")  # active, archived, completed
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="diet_plans")


class Meal(Base):
    """Meal model"""
    __tablename__ = "meals"
    
    id = Column(Integer, primary_key=True, index=True)
    diet_plan_id = Column(Integer, ForeignKey("diet_plans.id"), nullable=False)
    
    # Meal details
    meal_type = Column(String, nullable=False)  # breakfast, lunch, dinner, snack
    meal_name = Column(String, nullable=True)
    day_number = Column(Integer, nullable=False)  # Day 1, 2, 3, etc.
    
    # Meal data
    meal_data = Column(JSON, nullable=False)  # Full meal structure with recipes
    
    # Nutritional info
    calories = Column(Integer, nullable=True)
    protein = Column(Float, nullable=True)
    carbs = Column(Float, nullable=True)
    fats = Column(Float, nullable=True)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    diet_plan = relationship("DietPlan", back_populates="meals")

