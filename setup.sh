#!/bin/bash

echo "🎤 Voice Assistant Setup"
echo "======================="
echo ""

# Create directory structure
echo "📁 Creating directory structure..."
mkdir -p src/runtime
mkdir -p src/nlu
mkdir -p src/skills
mkdir -p src/chat
mkdir -p src/ui
mkdir -p tests
mkdir -p scripts
mkdir -p config

# Create __init__.py files
echo "📝 Creating __init__.py files..."
touch src/__init__.py
touch src/runtime/__init__.py
touch src/nlu/__init__.py
touch src/skills/__init__.py
touch src/chat/__init__.py
touch src/ui/__init__.py

# Copy .env.example if .env doesn't exist
if [ ! -f .env ]; then
    echo "⚙️  Creating .env file..."
    cp .env.example .env
    echo "✅ Created .env file - edit it to add your API keys"
else
    echo "ℹ️  .env file already exists"
fi

# Install requirements
echo ""
echo "📦 Installing Python dependencies..."
echo "This may take a few minutes..."
pip install -r requirements.txt

echo ""
echo "✅ Setup complete!"
echo ""
echo "To run the voice assistant:"
echo "  python src/main.py"
echo ""
echo "Optional configurations:"
echo "  1. Edit .env to add API keys (OpenAI, Anthropic, etc.)"
echo "  2. Adjust microphone sensitivity: ENERGY_THRESHOLD in .env"
echo "  3. Choose LLM provider in src/chat/llm.py"
echo ""
echo "For help, check README.md"