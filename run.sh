#!/bin/bash
# Quick Start Script for AI Resume Analyzer

echo "🚀 AI Resume Analyzer - Quick Start Guide"
echo "=========================================="
echo ""

# Check Python
echo "✓ Checking Python installation..."
python --version

# Create virtual environment
echo ""
echo "✓ Creating virtual environment..."
python -m venv venv

# Activate virtual environment
echo ""
echo "✓ Activating virtual environment..."
# For bash/zsh
source venv/bin/activate
# For Windows cmd, use: venv\Scripts\activate

# Install dependencies
echo ""
echo "✓ Installing dependencies..."
pip install -r requirements.txt

# Generate sample resume
echo ""
echo "✓ Generating sample resume..."
python generate_sample_resume.py

# Run the app
echo ""
echo "✓ Starting AI Resume Analyzer..."
echo ""
echo "🎉 Opening browser to http://localhost:8501"
streamlit run main.py

echo ""
echo "✅ Done! The application is running."
