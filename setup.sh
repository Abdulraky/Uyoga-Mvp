#!/bin/bash
# Uyoga Setup Script

echo "🍄 Setting up Uyoga - Smart Mushroom Farming App"
echo "================================================"

# Backend setup
echo ""
echo "📦 Setting up Backend..."
cd backend
python -m venv venv
source venv/bin/activate 2>/dev/null || source venv/Scripts/activate 2>/dev/null
pip install -r requirements.txt
echo "✓ Backend dependencies installed"

# Frontend setup
echo ""
echo "⚛️  Setting up Frontend..."
cd ../frontend
npm install
echo "✓ Frontend dependencies installed"

# Mobile setup
echo ""
echo "📱 Setting up Mobile..."
cd ../mobile
npm install
echo "✓ Mobile dependencies installed"

echo ""
echo "================================================"
echo "✨ Setup complete!"
echo ""
echo "🚀 Start the application:"
echo "   Terminal 1 (Backend): cd backend && source venv/bin/activate && python main.py"
echo "   Terminal 2 (Frontend): cd frontend && npm start"
echo ""
echo "📖 Documentation: Check README.md and QUICK_START.md"
echo "🔗 API Docs: http://localhost:8000/docs"
echo ""
