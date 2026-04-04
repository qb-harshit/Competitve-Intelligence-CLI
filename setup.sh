#!/bin/bash
# Competitive Intelligence CLI - Setup Script
# Run this once after cloning the repo

set -e

echo "Setting up Competitive Intelligence CLI..."

# Create virtual environment
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Setup crawl4ai browser
echo "Setting up crawl4ai browser (this may take a minute)..."
crawl4ai-setup || echo "Note: crawl4ai-setup may need to be run separately if it fails here"

# Create data directory
mkdir -p data/companies

echo ""
echo "Setup complete!"
echo ""
echo "To use with Claude Code (recommended):"
echo "  1. Open this directory in Claude Code"
echo "  2. Say: 'Add Stripe as a competitor. Their website is https://stripe.com'"
echo "  3. Or use slash commands: /add-company Stripe https://stripe.com"
echo ""
echo "To use standalone (requires OpenAI API key):"
echo "  1. pip install openai"
echo "  2. export OPENAI_API_KEY=sk-your-key"
echo "  3. python main.py"
