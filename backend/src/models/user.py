"""
User model for the diet plan application
"""
from sqlalchemy import Column, Integer, String, DateTime, Boolean, JSON, Float
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
from typing import Optional, Dict, Any

Base = declarative_base()


class User(Base):
    """User model"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String, nullable=True)
    
    # Profile information
    age = Column(Integer, nullable=True)
    gender = Column(String, nullable=True)
    height_cm = Column(Integer, nullable=True)
    weight_kg = Column(Float, nullable=True)
    activity_level = Column(String, nullable=True)
    
    # Professional details
    profession = Column(String, nullable=True)
    work_schedule = Column(String, nullable=True)  # e.g., "9-5", "shift-work"
    
    # Preferences
    dietary_preferences = Column(JSON, nullable=True)  # ["vegetarian", "vegan", etc.]
    allergies = Column(JSON, nullable=True)  # ["peanuts", "dairy", etc.]
    health_goals = Column(JSON, nullable=True)  # ["weight-loss", "muscle-gain", etc.]
    
    # Fitness habits
    fitness_level = Column(String, nullable=True)
    exercise_frequency = Column(String, nullable=True)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)

