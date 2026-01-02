#!/bin/bash
# Start backend server

cd "$(dirname "$0")/../backend"

echo "Starting Backend Server..."
echo "=========================="

# Activate virtual environment
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Please run setup first."
    exit 1
fi

source venv/bin/activate

# Load environment variables from parent .env
if [ -f "../.env" ]; then
    export $(grep -v '^#' ../.env | xargs)
    echo "✅ Environment variables loaded"
else
    echo "⚠️  Warning: .env file not found in project root"
fi

# Check if port is already in use
if lsof -Pi :8000 -sTCP:LISTEN -t >/dev/null ; then
    echo "⚠️  Port 8000 is already in use"
    echo "   Kill the process or use a different port"
    exit 1
fi

echo "🚀 Starting FastAPI server on http://localhost:8000"
echo "📚 API Documentation: http://localhost:8000/docs"
echo "=========================="
echo ""

# Run the server
uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000

