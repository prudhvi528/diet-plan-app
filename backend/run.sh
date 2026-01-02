#!/bin/bash
# Backend server startup script

cd "$(dirname "$0")"
source venv/bin/activate

# Load environment variables from parent .env
export $(grep -v '^#' ../.env | xargs)

# Run the server
uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000

