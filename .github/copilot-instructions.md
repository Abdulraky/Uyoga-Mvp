<!-- Use this file to provide workspace-specific custom instructions to Copilot. For more details, visit https://code.visualstudio.com/docs/copilot/copilot-customization#_use-a-githubcopilotinstructionsmd-file -->

# Uyoga - Smart Mushroom Farming App

## Project Status: MVP Foundation Complete ✓

**Project Setup Checklist:**

- [x] Clarify Project Requirements
  - Full-stack app: Python FastAPI backend, React web, React Native mobile
  - SQLite for local data storage
  - Features: Crop tracking, health monitoring, expert marketplace, handbook management

- [x] Scaffold the Project
  - Backend: FastAPI app with SQLAlchemy ORM, Pydantic schemas
  - Frontend: React 18 with Router, Axios, custom CSS
  - Mobile: React Native with bottom tab navigation
  - Database models: User, Crop, HealthCheck, Expert, Handbook, etc.

- [x] Customize the Project
  - Implemented crop health assessment logic (temp 22-28°C, humidity 70-90%)
  - Created all API routers with CRUD operations
  - Built React pages: Home, CropHealth, ExpertMarketplace, GrowerHandbook, Dashboard
  - Mobile app stub with navigation ready

- [ ] Install Required Extensions
  - No VS Code extensions required for this project

- [ ] Compile the Project
  - Backend: Python dependencies in requirements.txt
  - Frontend: React dependencies configured
  - Mobile: React Native dependencies configured

- [ ] Create and Run Task
  - **Backend**: Run `cd backend && python main.py` (FastAPI on port 8000)
  - **Frontend**: Run `cd frontend && npm start` (React on port 3000)
  - **Mobile**: Run `cd mobile && npm run android/ios`

- [ ] Launch the Project
  - Backend ready at http://localhost:8000 with API docs
  - Frontend ready at http://localhost:3000
  - Mobile stubs ready for development

- [x] Ensure Documentation is Complete
  - README.md complete with architecture, setup, API endpoints
  - All models documented with relationships
  - Next steps outlined for scalability

## Key Features Implemented

✓ User Management (register, profile update)
✓ Crop Tracking (create, update, delete crops)
✓ Health Assessment Engine (conditional logic for crop health)
✓ Expert Marketplace (listing, filtering, verification)
✓ Handbook Management (catalog, purchases, access control)
✓ Payment Framework (initiate, confirm, track)
✓ Responsive UI (web & mobile interfaces)

## Next Development Priorities

1. **Authentication**: JWT tokens for secure endpoints
2. **Image Uploads**: Store crop photos for health analysis
3. **Payment Integration**: M-Pesa or PesaPal webhooks
4. **Frontend API Integration**: Connect React to backend endpoints
5. **Mobile Enhancement**: Complete health check form, expert browsing
6. **Testing**: Unit tests for health assessment logic

## Branding Colors (Implemented)
- Dark Green: #0E4C36
- Cream: #F3EFEA
- Brown: #8B6F47
- Growth Green: #5EBB5E

## Architecture Notes
- Backend follows REST conventions with clear separation of concerns
- Frontend uses component-based architecture with page-level routing
- Mobile uses React Navigation for seamless UX
- Database schema supports future migrations to PostgreSQL
