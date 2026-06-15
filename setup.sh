#!/bin/bash

echo "Stock Analysis Tool - Setup Script"
echo "===================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate
echo "✓ Virtual environment created"
echo ""

# Install dependencies
echo "Installing dependencies..."
cd backend
pip install --upgrade pip
pip install -r requirements.txt
echo "✓ Dependencies installed"
echo ""

# Setup .env file
echo "Setting up environment variables..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "✓ .env file created"
    echo ""
    echo "Please configure the following in .env:"
    echo "  - NEWS_API_KEY (get free key from https://newsapi.org/)"
    echo "  - Other APIs are 100% FREE with no keys needed!"
else
    echo "✓ .env file already exists"
fi

echo ""
echo "Setup complete!"
echo ""
echo "To start the application:"
echo "  1. Activate the virtual environment: source venv/bin/activate"
echo "  2. Get a FREE NewsAPI key from https://newsapi.org/"
echo "  3. Add your key to backend/.env"
echo "  4. Run the app: cd backend && python app.py"
echo "  5. Open http://localhost:5000 in your browser"
echo ""
