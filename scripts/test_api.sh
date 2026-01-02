#!/bin/bash
# Test script to verify backend API is working

echo "Testing Backend API..."
echo "======================"

# Test health endpoint
echo -e "\n1. Testing Health Endpoint..."
curl -s http://localhost:8000/health | python3 -m json.tool || echo "❌ Backend not running on port 8000"

# Test root endpoint
echo -e "\n2. Testing Root Endpoint..."
curl -s http://localhost:8000/ | python3 -m json.tool || echo "❌ Backend not running"

# Test diet plans health
echo -e "\n3. Testing Diet Plans Health..."
curl -s http://localhost:8000/api/diet-plans/health | python3 -m json.tool || echo "❌ Diet plans endpoint not available"

echo -e "\n======================"
echo "API Test Complete!"
echo "If you see JSON responses above, the backend is working correctly."

