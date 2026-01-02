#!/bin/bash
# Test script to generate a diet plan via API

echo "Testing Diet Plan Generation..."
echo "==============================="

curl -X POST "http://localhost:8000/api/diet-plans/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "user_query": "I need a vegetarian diet plan for weight loss",
    "user_profile": {
      "age": 30,
      "gender": "female",
      "dietary_preferences": ["vegetarian"],
      "health_goals": ["weight-loss"],
      "profession": "software engineer"
    },
    "top_k": 10
  }' | python3 -m json.tool

echo -e "\n==============================="
echo "Test Complete!"

