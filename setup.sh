#!/bin/bash

set -e

# Install uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create and activate virtual environment
uv venv --python 3.11.8
source .venv/bin/activate

# Pin Python version
uv python pin 3.11.8

# Install compatible packages (Langflow removed)
uv pip install \
  langgraph==0.4.5 \
  langchain==0.3.25 \
  langchain-openai==0.3.18 \
  python-dotenv==1.1.0 \
  gradio==5.17.1

# Print versions
python -c "import langchain; import importlib.metadata as m; print('Langchain:', langchain.__version__, '| Langchain-OpenAI:', m.version('langchain-openai'))"

# Create .env
cat <<EOF > .env
# removed key
EOF

echo "✅ Setup complete. Ready to run Perplexia AI!"
