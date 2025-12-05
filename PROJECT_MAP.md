# Uyoga Project Map

## 📁 Complete Project Structure

```
Uyoga/
│
├── 📖 README.md                          # Full documentation
├── 🚀 QUICK_START.md                     # Get started in 5 minutes
├── setup.sh                              # Automated setup script
│
├── 🔧 backend/                           # Python FastAPI Backend
│   ├── main.py                           # ⭐ Entry point (uvicorn on port 8000)
│   ├── database.py                       # SQLite config + session management
│   ├── requirements.txt                  # pip install dependencies
│   ├── .env                              # Database URL & secrets
│   ├── .env.example                      # Environment template
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   └── models.py                     # ⭐ 8 SQLAlchemy ORM models:
│   │                                       # User, Crop, HealthCheck, Harvest,
│   │                                       # Expert, Handbook, HandbookPurchase,
│   │                                       # Payment, ExpertRequest
│   │
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── schemas.py                    # ⭐ Pydantic validation models
│   │
│   └── routers/
│       ├── __init__.py
│       ├── users.py                      # 👤 Register, profile, auth endpoints
│       ├── crops.py                      # 🌱 Crop tracking & health check logic
│       ├── experts.py                    # 👨‍🌾 Expert marketplace management
│       ├── handbooks.py                  # 📚 Guide catalog & purchases
│       └── payments.py                   # 💳 Payment processing
│
├── ⚛️  frontend/                         # React 18 Web Application
│   ├── package.json                      # npm install (React, Router, Axios)
│   ├── src/
│   │   ├── App.jsx                       # ⭐ Main router component
│   │   ├── App.css                       # ⭐ Branding colors + responsive layout
│   │   ├── index.jsx                     # React root
│   │   │
│   │   ├── pages/
│   │   │   ├── Home.jsx                  # 🏠 Hero + 3 feature cards
│   │   │   ├── CropHealth.jsx            # 🌡️ Health check form + assessment
│   │   │   ├── ExpertMarketplace.jsx     # 👨‍🌾 Filtered expert listing
│   │   │   ├── GrowerHandbook.jsx        # 📚 Handbook catalog + purchase flow
│   │   │   └── Dashboard.jsx             # 📊 User stats & activity feed
│   │
│   ├── components/                       # (Ready for reusable components)
│   └── public/
│       └── index.html
│
├── 📱 mobile/                            # React Native Mobile App
│   ├── package.json                      # npm install (React Native, Navigation)
│   ├── App.js                            # ⭐ Bottom tab navigator (4 tabs)
│   │                                       # Home, Crop Health, Experts, Profile
│   └── screens/                          # (Ready for individual screen components)
│
└── .github/
    └── copilot-instructions.md           # AI assistant context
```

---

## 🎯 What's Included (MVP Complete)

### Backend (FastAPI)
✅ **8 Database Models** - User, Crop, HealthCheck, Harvest, Expert, Handbook, Payment, ExpertRequest
✅ **5 API Routers** - 30+ endpoints total
✅ **Health Assessment Logic** - Temp 22-28°C, Humidity 70-90% conditions
✅ **Database Setup** - SQLite local, migrations-ready for PostgreSQL
✅ **Error Handling** - HTTP exceptions with proper status codes
✅ **CORS Enabled** - Ready for frontend integration

### Frontend (React)
✅ **5 Pages** - Home, Dashboard, Crop Health, Experts, Handbooks
✅ **Crop Health Form** - Real-time assessment with conditional logic
✅ **Expert Filtering** - Filter by specialty
✅ **Handbook Categories** - Beginner, Intermediate, Advanced
✅ **Responsive Design** - Mobile, tablet, desktop
✅ **Branding Applied** - Dark green, cream, brown color scheme

### Mobile (React Native)
✅ **4 Tab Navigation** - Home, Crop Health, Experts, Profile
✅ **Screen Stubs** - Ready for feature implementation
✅ **Styling** - React Native components with mobile-optimized UI

---

## 🚀 Next Steps (Development Road)

### 1. Backend Enhancements
- [ ] Add JWT authentication (secure endpoints)
- [ ] Image upload endpoint for crop photos
- [ ] M-Pesa/PesaPal payment webhook handlers
- [ ] Email notifications
- [ ] Admin panel endpoints

### 2. Frontend Integration
- [ ] Connect forms to actual API endpoints (replace mock data)
- [ ] Add Axios API service layer
- [ ] Implement user login/registration
- [ ] Add loading states and error handling
- [ ] Payment modal flow

### 3. Mobile Development
- [ ] Complete crop health form (mobile-optimized)
- [ ] Expert browsing and filtering
- [ ] Handbook viewer with PDF support
- [ ] Camera integration for crop photos
- [ ] Push notifications

### 4. Testing & Deployment
- [ ] Unit tests for health assessment logic
- [ ] API integration tests
- [ ] Frontend component tests
- [ ] Backend deployment (Heroku/Railway)
- [ ] Frontend deployment (Vercel/Netlify)
- [ ] Mobile app stores (TestFlight/Google Play)

---

## 🎨 Color Palette (Implemented)

- **Primary**: `#0E4C36` Dark Green (Trust, growth)
- **Secondary**: `#F3EFEA` Cream (Warmth, approachability)
- **Accent**: `#8B6F47` Brown (Earth, farming)
- **Growth**: `#5EBB5E` Green (Success, health)

---

## 📊 API Quick Reference

| Feature | Method | Endpoint | Status |
|---------|--------|----------|--------|
| Register | POST | `/api/users/register` | ✅ Ready |
| Get Crops | GET | `/api/crops/farmer/{id}` | ✅ Ready |
| Health Check | POST | `/api/crops/{id}/health-check` | ✅ Ready |
| List Experts | GET | `/api/experts/` | ✅ Ready |
| List Handbooks | GET | `/api/handbooks/` | ✅ Ready |
| Purchase Handbook | POST | `/api/handbooks/{id}/purchase` | ✅ Ready |
| Create Payment | POST | `/api/payments/` | ✅ Ready |

---

## 🔐 Security Notes

- ✅ Passwords hashed with bcrypt
- ⚠️ CORS open to "*" (configure per environment)
- ⚠️ JWT authentication needed for production
- ⚠️ Environment variables (.env) not in git

---

## 🤝 Contributing

This is your MVP foundation. Areas to enhance:
- User authentication & authorization
- Advanced UI components
- Performance optimization
- Analytics integration
- Multi-language support

---

**Questions?** 
- Check `/backend/main.py` for API structure
- View API docs at: http://localhost:8000/docs
- See QUICK_START.md for testing commands

**Uyoga** — Empowering Kenyan Mushroom Farmers 🍄🚀
