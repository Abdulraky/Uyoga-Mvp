# Uyoga - Smart Mushroom Farming Companion

🍄 A comprehensive digital platform empowering mushroom farmers in Kenya with crop tracking, expert marketplace, and growing guides.

## Project Overview

Uyoga is a full-stack application designed to support mushroom farmers at all levels with:
- **Crop Health Monitoring** - Real-time temperature/humidity tracking with AI-powered health assessments
- **Expert Marketplace** - Connect with verified farming experts for consulting, supplies, and market access
- **Grower's Handbook** - Access curated growing guides for all experience levels
- **Payment Integration** - Seamless M-Pesa and card payment options

## Project Structure

```
Uyoga/
├── backend/                 # Python FastAPI backend
│   ├── main.py             # Application entry point
│   ├── database.py         # Database configuration
│   ├── requirements.txt    # Python dependencies
│   ├── models/
│   │   └── models.py       # SQLAlchemy ORM models
│   ├── routers/
│   │   ├── users.py        # User management endpoints
│   │   ├── crops.py        # Crop tracking & health check
│   │   ├── experts.py      # Expert marketplace endpoints
│   │   ├── handbooks.py    # Handbook management
│   │   └── payments.py     # Payment processing
│   └── schemas/
│       └── schemas.py      # Pydantic validation schemas
├── frontend/               # React web application
│   ├── package.json
│   ├── src/
│   │   ├── App.jsx        # Main app component
│   │   ├── App.css        # Styling (dark green #0E4C36, cream #F3EFEA, growth green #5EBB5E)
│   │   ├── index.jsx
│   │   ├── pages/
│   │   │   ├── Home.jsx           # Landing page with 3 feature cards
│   │   │   ├── CropHealth.jsx     # Health check form & assessment
│   │   │   ├── ExpertMarketplace.jsx  # Expert filtering & listing
│   │   │   ├── GrowerHandbook.jsx     # Handbook catalog & purchases
│   │   │   └── Dashboard.jsx          # User dashboard
│   │   └── components/
│   └── public/
│       └── index.html
├── mobile/                 # React Native mobile app
│   ├── package.json
│   ├── App.js             # Bottom tab navigation
│   └── screens/           # (placeholder for development)
└── README.md              # This file
```

## Tech Stack

### Backend
- **Framework**: FastAPI (Python 3.9+)
- **Database**: SQLite (local) / PostgreSQL (production ready)
- **ORM**: SQLAlchemy 2.0
- **Validation**: Pydantic
- **Password**: bcrypt via passlib
- **ASGI Server**: Uvicorn

### Frontend
- **Framework**: React 18.2
- **Routing**: React Router v6
- **Styling**: Custom CSS + Tailwind-ready
- **State Management**: Zustand (optional)
- **HTTP Client**: Axios

### Mobile
- **Framework**: React Native 0.72
- **Navigation**: React Navigation
- **Styling**: React Native StyleSheet

### Color Scheme (Branding)
- **Primary**: Dark Green `#0E4C36`
- **Secondary**: Cream `#F3EFEA`
- **Accent**: Brown `#8B6F47`
- **Growth Theme**: Green `#5EBB5E`

## API Endpoints

### Users
- `POST /api/users/register` - Register new user
- `GET /api/users/{user_id}` - Get user profile
- `PUT /api/users/{user_id}` - Update profile
- `DELETE /api/users/{user_id}` - Delete account

### Crops
- `POST /api/crops/` - Create crop entry
- `GET /api/crops/farmer/{farmer_id}` - List farmer's crops
- `GET /api/crops/{crop_id}` - Get crop details
- `PUT /api/crops/{crop_id}` - Update crop
- `POST /api/crops/{crop_id}/health-check` - Perform health assessment
- `GET /api/crops/{crop_id}/health-history` - View assessment history
- `DELETE /api/crops/{crop_id}` - Delete crop

### Experts
- `POST /api/experts/` - Create expert profile
- `GET /api/experts/` - List verified experts (optional filter by specialty)
- `GET /api/experts/{expert_id}` - Get expert details
- `PUT /api/experts/{expert_id}` - Update profile
- `POST /api/experts/{expert_id}/verify` - Admin: Verify expert

### Handbooks
- `POST /api/handbooks/` - Create handbook
- `GET /api/handbooks/` - List handbooks (optional category filter)
- `GET /api/handbooks/{handbook_id}` - Get details
- `PUT /api/handbooks/{handbook_id}` - Update handbook
- `POST /api/handbooks/{handbook_id}/purchase` - Purchase/unlock
- `GET /api/handbooks/user/{user_id}/handbooks` - User's purchased guides

### Payments
- `POST /api/payments/` - Initiate payment
- `GET /api/payments/{payment_id}` - Check payment status
- `PUT /api/payments/{payment_id}/confirm` - Confirm payment (webhook)
- `GET /api/payments/user/{user_id}/payments` - User's payment history

## Getting Started

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

5. **Run migrations and start server**
   ```bash
   python main.py
   ```
   
   API will be available at: `http://localhost:8000`
   API Docs: `http://localhost:8000/docs`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start development server**
   ```bash
   npm start
   ```
   
   App will open at: `http://localhost:3000`

### Mobile Setup

1. **Navigate to mobile directory**
   ```bash
   cd mobile
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Run on Android/iOS**
   ```bash
   npm run android  # or npm run ios
   ```

## Key Features Implementation

### 1. Crop Health Check
- Form collects: farmer name, location, crop stage, temperature, humidity, substrate, mold presence
- Logic conditions:
  - ✓ Healthy: 22-28°C AND 70-90% humidity AND no mold
  - ⚠ Stressed: Outside optimal ranges
  - 🚨 Critical: Mold detected or extreme conditions
- Instant feedback with actionable recommendations

### 2. Expert Marketplace
- Experts filtered by specialty: Spawn Supply, Substrate, Market Access, General Consulting
- Display verified badge, rating, consultation fee
- Request callback functionality (future: payments for consultation)

### 3. Grower's Handbook
- Categories: Beginner, Intermediate, Advanced
- Payment flow: Select → View details → Pay (M-Pesa/Card) → Download PDF
- User ownership tracking in HandbookPurchase model

### 4. Admin Panel (Future)
- Manage users and experts
- Verify expert profiles
- Monitor payments and transactions
- View analytics

## Database Models

All models include timestamps (`created_at`, `updated_at`) for audit trails.

- **User** - Farmer, Expert, Admin roles
- **Crop** - Crop entries with health status tracking
- **HealthCheck** - Historical health assessments per crop
- **Harvest** - Yield records
- **Expert** - Expert profiles with specialty and rating
- **Handbook** - Growing guides catalog
- **HandbookPurchase** - Purchase/access tracking
- **Payment** - Payment transaction records
- **ExpertRequest** - Farmer-expert request matching

## Environment Variables

```env
DATABASE_URL=sqlite:///./uyoga.db
SECRET_KEY=your-secret-key-change-in-production
DEBUG=True
```

## Next Steps & Scalability

### Phase 2: Enhanced Features
- [ ] JWT authentication
- [ ] Image upload for crop photos
- [ ] Google Sheets integration (sync crop data)
- [ ] M-Pesa STK Push integration
- [ ] Push notifications
- [ ] AI-powered photo health analysis
- [ ] Community forum

### Phase 3: Scale
- [ ] PostgreSQL database
- [ ] Cloud deployment (AWS/Heroku)
- [ ] AWS S3 for file storage
- [ ] Redis caching
- [ ] WebSocket for real-time updates
- [ ] Advanced analytics dashboard

### Phase 4: Business
- [ ] Expert payment system
- [ ] Commission tracking
- [ ] Subscription tiers
- [ ] SMS notifications
- [ ] Multi-language support (Swahili)

## File Upload & Documentation Analysis

To analyze your `.docx` files:
1. Supported formats: PDF, DOCX, TXT
2. Extract requirements and integrate into models/endpoints
3. Update this README with findings

## Contributing

This is the MVP foundation. Feel free to:
- Add new features
- Improve UI/UX
- Add tests
- Optimize database queries
- Enhance mobile experience

## Support

For questions or issues:
- Review API docs at `http://localhost:8000/docs`
- Check model schemas in `backend/schemas/schemas.py`
- Review router implementations in `backend/routers/`

---

**Uyoga** - Empowering mushroom farmers with technology. 🍄🚀
