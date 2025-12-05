# ✅ Twilio SMS Integration - Ready to Use

## 📋 Current Status

**Backend:**
- ✅ SMS service created: `backend/services/sms_service.py`
- ✅ OTP router updated to use Twilio
- ✅ Twilio package added to requirements
- ✅ Ready to test

**Frontend:**
- Phone number input ready (existing Login page)
- OTP verification ready

---

## 🚀 Setup (5 minutes)

### **Step 1: Sign up to Twilio** (2 min)
```bash
1. Go to https://www.twilio.com/console
2. Click "Sign Up" (free)
3. Enter: Email, Password, Account Name
4. Verify email
5. ✅ Get $15 free credit instantly
```

### **Step 2: Get Your Credentials** (2 min)

**Find Account SID & Auth Token:**
1. Go to https://www.twilio.com/console
2. Look at the dashboard
3. Copy:
   - Account SID (starts with `AC...`)
   - Auth Token (click "Show" to reveal)

**Get Phone Number:**
1. Left sidebar → "Phone Numbers"
2. Click "Manage" → "Active Numbers"
3. If you don't have one, click "Get a number"
4. Choose any country (US recommended for testing)
5. Copy the phone number (e.g., `+16175551212`)

### **Step 3: Add to `.env`** (1 min)

Edit `backend/.env`:
```bash
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_PHONE_NUMBER=+16175551212
```

### **Step 4: Install Twilio Package** (1 min)

```bash
cd backend
pip install twilio
```

---

## ✅ Verification Checklist

- [ ] Twilio account created
- [ ] Account SID copied
- [ ] Auth Token copied
- [ ] Phone number obtained
- [ ] `.env` file updated with credentials
- [ ] `pip install twilio` completed
- [ ] Backend can import SMS service

---

## 🧪 Testing SMS Integration

### **Option A: Quick Test with cURL**

```bash
# Start backend server
cd backend
python main.py

# In another terminal, test OTP sending:
curl -X POST "http://localhost:8000/api/otp/send" \
  -H "Content-Type: application/json" \
  -d '{"phone": "254712345678"}'
```

Expected response:
```json
{
  "message": "OTP sent successfully. Valid for 10 minutes.",
  "phone": "254712345678",
  "expires_in": 600,
  "demo_otp": "123456"
}
```

**Check your phone**: You should receive an SMS with OTP within 5 seconds!

### **Option B: Test via Frontend Login**

1. Start frontend: `cd frontend && npm start`
2. Go to http://localhost:3000
3. Click "Login"
4. Enter your phone number (e.g., +254712345678)
5. Click "Send OTP"
6. **Check your phone** - you'll get SMS with code
7. Enter code to verify

---

## 💰 Cost After Free Trial

**Free tier ($15 credit):**
- Covers ~10,000 SMS (at Kenyan rates)
- Lasts 1-3 months depending on usage
- Perfect for MVP testing

**After free tier:**
- Pay-as-you-go: ~KES 1.50 per SMS
- Or set spending limit in Twilio console
- For 10,000 SMS/month = ~KES 15,000

---

## 📊 Your SMS Service Capabilities

The SMS service supports:

1. **Send OTP** - For login verification ✅
2. **Send Notifications** - For alerts to farmers
3. **Health Alerts** - For crop issues detected
4. **Payment Notifications** - When payment initiated

All methods return:
```python
{
    "success": True/False,
    "message_sid": "SM...",  # Message ID
    "status": "queued|sending|sent|failed",
    "phone": "+254...",
    "error": "..." # if failed
}
```

---

## 🔐 Security Notes

- ✅ Credentials stored in `.env` (not committed to git)
- ✅ `.gitignore` already excludes `.env`
- ✅ OTP stored in database (can check later for debugging)
- ✅ Demo mode returns OTP (remove `demo_otp` in production)

---

## 🚨 Troubleshooting

### **SMS not received?**
```
1. Check Twilio console for message status
2. Verify phone format: +254... (starts with +)
3. Check spending limit isn't exceeded
4. Try different phone number
5. Twilio support: https://support.twilio.com
```

### **"SMS service not configured" error?**
```
1. Check `.env` file has all 3 variables
2. Restart backend: python main.py
3. Verify spelling: TWILIO_ACCOUNT_SID (exactly)
4. Check no quotes around values in .env
```

### **Import error: "twilio" not found?**
```
cd backend
pip install twilio
python main.py
```

---

## 📈 What's Next?

### **This Week:**
1. ✅ Set up Twilio
2. ✅ Test SMS with your phone
3. ✅ Integrate with M-Pesa for payments

### **Next Week:**
1. Add payment notifications
2. Add health alerts
3. Monitor SMS costs in Twilio console

---

## 📞 Resources

| Resource | Link |
|----------|------|
| **Twilio Console** | https://www.twilio.com/console |
| **Documentation** | https://www.twilio.com/docs/sms |
| **Python SDK** | https://www.twilio.com/docs/python/install |
| **Support** | support@twilio.com |
| **Status** | https://status.twilio.com |

---

## ✨ Ready to Test?

```bash
# 1. Get Twilio account (5 min)
# 2. Add credentials to .env
# 3. Run backend
# 4. Test OTP endpoint
# 5. Receive SMS on your phone! 🎉
```

**Questions?** Check TWILIO_SMS_PRICING.md for costs, or run tests above.
