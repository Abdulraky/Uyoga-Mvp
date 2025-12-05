# Uyoga Quick Start Guide

## 🚀 Start the Project

### Backend (FastAPI)
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```
✓ API will run at: http://localhost:8000
✓ Interactive docs: http://localhost:8000/docs

### Frontend (React)
```bash
cd frontend
npm install
npm start
```
✓ App will open at: http://localhost:3000

### Mobile (React Native)
```bash
cd mobile
npm install
npm run android    # or npm run ios
```

---

## 📋 Testing the API

Use **FastAPI Interactive Docs** at http://localhost:8000/docs to test:

### 1. Register a Farmer
```json
POST /api/users/register
{
  "name": "John Farmer",
  "email": "john@mushroom.ke",
  "phone": "+254712345678",
  "location": "Nairobi",
  "role": "farmer",
  "password": "secure123"
}
```

### 2. Create a Crop
```json
POST /api/crops/?farmer_id=1
{
  "crop_name": "Oyster Batch 1",
  "mushroom_type": "oyster",
  "location": "Nairobi/Makadara",
  "stage": "spawn_running",
  "temperature": 25,
  "humidity": 80,
  "substrate": "sawdust",
  "has_mold": false,
  "notes": "Looking good so far"
}
```

### 3. Perform Health Check
```json
POST /api/crops/1/health-check
{
  "crop_id": 1,
  "temperature": 25,
  "humidity": 82,
  "observations": "No visible issues"
}
```

✓ Should return: "Your crop conditions look healthy"

### 4. Add an Expert
```json
POST /api/experts/?user_id=2
{
  "specialty": "spawn_supply",
  "bio": "Supplier of quality oyster spawn",
  "consultation_fee": 0
}
```

### 5. List Experts
```
GET /api/experts/
```

### 6. Add a Handbook
```json
POST /api/handbooks/
{
  "title": "Beginner's Oyster Growing Guide",
  "description": "Start your first mushroom crop",
  "pdf_url": "https://example.com/guide.pdf",
  "price": 299,
  "author": "Dr. Jane Wambui",
  "category": "beginner"
}
```

---

## 🎨 Frontend Features (Already Built)

- ✓ **Home Page** - Welcome with 3 feature cards
- ✓ **Crop Health Check** - Form with real-time assessment
- ✓ **Expert Marketplace** - Filter by specialty, view profiles
- ✓ **Grower's Handbook** - Browse categories, purchase guides
- ✓ **Dashboard** - View stats and recent activity
- ✓ **Responsive Design** - Works on desktop & tablets

### Try the Frontend:
1. Open http://localhost:3000
2. Click "Check Crop Health"
3. Fill form with sample data:
   - Temperature: 25°C
   - Humidity: 80%
   - Substrate: sawdust
   - No mold
4. See instant assessment!

---

## 📱 Mobile Features

Tab-based navigation with:
- Home (Quick access)
- Crop Health (Form placeholder)
- Experts (Browse)
- Profile (Dashboard)

---

## 🔐 Next Steps

1. **Add Authentication**
   - Uncomment JWT logic in `backend/routers/users.py`
   - Add token endpoints

2. **Connect Frontend to Backend**
   - Update `frontend/src/services/api.js` with Axios calls
   - Replace mock data in pages with API calls

3. **Add Image Upload**
   - Multer endpoint in backend for crop photos
   - Upload to folder or S3

4. **Payment Integration**
   - Add M-Pesa webhook endpoint
   - Update payment status on confirmation

5. **Deploy**
   - Backend: Heroku, Railway, or AWS
   - Frontend: Vercel, Netlify
   - Mobile: TestFlight/Google Play

---

## 🆘 Troubleshooting

### Backend won't start?
```bash
# Check Python version
python --version

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Clear SQLite cache
rm uyoga.db
python main.py
```

### Frontend won't start?
```bash
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
npm start
```

### CORS errors?
- Backend CORS is enabled for "*"
- In production, restrict to specific domains in `main.py`

---

**Questions?** Check API docs at http://localhost:8000/docs
