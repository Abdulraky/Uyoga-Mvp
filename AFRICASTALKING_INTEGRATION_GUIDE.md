# AfricasTalking OTP & SMS Integration Guide

**Current Status**: Demo mode (returns OTP in response)  
**Target**: Production mode (sends OTP via AfricasTalking SMS)  
**File to Update**: `/Users/abduliraki/Uyoga/backend/routers/otp.py`

---

## 📋 Integration Steps

### Step 1: Create AfricasTalking Account
1. Go to https://africastalking.com
2. Sign up for free account
3. Navigate to **Settings** → **API Key**
4. Copy your API Key and save it
5. Navigate to **Apps** → **Messaging**
6. Enable SMS service
7. Get your **App Name** (usually your username)

---

### Step 2: Install AfricasTalking SDK

```bash
cd /Users/abduliraki/Uyoga/backend
pip install africastalking
```

Or add to `requirements.txt`:
```
africastalking==1.2.4
```

---

### Step 3: Configure Environment Variables

Create/update `.env` file in backend directory:

```env
# AfricasTalking Configuration
AFRICASTALKING_API_KEY=your_api_key_here
AFRICASTALKING_USERNAME=your_app_name_here

# Optional: Override default sender ID (default is "UYOGA")
SMS_SENDER_ID=UYOGA

# JWT Configuration (keep existing)
SECRET_KEY=your-secret-key-change-in-production
```

---

### Step 4: Update OTP Router

Replace the OTP sending logic in `otp.py`:

#### Import AfricasTalking at the top:
```python
import africastalking
from fastapi import APIRouter, Depends, HTTPException, status
```

#### Initialize AfricasTalking:
```python
# AfricasTalking Configuration
AFRICASTALKING_API_KEY = os.getenv("AFRICASTALKING_API_KEY")
AFRICASTALKING_USERNAME = os.getenv("AFRICASTALKING_USERNAME")
SMS_SENDER_ID = os.getenv("SMS_SENDER_ID", "UYOGA")

# Initialize AfricasTalking
africastalking.initialize(
    username=AFRICASTALKING_USERNAME,
    api_key=AFRICASTALKING_API_KEY
)
sms = africastalking.SMS
```

#### Create SMS sending function:
```python
def send_sms_via_africastalking(phone: str, message: str) -> bool:
    """
    Send SMS via AfricasTalking
    
    Args:
        phone: Phone number in format 254XXXXXXXXX
        message: SMS message content
        
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        response = sms.send(message, [phone], sender_id=SMS_SENDER_ID)
        
        # Check if message was sent successfully
        if response['SMSMessageData']['Recipients'][0]['statusCode'] == 101:
            print(f"✓ SMS sent to {phone}")
            return True
        else:
            print(f"✗ Failed to send SMS: {response}")
            return False
            
    except Exception as e:
        print(f"✗ Error sending SMS: {str(e)}")
        return False
```

#### Update the send_otp endpoint:
```python
@router.post("/otp/send", response_model=OTPSendResponse)
def send_otp(request: OTPSendRequest, db: Session = Depends(get_db)):
    """
    Send OTP to phone number via AfricasTalking SMS
    """
    
    # Validate phone format
    if not validate_kenya_phone(request.phone):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid Kenya phone number. Use format: 07XXXXXXXXX or 254XXXXXXXXX"
        )
    
    formatted_phone = format_phone(request.phone)
    
    # Generate OTP
    otp_code = generate_otp()
    
    # Set expiration time (10 minutes from now)
    expires_at = datetime.utcnow() + timedelta(minutes=10)
    
    # Clear any existing unverified OTPs for this phone
    db.query(OTPRequest).filter(
        OTPRequest.phone == formatted_phone,
        OTPRequest.is_verified == False
    ).delete()
    
    # Save OTP request
    otp_request = OTPRequest(
        phone=formatted_phone,
        otp_code=otp_code,
        expires_at=expires_at
    )
    db.add(otp_request)
    db.commit()
    db.refresh(otp_request)
    
    # Prepare SMS message
    sms_message = f"Your Uyoga OTP code is: {otp_code}. Valid for 10 minutes. Do not share with anyone."
    
    # Send SMS via AfricasTalking
    sms_sent = send_sms_via_africastalking(formatted_phone, sms_message)
    
    if not sms_sent:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to send OTP. Please try again."
        )
    
    return OTPSendResponse(
        message="OTP sent successfully to your phone. Valid for 10 minutes.",
        phone=formatted_phone,
        expires_in=600  # 10 minutes in seconds
        # Note: Removed demo_otp from response in production
    )
```

---

### Step 5: Add Broadcast SMS Function (Optional)

For sending bulk messages to farmers:

```python
@router.post("/sms/broadcast")
def send_broadcast_sms(message: str, recipient_list: list, db: Session = Depends(get_db)):
    """
    Send broadcast SMS to multiple users
    
    Example use cases:
    - Alert farmers about disease outbreak
    - Announce expert availability
    - Notify about market prices
    - Weather alerts
    """
    try:
        # Validate message length
        if len(message) > 160:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Message too long (max 160 characters)"
            )
        
        # Format phone numbers
        formatted_phones = [format_phone(phone) for phone in recipient_list]
        
        # Send via AfricasTalking
        response = sms.send(message, formatted_phones, sender_id=SMS_SENDER_ID)
        
        # Log broadcast
        successful = len([r for r in response['SMSMessageData']['Recipients'] 
                         if r['statusCode'] == 101])
        
        return {
            "status": "success",
            "total_sent": len(formatted_phones),
            "successful": successful,
            "message": f"Broadcast sent to {successful}/{len(formatted_phones)} recipients"
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Broadcast failed: {str(e)}"
        )
```

---

### Step 6: Add SMS Balance Check (Optional)

Monitor SMS credits:

```python
@router.get("/sms/balance")
def check_sms_balance():
    """
    Check remaining SMS credits on AfricasTalking account
    """
    try:
        user = africastalking.User
        response = user.fetchUser()
        
        sms_balance = response['UserData']['balance'].split(' ')[0]
        
        return {
            "status": "success",
            "balance": sms_balance,
            "currency": "KES"
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch balance: {str(e)}"
        )
```

---

## 🧪 Testing the Integration

### Test 1: Send OTP
```bash
curl -X POST "http://localhost:8000/api/otp/send" \
  -H "Content-Type: application/json" \
  -d '{"phone": "0712345678"}'
```

Expected Response:
```json
{
  "message": "OTP sent successfully to your phone. Valid for 10 minutes.",
  "phone": "254712345678",
  "expires_in": 600
}
```

### Test 2: Verify OTP
Check your SMS for the code, then verify:
```bash
curl -X POST "http://localhost:8000/api/otp/verify" \
  -H "Content-Type: application/json" \
  -d '{"phone": "0712345678", "otp_code": "123456"}'
```

Expected Response:
```json
{
  "message": "OTP verified successfully",
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "phone": "254712345678",
    "name": "Farmer User",
    "email": "254712345678@uyoga.app",
    "role": "farmer"
  }
}
```

### Test 3: Check Balance
```bash
curl "http://localhost:8000/api/sms/balance"
```

Expected Response:
```json
{
  "status": "success",
  "balance": "1500.50",
  "currency": "KES"
}
```

---

## 🔐 Security Best Practices

1. **Never expose API keys**:
   - Keep AFRICASTALKING_API_KEY in `.env` (add to `.gitignore`)
   - Use environment variables in production

2. **Rate limiting**:
   - Add rate limiting to `/api/otp/send` to prevent abuse
   - Limit to 3 OTP requests per phone per 24 hours

3. **OTP validation**:
   - Maximum 3 verification attempts per OTP
   - OTP expires after 10 minutes
   - Existing unverified OTPs are cleared when new one is requested

4. **Error handling**:
   - Don't expose internal SMS API errors to frontend
   - Log errors for debugging
   - Return generic messages to users

---

## 📊 Cost Estimation (AfricasTalking)

**Pricing**: ~KES 0.50 per SMS (varies by volume)

**For MVP**:
- ~100 OTP requests/day = ~50 KES/day
- ~10,000 OTP requests/month = ~5,000 KES/month
- Includes bonus credits for new accounts

**For Scale**:
- Volume discounts available (10,000+ SMS/month)
- Bulk messaging rates available
- Enterprise pricing for high volume

---

## 🚀 Production Deployment Checklist

- [ ] Create AfricasTalking account and get API credentials
- [ ] Add `africastalking` to `requirements.txt`
- [ ] Update `.env` with AFRICASTALKING credentials
- [ ] Replace demo OTP code with production implementation
- [ ] Remove `demo_otp` from response
- [ ] Test SMS sending end-to-end
- [ ] Add rate limiting middleware
- [ ] Set up error logging
- [ ] Add SMS balance monitoring
- [ ] Document API changes

---

## 📝 Code Changes Summary

### Files to modify:
1. **`backend/requirements.txt`**: Add `africastalking==1.2.4`
2. **`backend/.env`**: Add AfricasTalking credentials
3. **`backend/routers/otp.py`**: Update with SMS integration
4. **`backend/main.py`**: No changes needed (router already included)

### Lines to change in `otp.py`:
- Line 1-20: Add imports and initialization
- Line 50-100: Add `send_sms_via_africastalking()` function
- Line 150-200: Update `send_otp()` endpoint
- Line 180: Remove `demo_otp=otp_code` from response

---

## 🔗 Helpful Resources

- **AfricasTalking Docs**: https://africastalking.com/sms/api
- **SDK Documentation**: https://github.com/africastalkingltd/africastalking-python
- **SMS API Reference**: https://africastalking.com/sms/api/send

---

## ⚠️ Common Issues & Solutions

### Issue 1: "Invalid API Key"
```
Error: InvalidCredentialsError
```
**Solution**: Check that AFRICASTALKING_API_KEY and AFRICASTALKING_USERNAME are correct in `.env`

### Issue 2: "Insufficient balance"
```
Error: InsufficientBalanceError
```
**Solution**: Check SMS balance, add funds to account at https://africastalking.com

### Issue 3: "Invalid recipient"
```
Error: InvalidRecipientError
```
**Solution**: Ensure phone numbers are formatted as 254XXXXXXXXX

### Issue 4: "Rate limit exceeded"
```
Error: RateLimitExceededError
```
**Solution**: Implement exponential backoff, add rate limiting middleware

---

## 💡 Future Enhancements

1. **Scheduled SMS**: Send reminders at optimal times
2. **SMS Templates**: Pre-built messages for common scenarios
3. **Two-way SMS**: Receive farmer responses to SMS prompts
4. **USSD Integration**: For feature phone users (requires additional setup)
5. **WhatsApp Integration**: Send OTP via WhatsApp (AfricasTalking supports this)
6. **Delivery Reports**: Track SMS delivery status

---

**Last Updated**: 26 November 2025  
**Next Steps**: Implement integration after M-Pesa setup or as immediate priority
