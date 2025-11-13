#!/bin/bash

# Navigate to the project root
cd /home/ubuntu/agentic_ai || {
  echo "❌ Directory /home/ubuntu/agentic_ai not found."
  exit 1
}

# Activate the virtual environment
if [ -f .venv/bin/activate ]; then
  source .venv/bin/activate
  echo "✅ Virtual environment activated."
else
  echo "❌ .venv/bin/activate not found. Run setup.sh first?"
  exit 1
fi
