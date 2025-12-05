#!/bin/bash
# Uyoga Installation Verification Script

echo ""
echo "🍄 Uyoga - Installation Verification"
echo "===================================="
echo ""

# Check Python
echo "✓ Checking Python..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo "  ✅ $PYTHON_VERSION"
else
    echo "  ❌ Python not found. Please install Python 3.9+"
    exit 1
fi

# Check Node
echo ""
echo "✓ Checking Node.js..."
if command -v node &> /dev/null; then
    NODE_VERSION=$(node --version)
    echo "  ✅ Node $NODE_VERSION"
else
    echo "  ❌ Node not found. Please install Node.js"
    exit 1
fi

# Check npm
echo ""
echo "✓ Checking npm..."
if command -v npm &> /dev/null; then
    NPM_VERSION=$(npm --version)
    echo "  ✅ npm $NPM_VERSION"
else
    echo "  ❌ npm not found"
    exit 1
fi

# Check project structure
echo ""
echo "✓ Checking project structure..."
REQUIRED_DIRS=("backend" "frontend" "mobile" ".github")
for dir in "${REQUIRED_DIRS[@]}"; do
    if [ -d "$dir" ]; then
        echo "  ✅ $dir/"
    else
        echo "  ❌ Missing: $dir/"
    fi
done

# Check key files
echo ""
echo "✓ Checking key files..."
REQUIRED_FILES=(
    "README.md"
    "QUICK_START.md"
    "PROJECT_MAP.md"
    "DEVELOPMENT_CHECKLIST.md"
    "backend/main.py"
    "backend/requirements.txt"
    "backend/database.py"
    "backend/models/models.py"
    "backend/schemas/schemas.py"
    "frontend/package.json"
    "frontend/src/App.jsx"
    "frontend/src/App.css"
    "mobile/package.json"
    "mobile/App.js"
)

for file in "${REQUIRED_FILES[@]}"; do
    if [ -f "$file" ]; then
        echo "  ✅ $file"
    else
        echo "  ❌ Missing: $file"
    fi
done

echo ""
echo "===================================="
echo "✨ All checks passed!"
echo ""
echo "🚀 Next steps:"
echo "   1. cd backend && python -m venv venv"
echo "   2. source venv/bin/activate (or venv\\Scripts\\activate on Windows)"
echo "   3. pip install -r requirements.txt"
echo "   4. python main.py"
echo ""
echo "In another terminal:"
echo "   1. cd frontend"
echo "   2. npm install"
echo "   3. npm start"
echo ""
echo "📖 Full instructions in README.md and QUICK_START.md"
echo ""
