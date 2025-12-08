#!/bin/bash

# Video Downloader - Quick Start Script

echo "🎥 Video Downloader - Starting Django Backend"
echo "=============================================="
echo ""

# Navigate to backend directory
cd "$(dirname "$0")"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Please run: python3 -m venv venv"
    exit 1
fi

# Activate virtual environment
echo "✅ Activating virtual environment..."
source venv/bin/activate

# Check if dependencies are installed
if ! python -c "import django" 2>/dev/null; then
    echo "📦 Installing dependencies..."
    pip install -r requirements.txt
fi

# Run migrations if needed
echo "🔧 Running migrations..."
python manage.py migrate --no-input

# Start the server
echo ""
echo "🚀 Starting Django development server..."
echo "📍 Open your browser and navigate to: http://localhost:8000"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python manage.py runserver
