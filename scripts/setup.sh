#!/bin/bash

# Project Roadmap Dashboard - Setup Script

echo "🚀 Project Roadmap Dashboard Setup"
echo "=================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"
echo ""

# Create virtual environment
echo "📦 Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✅ Virtual environment created"
else
    echo "ℹ️  Virtual environment already exists"
fi
echo ""

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate
echo "✅ Virtual environment activated"
echo ""

# Install dependencies
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
echo "✅ Dependencies installed"
echo ""

# Create example file if needed
if [ ! -f "data/examples/example_projects.xlsx" ]; then
    echo "📝 Creating example Excel file..."
    python scripts/create_example.py
    echo ""
fi

echo "=================================="
echo "✅ Setup complete!"
echo ""
echo "To run the dashboard:"
echo "  1. Activate virtual environment: source venv/bin/activate"
echo "  2. Run the app: streamlit run app.py"
echo ""
echo "The dashboard will open at: http://localhost:8501"
echo ""
echo "Example files available in: data/examples/"
echo "=================================="
