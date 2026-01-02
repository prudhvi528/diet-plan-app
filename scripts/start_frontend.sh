#!/bin/bash
# Start frontend development server (Next.js)

cd "$(dirname "$0")/../frontend"

echo "Starting Next.js Development Server..."
echo "======================================"

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "📦 Installing dependencies..."
    npm install
    if [ $? -ne 0 ]; then
        echo "❌ Failed to install dependencies"
        exit 1
    fi
fi

# Check if .env.local exists
if [ ! -f ".env.local" ]; then
    echo "📝 Creating .env.local from example..."
    if [ -f ".env.local.example" ]; then
        cp .env.local.example .env.local
        echo "✅ .env.local created"
    else
        echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local
        echo "✅ .env.local created with default values"
    fi
fi

echo "🚀 Starting Next.js development server..."
echo "🌐 App will be available at: http://localhost:3000"
echo "======================================"
echo ""

# Start the server
npm run dev

