#!/bin/bash

set -e

YELLOW='\033[1;33m'
RESET='\033[0m'

echo "Setting up the backend..."

# Create .venv and sync packages
if [[ ! -d .venv ]]; then
    uv venv --python 3.12
fi

uv sync

# Set up environment variables
if [[ ! -f .env ]]; then
    cp .env.example .env
    printf "  📝 Edit ${YELLOW}.env${RESET} and update your environment variables!\n"
fi

# Activate virtual environment
if [[ -d ".venv/bin" ]]; then
    source .venv/bin/activate
else
    source .venv/Scripts/activate
fi

echo "Launching main application..."
uvicorn app.main:app --reload
