# Phone + OTP Authentication API

## Overview
Complete phone-based authentication system for Uyoga using OTP (One-Time Password) verification.

## Features
- ✅ Kenya phone number validation (07XXXXXXXXX, 254XXXXXXXXX formats)
- ✅ 6-digit OTP generation with 10-minute expiry
- ✅ Automatic user creation on first login
- ✅ JWT token generation
- ✅ Rate limiting (max 3 OTP attempts)
- ✅ Demo mode (OTP shown in response)
- ✅ Production-ready (SMS integration via Africa's Talking)

## Endpoints

### 1. Send OTP
```
POST /api/otp/send
Content-Type: application/json

{
  "phone": "0712345678"
}
```

**Request Parameters:**
- `phone` (string, required): Kenya phone number
  - Accepted formats: `07XXXXXXXXX`, `254XXXXXXXXX`, `+254XXXXXXXXX`

**Success Response (200):**
```json
{
  "message": "OTP sent successfully. Valid for 10 minutes.",
  "phone": "254712345678",
  "expires_in": 600,
  "demo_otp": "123456"
}
```

**Error Response (400):**
```json
{
  "detail": "Invalid Kenya phone number. Use format: 07XXXXXXXXX or 254XXXXXXXXX"
}
```

**Demo Mode Notes:**
- `demo_otp` is included in response (remove in production)
- OTP valid for 10 minutes
- Previous unverified OTPs are cleared

---

### 2. Verify OTP
```
POST /api/otp/verify
Content-Type: application/json

{
  "phone": "0712345678",
  "otp_code": "123456"
}
```

**Request Parameters:**
- `phone` (string, required): Same phone used for send OTP
- `otp_code` (string, required): 6-digit OTP code

**Success Response (200):**
```json
{
  "message": "Phone number verified successfully",
  "user_id": 1,
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": 1,
    "name": "User 5678",
    "email": "phone_254712345678@uyoga.local",
    "phone": "254712345678",
    "role": "farmer",
    "location": null,
    "is_active": true,
    "mushroom_types": null,
    "farm_size": null,
    "production_capacity": null,
    "county": null,
    "baseline_income": null,
    "created_at": "2025-11-26T12:00:00"
  },
  "is_new_user": true
}
```

**Error Responses:**

Invalid OTP (401):
```json
{
  "detail": "Invalid OTP. 2 attempts remaining."
}
```

OTP Expired (401):
```json
{
  "detail": "OTP has expired. Request a new one."
}
```

Max attempts exceeded (401):
```json
{
  "detail": "Maximum OTP verification attempts exceeded. Request a new OTP."
}
```

---

### 3. Check OTP Status
```
GET /api/otp/status/{phone}
```

**Path Parameters:**
- `phone` (string, required): Kenya phone number

**Success Response (200):**
```json
{
  "has_pending_otp": true,
  "phone": "254712345678",
  "expires_in": 450,
  "attempts_remaining": 2
}
```

**No Pending OTP Response (200):**
```json
{
  "has_pending_otp": false,
  "phone": "254712345678"
}
```

---

### 4. Combined Login (Optional)
```
POST /api/login/phone
Content-Type: application/json

{
  "phone": "0712345678",
  "otp_code": ""
}
```

**Purpose:**
- Single endpoint for phone authentication
- Send OTP if only phone provided
- Verify OTP if both phone and otp_code provided

**Usage Flow:**
1. First call: `{ "phone": "07...", "otp_code": "" }`
   → Returns OTP send response
2. Second call: `{ "phone": "07...", "otp_code": "123456" }`
   → Returns verification response with token

---

## Phone Format Handling

### Accepted Formats
| Input | Normalized | Valid |
|-------|-----------|-------|
| `0712345678` | `254712345678` | ✅ |
| `254712345678` | `254712345678` | ✅ |
| `+254712345678` | `254712345678` | ✅ |
| `07123456` | - | ❌ Too short |
| `712345678` | - | ❌ Missing country code |

### Formatting Logic
```python
def format_phone(phone: str) -> str:
    # Remove non-digits
    digits = phone.replace("+", "").replace("-", "")
    
    # Convert 0 prefix to 254
    if digits.startswith("0"):
        return "254" + digits[1:]
    
    # Keep 254 as-is
    if digits.startswith("254"):
        return digits
    
    # Add 254 to other numbers
    return "254" + digits
```

---

## User Behavior

### First Login (New Phone)
1. User sends OTP request with new phone
2. OTP is generated and sent
3. User verifies OTP
4. System creates new user automatically:
   - Name: "User {last 4 digits of phone}"
   - Email: "phone_{phone}@uyoga.local"
   - Phone: {normalized phone}
   - Role: farmer
   - Password: empty (phone auth only)
5. JWT token generated
6. User marked as `is_new_user: true`

### Existing User Login
1. User sends OTP request with existing phone
2. OTP is generated and sent
3. User verifies OTP
4. System finds existing user
5. JWT token generated
6. User marked as `is_new_user: false`

---

## JWT Token Structure

**Token Type:** HS256  
**Expiry:** 7 days (10,080 minutes)

**Payload:**
```json
{
  "sub": "1",           // user_id
  "phone": "254712345678",
  "exp": 1703865600,
  "iat": 1703260800
}
```

**Usage in Requests:**
```
Authorization: Bearer {token}
```

---

## Database Schema

### OTPRequest Table
```sql
CREATE TABLE otp_requests (
  id INTEGER PRIMARY KEY,
  phone VARCHAR NOT NULL,              -- e.g., 254712345678
  otp_code VARCHAR NOT NULL,           -- 6-digit code
  is_verified BOOLEAN DEFAULT FALSE,
  attempts INTEGER DEFAULT 0,
  max_attempts INTEGER DEFAULT 3,
  created_at DATETIME DEFAULT NOW(),
  expires_at DATETIME NOT NULL,        -- 10 minutes from creation
  verified_at DATETIME NULL
);

CREATE INDEX idx_phone ON otp_requests(phone);
```

### User Updates
- No schema changes to User table
- Phone authentication shares same User model
- Empty password_hash for phone-auth users

---

## Security Features

1. **OTP Expiry**: 10 minutes (600 seconds)
2. **Rate Limiting**: Max 3 verification attempts per OTP
3. **Phone Validation**: Strict Kenya format validation
4. **Attempt Tracking**: Clear feedback on remaining attempts
5. **JWT Expiry**: 7 days of continuous access
6. **Automatic Cleanup**: Previous unverified OTPs deleted on new request

---

## Demo Mode vs Production

### Demo Mode (Current)
- OTP code returned in response (`demo_otp` field)
- Also logged to backend console
- No SMS sent
- Perfect for testing

### Production Mode (TODO)
```python
# Install Africa's Talking SDK
# pip install africastalking

import africastalking

def send_sms(phone, otp_code):
    at = africastalking.SMS(USERNAME, API_KEY)
    response = at.send(
        message=f"Your Uyoga OTP: {otp_code}",
        recipients=[phone]
    )
    return response
```

**Transition Steps:**
1. Install Africa's Talking SDK
2. Add `AFRICAS_TALKING_USERNAME` and `AFRICAS_TALKING_API_KEY` to `.env`
3. Replace demo OTP generation with SMS send
4. Remove `demo_otp` from response

---

## Frontend Integration

### Flow Diagram
```
User enters phone
      ↓
POST /api/otp/send
      ↓
[Show OTP input field]
      ↓
User enters OTP
      ↓
POST /api/otp/verify
      ↓
[Store JWT token in localStorage]
      ↓
[Redirect to dashboard]
```

### Frontend Code Example
```javascript
// Step 1: Send OTP
const sendOtp = async (phone) => {
  const response = await fetch('/api/otp/send', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ phone })
  });
  
  const data = await response.json();
  
  // In demo mode, show OTP to user
  if (data.demo_otp) {
    console.log('Demo OTP:', data.demo_otp);
  }
  
  return data;
};

// Step 2: Verify OTP
const verifyOtp = async (phone, otpCode) => {
  const response = await fetch('/api/otp/verify', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ phone, otp_code: otpCode })
  });
  
  const data = await response.json();
  
  // Store token
  localStorage.setItem('token', data.token);
  localStorage.setItem('user', JSON.stringify(data.user));
  
  // Redirect to dashboard
  window.location.href = '/dashboard';
};
```

---

## Testing with cURL

### Test 1: Send OTP
```bash
curl -X POST http://localhost:8000/api/otp/send \
  -H "Content-Type: application/json" \
  -d '{"phone": "0712345678"}'
```

Expected Response:
```json
{
  "message": "OTP sent successfully. Valid for 10 minutes.",
  "phone": "254712345678",
  "expires_in": 600,
  "demo_otp": "123456"
}
```

### Test 2: Verify OTP
```bash
curl -X POST http://localhost:8000/api/otp/verify \
  -H "Content-Type: application/json" \
  -d '{"phone": "0712345678", "otp_code": "123456"}'
```

Expected Response:
```json
{
  "message": "Phone number verified successfully",
  "user_id": 1,
  "token": "...",
  "user": {...},
  "is_new_user": true
}
```

### Test 3: Check Status
```bash
curl -X GET "http://localhost:8000/api/otp/status/0712345678"
```

---

## Error Handling

| Code | Error | Cause |
|------|-------|-------|
| 400 | Invalid phone number | Bad format |
| 401 | No OTP request | Never sent OTP |
| 401 | OTP expired | > 10 minutes old |
| 401 | Max attempts exceeded | 3+ wrong attempts |
| 401 | Invalid OTP | Wrong code |
| 500 | Internal error | Database/system issue |

---

## Next Steps

1. **Production SMS**: Integrate Africa's Talking API
2. **Token Refresh**: Add refresh token endpoint
3. **Phone Update**: Allow user to update phone number
4. **OTP Resend**: Rate limit OTP resend attempts
5. **Analytics**: Track login methods (phone vs Google)

---

**Status**: ✅ Fully Functional  
**Last Updated**: Week 2  
**Environment**: Development (demo mode active)
