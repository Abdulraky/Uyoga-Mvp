# SMS/OTP Alternatives to AfricasTalking

**Problem**: AfricasTalking OAuth callback failing ("Invalid state and/or code")

**Solution**: Use alternative SMS providers that work in Kenya

---

## ✅ Best Alternatives (Ranked)

### **1. Twilio** (Recommended if OAuth fails)
**Why**: Most reliable, instant setup, no OAuth needed

**Setup:**
1. Go to https://www.twilio.com/console
2. Sign up (free tier: $15 credit)
3. Get API key immediately (no OAuth)
4. Add Kenya as region

**Code:**
```python
from twilio.rest import Client

class TwilioSMSService:
    def __init__(self):
        self.account_sid = os.getenv("TWILIO_ACCOUNT_SID")
        self.auth_token = os.getenv("TWILIO_AUTH_TOKEN")
        self.from_number = os.getenv("TWILIO_PHONE_NUMBER")  # e.g., +16175551212
        self.client = Client(self.account_sid, self.auth_token)
    
    def send_otp(self, phone: str, otp_code: str) -> dict:
        """Send OTP via SMS"""
        message = f"Your Uyoga code is: {otp_code}. Valid for 10 minutes."
        try:
            result = self.client.messages.create(
                body=message,
                from_=self.from_number,
                to=phone  # e.g., +254712345678
            )
            return {"success": True, "sid": result.sid}
        except Exception as e:
            return {"success": False, "error": str(e)}
```

**Cost:**
- Pay-as-you-go: KES 1.20-1.50 per SMS
- ~KES 12,000-15,000/month for 10k SMS
- **More expensive than AfricasTalking but works immediately**

**Install:**
```bash
pip install twilio
```

---

### **2. Nexmo/Vonage** 
**Why**: Similar to Twilio, works in Kenya, instant setup

**Setup:**
1. Go to https://dashboard.nexmo.com
2. Sign up (free tier: €2 credit)
3. Get API key instantly
4. No OAuth needed

**Cost:**
- ~KES 1.00 per SMS
- ~KES 10,000/month for 10k SMS

**Install:**
```bash
pip install vonage
```

---

### **3. Smsglobal**
**Why**: Cheapest alternative, works in Kenya

**Setup:**
1. Go to https://www.smsglobal.com
2. Sign up (free)
3. Get API key
4. Can buy credit with M-Pesa

**Cost:**
- ~KES 0.50 per SMS (matches AfricasTalking)
- But less reliable

---

### **4. Local Kenya Providers (Last Resort)**

#### **Safaricom Developer Portal (Direct)**
- **URL**: https://developer.safaricom.co.ke
- **Setup**: Complex, 2-4 weeks
- **Cost**: ~KES 0.25-0.40/SMS
- **Not recommended for MVP**

---

## 🚀 Quick Fix: Use Twilio (30 minutes)

### **Step 1: Sign up to Twilio** (5 min)
```bash
# Go to https://www.twilio.com/console
# Sign up (instant, no OAuth issues)
# Get Account SID, Auth Token, Phone Number
```

### **Step 2: Install Twilio package** (1 min)
```bash
pip install twilio
```

### **Step 3: Add to `.env`**
```
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=+16175551212  # Twilio gives you this
```

### **Step 4: Create `backend/services/sms_service.py`**
```python
import os
from twilio.rest import Client

class SMSService:
    def __init__(self):
        self.account_sid = os.getenv("TWILIO_ACCOUNT_SID")
        self.auth_token = os.getenv("TWILIO_AUTH_TOKEN")
        self.from_number = os.getenv("TWILIO_PHONE_NUMBER")
        self.client = Client(self.account_sid, self.auth_token)
    
    def send_otp(self, phone: str, otp_code: str) -> dict:
        """Send OTP SMS to farmer"""
        message = f"Your Uyoga verification code is: {otp_code}. Valid for 10 minutes."
        try:
            result = self.client.messages.create(
                body=message,
                from_=self.from_number,
                to=phone  # Format: +254712345678
            )
            return {
                "success": True,
                "message_sid": result.sid,
                "status": result.status
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def send_notification(self, phone: str, title: str, message: str) -> dict:
        """Send notification SMS"""
        full_message = f"{title}\n{message}"
        try:
            result = self.client.messages.create(
                body=full_message,
                from_=self.from_number,
                to=phone
            )
            return {"success": True, "message_sid": result.sid}
        except Exception as e:
            return {"success": False, "error": str(e)}
```

### **Step 5: Update OTP router**
```python
from services.sms_service import SMSService

sms = SMSService()

# In your send_otp endpoint, replace the SMS sending with:
sms_response = sms.send_otp(phone, otp_code)
if not sms_response["success"]:
    raise HTTPException(status_code=500, detail="Failed to send SMS")
```

### **Step 6: Test**
```bash
# Test SMS sending
curl -X POST "http://localhost:8000/api/send-otp" \
  -H "Content-Type: application/json" \
  -d '{"phone": "+254712345678"}'

# You should get SMS on your phone within 5 seconds
```

---

## 📊 Cost Comparison (Updated)

| Provider | Cost/SMS | Monthly (10k) | Setup | Reliability |
|----------|----------|---------------|--------|------------|
| **AfricasTalking** | KES 0.50 | KES 5,000 | ❌ OAuth fails | ⭐⭐⭐⭐⭐ |
| **Twilio** | KES 1.20-1.50 | KES 12,000 | ✅ Instant | ⭐⭐⭐⭐⭐ |
| **Nexmo** | KES 1.00 | KES 10,000 | ✅ Instant | ⭐⭐⭐⭐ |
| **Smsglobal** | KES 0.50 | KES 5,000 | ✅ Instant | ⭐⭐⭐ |

---

## ⚠️ Why AfricasTalking OAuth is Failing

**Common causes:**
1. Cookie/session issue → Clear browser cookies for africastalking.com
2. VPN blocking → Try without VPN
3. Regional restriction → Try accessing from Kenya IP
4. Account locked → Try password reset
5. OAuth scope mismatch → Contact AfricasTalking support

**Workaround for AfricasTalking:**
- Direct API approach (no OAuth)
- Use phone + password instead
- Contact support: support@africastalking.com

---

## 🎯 Recommendation

**For MVP (right now):**
- Use **Twilio** (works immediately, reliable)
- More expensive but no setup issues
- Can switch to AfricasTalking later

**Once OAuth issue resolves:**
- Switch to AfricasTalking (save ~KES 7,000/month)
- Both services use same code interface

---

## ✨ Implementation Plan

### **Option A: Use Twilio NOW** (Fastest)
1. Sign up to Twilio (5 min)
2. Create SMS service (10 min)
3. Test (5 min)
4. **Total: 20 minutes, fully working**

### **Option B: Fix AfricasTalking** (Slower)
1. Clear cookies → Try again
2. Try without VPN → Try again
3. Contact support → 24-48 hours
4. Switch to Twilio in meantime

---

## 💡 My Suggestion

Use **Twilio for this week**, then:
- Get AfricasTalking fixed (contact support)
- Switch to AfricasTalking next week (save money)
- Code is identical, just change credentials

Ready to implement Twilio? Takes 20 minutes! 🚀
