# Week 2 Implementation Guide - Quick Reference

**Status:** Ready to start Monday  
**Timeline:** 5 business days  
**Deliverable:** Free MVP + Premium Infrastructure  

---

## **PRE-WEEK 2 CHECKLIST (This Week)**

Complete by **Sunday EOD** before Week 2 starts:

### **1. Safaricom M-Pesa Account Setup**
- [x] Go to https://developer.safaricom.co.ke
- [x] Sign up as business
- [x] Complete KYC (ID + business registration)
- [x] Get Paybill number
- [x] Obtain API credentials (Consumer Key + Secret)
- [x] **Save:** Credentials in `/backend/.env`
```
MPESA_CONSUMER_KEY=qasszcms4hG6YY2UohlEGO6iOGpEBKLNY8je4LyjBAJXk0vL
MPESA_CONSUMER_SECRET=5X7Co96Rkw6sasUSNaeSm5kuvkRyotKMCFp5WUGvGRER2qCQtGkjPJ35CfBHBceJ
MPESA_PAYBILL=174379
MPESA_SHORTCODE=N/A
MPESA_PASSKEY=xxxxxxxxxxxxx
```

### **2. Video Recording (5 videos) - DEFERRED**
**Will add YouTube links once videos are recorded**
- [ ] Video 1: "Button Mushroom Master - Intro" (5 min)
- [ ] Video 2: "From Spawn to Bag" (10 min)
- [ ] Video 3: "Colonization: Week 2-3" (8 min)
- [ ] Video 4: "Pinning & Fruiting" (12 min)
- [ ] Video 5: "Harvest to Profit" (10 min)

**Timeline:** Record this week, add URLs to system Week 3

### **3. Premium Guide PDFs (5 guides) - DEFERRED**
**Will add PDF links once guides are written**
- [ ] Guide 1: "Button Mushroom: Advanced Contamination Prevention" (500 KES)
- [ ] Guide 2: "Oyster Mushroom: 50% Yield Boost Secrets" (500 KES)
- [ ] Guide 3: "Marketplace Mastery: Get 30% Higher Prices" (1,000 KES)
- [ ] Guide 4: "Disease Emergency Kit: Quick Diagnosis" (500 KES)
- [ ] Guide 5: "Profitability Blueprint: Monthly Tracking" (500 KES)

**Timeline:** Write guides this week, add PDFs to system Week 3

### **4. Beta Testers**
- [ ] Identify 10 beta testers
- [ ] Collect phone numbers (format: 254XXXXXXXXX)
- [ ] Get M-Pesa test credentials from Safaricom
- [ ] **Save:** Numbers in `/backend/test_users.txt`

---

## **WEEK 2: DAILY BREAKDOWN**

### **MONDAY: Dashboard + Cycle Manager**

**Backend:**
- ✅ Already done from Week 1
- Endpoints: `POST /api/production-cycles/`, `GET /api/production-cycles/`

**Frontend tasks:**
1. Enhance `Dashboard.jsx`
   - Show active cycles (or empty state)
   - Display: Cycle #, Mushroom Type, Status, Expected Yield
   - Key metrics card: Total Cost, Total Revenue, Total Profit

2. Create `ProductionCycles.jsx` page
   - List all cycles
   - Click cycle → Goes to details

3. Create `ProductionCycleForm.jsx` component
   - Modal with form fields
   - Submit → calls API → Add to list

**Deliverable by EOD:** Dashboard shows cycles, can create new cycle

---

### **TUESDAY-WEDNESDAY: Inventory + Financial Tracker**

**Frontend tasks:**
1. Create `InventoryManager.jsx`
   - Add button → Modal form
   - Table: Item | Qty | Unit Cost | Total Cost
   - Delete row buttons
   - **Real-time:** Total cost updates as you add items

2. Create `FinancialSummary.jsx`
   - Fetch from `/api/production-cycles/{id}/financials`
   - Display boxes: Input Costs | Labour | Transport | Other | Total Costs
   - Display: Total Revenue (from harvests)
   - **Calculate:** Profit = Revenue - Costs

**Backend:**
- Add endpoints to `/routers/production_cycles.py` (already done Week 1)

**Deliverable by EOD:** Can track inputs, see costs auto-calculate

---

### **WEDNESDAY-THURSDAY: Harvest Logbook + PDF Export**

**Frontend tasks:**
1. Create `HarvestLogForm.jsx`
   - Input: Date, Qty (kg), Grade, Buyer, Price/kg
   - Submit → calls API
   - Auto-calc: Revenue = Qty × Price

2. Create `HarvestLogTable.jsx`
   - Fetch from `/api/production-cycles/{id}/harvest-log`
   - Table: Date | Qty | Grade | Buyer | Price | Revenue
   - Delete buttons

3. Create PDF export function
   ```javascript
   // /src/services/export.js
   import jsPDF from "jspdf";
   import autoTable from "jspdf-autotable";
   
   export const exportHarvestToPDF = (cycle, harvests) => {
     const doc = new jsPDF();
     doc.text(`Harvest Report - Cycle ${cycle.cycle_number}`, 10, 10);
     
     autoTable(doc, {
       head: [["Date", "Qty (kg)", "Grade", "Buyer", "Price/kg", "Revenue"]],
       body: harvests.map(h => [...])
     });
     
     doc.save(`harvest_cycle_${cycle.id}.pdf`);
   };
   ```

**Install:** `npm install jspdf jspdf-autotable`

**Deliverable by EOD:** Full harvest tracking + PDF export working

---

### **THURSDAY-FRIDAY: Premium Infrastructure**

**Backend tasks (2-3 hours):**
1. Add models to `/models/models.py`
   - `PremiumGuide`
   - `VideoCourse`
   - `Purchase`

2. Add schemas to `/schemas/schemas.py`
   - `PremiumGuideResponse`
   - `VideoCourseResponse`
   - `PurchaseResponse`

3. Create `/routers/premium.py`
   - `GET /api/premium/guides` → list guides
   - `GET /api/premium/courses` → list courses
   - `GET /api/premium/purchases/me` → my purchases

4. Update `main.py`
   - Import and register premium router

**Frontend tasks (2-3 hours):**
1. Create `PremiumContent.jsx` page
   - Two sections: Guides | Courses
   - Each shows cards with:
     - Title, Description
     - Price (with 🔒 lock icon)
     - "Buy Now" button

2. Create `GuideCard.jsx` component
   - Shows guide info
   - Click "Buy Now" → Opens `PaymentModal.jsx` (placeholder for now)

3. Create `CourseCard.jsx` component
   - Shows course info
   - Click "Buy Now" → Opens `PaymentModal.jsx`

4. Create `PaymentModal.jsx` (placeholder)
   - Shows "Enter phone number"
   - "Proceed to Payment" button (does nothing yet - Week 3)
   - Can close modal

5. Create `/src/services/api.js`
   ```javascript
   import axios from 'axios';
   
   const API_BASE = 'http://localhost:8000/api';
   
   export const api = axios.create({
     baseURL: API_BASE,
     headers: {
       'Content-Type': 'application/json',
     }
   });
   
   // Premium endpoints
   export const getPremiumGuides = () => api.get('/premium/guides');
   export const getVideoCourses = () => api.get('/premium/courses');
   export const getMyPurchases = (userId) => api.get(`/premium/purchases/me`);
   ```

**Deliverable by EOD:** Premium page with locked content, payment button visible

---

## **END OF WEEK 2 CHECKLIST**

- [ ] Free MVP fully functional
  - [ ] Dashboard shows cycles
  - [ ] Can create new cycles
  - [ ] Inventory tracking working
  - [ ] Financial summary showing costs/profit
  - [ ] Harvest logbook working
  - [ ] PDF export working
  
- [ ] Premium infrastructure ready
  - [ ] Backend models created
  - [ ] Premium endpoints working
  - [ ] Premium Content page displays guides/courses
  - [ ] Paywall visible (button visible but not functional)
  - [ ] API service layer created

- [ ] Ready for Week 3
  - [ ] All 5 guides written and ready to upload
  - [ ] All 5 videos on YouTube and links saved
  - [ ] M-Pesa credentials obtained
  - [ ] 10 beta testers ready with phone numbers

---

## **IMPORTANT FILES TO CREATE/MODIFY**

### **Backend Files:**
```
/models/models.py - ADD: PremiumGuide, VideoCourse, Purchase
/schemas/schemas.py - ADD: Premium schemas
/routers/premium.py - NEW FILE
/main.py - MODIFY: Add premium router
```

### **Frontend Files:**
```
/src/pages/Dashboard.jsx - MODIFY: Enhance
/src/pages/ProductionCycles.jsx - NEW
/src/pages/PremiumContent.jsx - NEW

/src/components/
  ProductionCycleForm.jsx - NEW
  InventoryManager.jsx - NEW
  FinancialSummary.jsx - NEW
  HarvestLogForm.jsx - NEW
  HarvestLogTable.jsx - NEW
  GuideCard.jsx - NEW
  CourseCard.jsx - NEW
  PaymentModal.jsx - NEW

/src/services/
  api.js - NEW (centralized API calls)
  export.js - NEW (PDF export utilities)
```

---

## **DEPENDENCIES TO INSTALL**

```bash
# Frontend (if not already installed)
npm install jspdf jspdf-autotable axios

# Backend (if not already installed)
pip install pydantic sqlalchemy
```

---

## **KEYBOARD SHORTCUTS FOR THIS WEEK**

**Start backend:**
```bash
/Users/abduliraki/Uyoga/backend/venv/bin/python3 /Users/abduliraki/Uyoga/backend/main.py
```

**Start frontend:**
```bash
cd /Users/abduliraki/Uyoga/frontend && npm start
```

**View API docs:**
```
http://localhost:8000/docs
```

**View app:**
```
http://localhost:3000
```

---

## **WEEK 2 SUCCESS CRITERIA**

By Friday EOD:
- ✅ Free MVP is 100% functional (can do full cycle from start to harvest)
- ✅ Premium section is visible with paywall
- ✅ No errors in console or backend logs
- ✅ All API endpoints working
- ✅ Ready to pivot to M-Pesa integration in Week 3

---

## **WHEN YOU START WEEK 2**

1. I'll create all the files for you
2. You integrate them into your project
3. We test everything together
4. By Friday: Free MVP complete

**See you Monday!** 🚀
