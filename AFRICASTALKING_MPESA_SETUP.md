# AfricasTalking + M-Pesa Implementation Guide

**Status**: Ready to implement  
**Timeline**: Week 2 (This week)  
**Estimated Time**: 4-6 hours

---

## 🎯 What We Need

### 1️⃣ **AfricasTalking (SMS/OTP)**

#### **Credentials to Get:**
```
API Key: Your unique AfricasTalking API key
Username: Your AfricasTalking username
```

#### **How to Get:**
1. Go to https://africastalking.com
2. Sign up (free)
3. Go to Dashboard → API Keys → Copy API Key
4. Go to Settings → Username (copy it)

#### **What it does:**
- Send OTP SMS to farmers
- Send notifications
- All communication with users

#### **Cost:**
- ~KES 0.50 per SMS
- 1,000 free SMS on signup
- ~KES 5,000/month for 10k SMS

#### **Backend Implementation:**

**1. Install package** (already in requirements via `requests`):
```bash
pip install requests  # Already installed
```

**2. Add to `.env`:**
```
AFRICASTALKING_API_KEY=your_api_key_here
AFRICASTALKING_USERNAME=your_username_here
```

**3. Create `backend/services/sms_service.py`:**
```python
import requests
import os
from typing import Optional

class AfricasTalkingSMSService:
    def __init__(self):
        self.api_key = os.getenv("AFRICASTALKING_API_KEY")
        self.username = os.getenv("AFRICASTALKING_USERNAME")
        self.api_url = "https://api.sandbox.africastalking.com"  # Use sandbox for testing
        self.headers = {
            "Accept": "application/json",
            "Content-Type": "application/x-www-form-urlencoded",
            "apiKey": self.api_key
        }
    
    def send_sms(self, phone: str, message: str) -> dict:
        """Send SMS to a phone number"""
        # Format phone: 254712345678
        payload = {
            "username": self.username,
            "to": phone,
            "message": message
        }
        
        try:
            response = requests.post(
                f"{self.api_url}/version1/messaging",
                headers=self.headers,
                data=payload
            )
            return response.json()
        except Exception as e:
            return {"error": str(e)}
    
    def send_otp(self, phone: str, otp_code: str) -> dict:
        """Send OTP SMS"""
        message = f"Your Uyoga verification code is: {otp_code}. Valid for 10 minutes."
        return self.send_sms(phone, message)
    
    def send_notification(self, phone: str, title: str, message: str) -> dict:
        """Send notification SMS to farmer"""
        full_message = f"{title}\n{message}"
        return self.send_sms(phone, full_message)
```

**4. Use in OTP router:**
```python
from services.sms_service import AfricasTalkingSMSService

sms = AfricasTalkingSMSService()

# In send_otp endpoint:
sms.send_otp(phone, otp_code)
```

---

### 2️⃣ **M-Pesa (Payments)**

#### **Credentials to Get:**
```
Consumer Key: From M-Pesa Daraja portal
Consumer Secret: From M-Pesa Daraja portal
Business Short Code: Your business code (e.g., 174379)
Pass Key: From M-Pesa Daraja portal
```

#### **How to Get:**
1. Go to https://developer.safaricom.co.ke
2. Sign up with business email (free)
3. Create new app → Choose "Lipa na M-Pesa Online"
4. You get:
   - Consumer Key
   - Consumer Secret
   - Business Short Code (provided)
   - Passkey (provided)

#### **What it does:**
- Process payments for handbook purchases
- Send payment prompts to farmers
- Confirm payment status
- Receive payment notifications

#### **Cost:**
- KES 33 + 2.5% per transaction
- ~KES 4,600/month for 100 transactions of KES 500
- Free sandbox for testing

#### **Backend Implementation:**

**1. Install package:**
```bash
pip install requests  # Already installed
```

**2. Add to `.env`:**
```
MPESA_CONSUMER_KEY=your_consumer_key
MPESA_CONSUMER_SECRET=your_consumer_secret
MPESA_BUSINESS_SHORTCODE=174379
MPESA_PASSKEY=your_passkey
MPESA_CALLBACK_URL=https://yourdomain.com/api/payments/callback
```

**3. Create `backend/services/mpesa_service.py`:**
```python
import requests
import os
from datetime import datetime
import base64
import json

class MPesaService:
    def __init__(self):
        self.consumer_key = os.getenv("MPESA_CONSUMER_KEY")
        self.consumer_secret = os.getenv("MPESA_CONSUMER_SECRET")
        self.business_shortcode = os.getenv("MPESA_BUSINESS_SHORTCODE")
        self.passkey = os.getenv("MPESA_PASSKEY")
        self.callback_url = os.getenv("MPESA_CALLBACK_URL")
        self.sandbox_url = "https://sandbox.safaricom.co.ke"
        self.live_url = "https://api.safaricom.co.ke"
        self.current_url = self.sandbox_url  # Use sandbox for testing
    
    def get_access_token(self) -> str:
        """Get OAuth access token from M-Pesa"""
        auth_string = f"{self.consumer_key}:{self.consumer_secret}"
        encoded = base64.b64encode(auth_string.encode()).decode()
        headers = {"Authorization": f"Basic {encoded}"}
        
        response = requests.get(
            f"{self.current_url}/oauth/v1/generate?grant_type=client_credentials",
            headers=headers
        )
        return response.json()["access_token"]
    
    def initiate_stk_push(self, phone: str, amount: int, reference: str, description: str) -> dict:
        """Send STK push (payment prompt) to farmer's phone"""
        # Format phone: 254712345678
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        
        # Create password
        data_string = f"{self.business_shortcode}{self.passkey}{timestamp}"
        password = base64.b64encode(data_string.encode()).decode()
        
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.get_access_token()}"
        }
        
        payload = {
            "BusinessShortCode": self.business_shortcode,
            "Password": password,
            "Timestamp": timestamp,
            "TransactionType": "CustomerPayBillOnline",
            "Amount": amount,
            "PartyA": phone,
            "PartyB": self.business_shortcode,
            "PhoneNumber": phone,
            "CallBackURL": self.callback_url,
            "AccountReference": reference,
            "TransactionDesc": description
        }
        
        try:
            response = requests.post(
                f"{self.current_url}/mpesa/stkpush/v1/processrequest",
                json=payload,
                headers=headers
            )
            return response.json()
        except Exception as e:
            return {"error": str(e)}
    
    def query_stk_status(self, checkout_request_id: str) -> dict:
        """Check if payment was completed"""
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        data_string = f"{self.business_shortcode}{self.passkey}{timestamp}"
        password = base64.b64encode(data_string.encode()).decode()
        
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.get_access_token()}"
        }
        
        payload = {
            "BusinessShortCode": self.business_shortcode,
            "Password": password,
            "Timestamp": timestamp,
            "CheckoutRequestID": checkout_request_id
        }
        
        try:
            response = requests.post(
                f"{self.current_url}/mpesa/stkpushquery/v1/query",
                json=payload,
                headers=headers
            )
            return response.json()
        except Exception as e:
            return {"error": str(e)}
```

**4. Use in payments router:**
```python
from services.mpesa_service import MPesaService

mpesa = MPesaService()

# To initiate payment:
response = mpesa.initiate_stk_push(
    phone="254712345678",
    amount=500,
    reference="HANDBOOK-001",
    description="Pest Management Handbook"
)

# CheckoutRequestID from response - save this
# Later, query status:
status = mpesa.query_stk_status(checkout_request_id)
```

---

## 📋 Implementation Checklist

### Backend Setup:
- [ ] Add `.env` credentials for both services
- [ ] Create `services/sms_service.py`
- [ ] Create `services/mpesa_service.py`
- [ ] Add endpoints for payment initiation
- [ ] Add endpoints for payment callback
- [ ] Add endpoints to check payment status
- [ ] Update OTP router to use SMS service
- [ ] Update handbook purchase to trigger M-Pesa payment

### Frontend Setup:
- [ ] Add payment modal in handbook purchase flow
- [ ] Show payment status to user
- [ ] Display success/failure messages
- [ ] Add M-Pesa phone input field

### Testing:
- [ ] Test SMS with free tier
- [ ] Test M-Pesa STK push in sandbox
- [ ] Test callback handling
- [ ] Test payment confirmation

---

## 🔑 Quick Setup Steps

### **Step 1: Get AfricasTalking API Key** (5 min)
```bash
# 1. Visit https://africastalking.com
# 2. Sign up (free)
# 3. Go to Dashboard → Settings → API Keys
# 4. Copy your API Key and Username
```

### **Step 2: Get M-Pesa Credentials** (10 min)
```bash
# 1. Visit https://developer.safaricom.co.ke
# 2. Sign up with business email
# 3. Create new app → "Lipa na M-Pesa Online"
# 4. Get Consumer Key, Consumer Secret, Business Short Code, Passkey
```

### **Step 3: Update `.env`** (2 min)
```bash
AFRICASTALKING_API_KEY=your_key_here
AFRICASTALKING_USERNAME=your_username
MPESA_CONSUMER_KEY=your_consumer_key
MPESA_CONSUMER_SECRET=your_consumer_secret
MPESA_BUSINESS_SHORTCODE=174379
MPESA_PASSKEY=your_passkey
MPESA_CALLBACK_URL=http://localhost:8000/api/payments/callback  # For testing
```

### **Step 4: Create Services** (20 min)
- Copy `sms_service.py` code
- Copy `mpesa_service.py` code
- Update OTP router to use SMS

### **Step 5: Test Integration** (20 min)
```bash
# Test SMS (will work immediately)
curl -X POST http://localhost:8000/api/send-test-sms?phone=254712345678

# Test M-Pesa (sandbox)
curl -X POST http://localhost:8000/api/payments/initiate \
  -H "Content-Type: application/json" \
  -d '{"phone":"254712345678","amount":500}'
```

---

## 💰 Cost Breakdown (Monthly)

| Service | Monthly Cost | Calculation |
|---------|-------------|------------|
| **AfricasTalking** | ~KES 5,000 | 10k SMS × KES 0.50 |
| **M-Pesa** | ~KES 4,600 | 100 transactions × (KES 33 + 2.5%) |
| **Total** | **~KES 9,600** | Both services for MVP |

---

## 🚀 Implementation Order

### **Week 2:**
1. Get credentials (15 min) ✅
2. Set up `.env` (5 min) ✅
3. Create SMS service (20 min) ✅
4. Update OTP to use SMS (15 min) ✅
5. Create M-Pesa service (30 min) ✅
6. Add payment endpoints (30 min) ✅
7. Test both services (30 min) ✅

**Total: ~2.5 hours of implementation**

### **Week 3+:**
- Frontend payment flow
- Admin dashboard for payments
- Payment reporting
- Advanced features

---

## ⚠️ Important Notes

**Sandbox vs Production:**
- Sandbox: No money changes hands, free testing
- Production: Real money involved
- Switch URL when ready for real payments

**Security:**
- Never commit `.env` file
- Rotate API keys regularly
- Use HTTPS only in production
- Validate callback signatures

**Testing Credentials (Sandbox):**
- Test phone: `254712345678` (any valid format)
- Test amount: Any amount (no real deduction)
- M-Pesa sandbox: Pre-configured, ready to use

---

## 📞 Support Resources

**AfricasTalking:**
- Docs: https://africastalking.com/sms/api
- Support: support@africastalking.com
- Dashboard: https://app.africastalking.com

**M-Pesa Daraja:**
- Docs: https://developer.safaricom.co.ke
- Support: api@safaricom.co.ke
- Test credentials provided in portal

---

Ready to implement? Start with:
1. Get credentials ✅
2. Create services ✅
3. Update routers ✅
4. Test 🚀
