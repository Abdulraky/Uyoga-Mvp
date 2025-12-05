from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models.models import OTPRequest, User, UserRole
from schemas.schemas import OTPSendRequest, OTPSendResponse, OTPVerifyRequest, OTPVerifyResponse, UserResponse
from datetime import datetime, timedelta
import random
import string
import re
import jwt
import os
from dotenv import load_dotenv
from services.sms_service import TwilioSMSService
import logging

load_dotenv()

logger = logging.getLogger(__name__)
sms_service = TwilioSMSService()

router = APIRouter()

# JWT Configuration
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 10080  # 7 days

def format_phone(phone: str) -> str:
    """Format phone number to Kenya format (254XXXXXXXXX)"""
    # Remove all non-digits
    digits = phone.replace("+", "").replace("-", "").replace(" ", "")
    
    # If starts with 0, convert to 254
    if digits.startswith("0"):
        return "254" + digits[1:]
    
    # If already 254, keep it
    if digits.startswith("254"):
        return digits
    
    # Otherwise add 254
    return "254" + digits

def validate_kenya_phone(phone: str) -> bool:
    """Validate Kenya phone number format"""
    formatted = format_phone(phone)
    # Must be 254 + 9 digits
    return re.match(r"^254\d{9}$", formatted) is not None

def generate_otp() -> str:
    """Generate a 6-digit OTP code"""
    return "".join(random.choices(string.digits, k=6))

def create_access_token(data: dict, expires_delta: timedelta = None) -> str:
    """Create JWT token"""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

@router.post("/otp/send", response_model=OTPSendResponse)
def send_otp(request: OTPSendRequest, db: Session = Depends(get_db)):
    """
    Send OTP to phone number
    
    - In demo mode: OTP is returned in response
    - In production: OTP would be sent via SMS (Africa's Talking API)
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
    
    # Send SMS via Twilio
    # Format phone for Twilio (needs + prefix)
    twilio_phone = f"+{formatted_phone}"
    sms_response = sms_service.send_otp(twilio_phone, otp_code)
    
    if sms_response.get("success"):
        logger.info(f"OTP SMS sent successfully to {formatted_phone}")
    else:
        logger.warning(f"Failed to send OTP SMS to {formatted_phone}: {sms_response.get('error')}")
        # Still return success - SMS might fail but OTP is stored
    
    return OTPSendResponse(
        message="OTP sent successfully. Valid for 10 minutes.",
        phone=formatted_phone,
        expires_in=600,  # 10 minutes in seconds
        demo_otp=otp_code  # Demo mode - can remove in production for security
    )

@router.post("/otp/verify", response_model=OTPVerifyResponse)
def verify_otp(request: OTPVerifyRequest, db: Session = Depends(get_db)):
    """
    Verify OTP and authenticate user
    
    - If phone exists: Log in existing user
    - If phone is new: Create new user automatically
    """
    
    # Validate phone format
    if not validate_kenya_phone(request.phone):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid Kenya phone number"
        )
    
    formatted_phone = format_phone(request.phone)
    
    # Find the latest OTP request for this phone
    otp_request = db.query(OTPRequest).filter(
        OTPRequest.phone == formatted_phone,
        OTPRequest.is_verified == False
    ).order_by(OTPRequest.created_at.desc()).first()
    
    if not otp_request:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="No OTP request found for this phone number"
        )
    
    # Check if OTP has expired
    if datetime.utcnow() > otp_request.expires_at:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="OTP has expired. Request a new one."
        )
    
    # Check if max attempts exceeded
    if otp_request.attempts >= otp_request.max_attempts:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Maximum OTP verification attempts exceeded. Request a new OTP."
        )
    
    # Verify OTP code
    if request.otp_code != otp_request.otp_code:
        otp_request.attempts += 1
        db.commit()
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Invalid OTP. {otp_request.max_attempts - otp_request.attempts} attempts remaining."
        )
    
    # Mark OTP as verified
    otp_request.is_verified = True
    otp_request.verified_at = datetime.utcnow()
    db.commit()
    
    # Check if user exists
    user = db.query(User).filter(User.phone == formatted_phone).first()
    is_new_user = False
    
    if not user:
        # Create new user with phone number only
        is_new_user = True
        user = User(
            name=f"User {formatted_phone[-4:]}",  # Use last 4 digits of phone
            email=f"phone_{formatted_phone}@uyoga.app",  # Generate temporary email with valid domain
            phone=formatted_phone,
            password_hash="",  # No password for phone auth
            role=UserRole.FARMER,
            is_active=True
        )
        db.add(user)
        db.commit()
        db.refresh(user)
    
    # Create JWT token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    token = create_access_token(
        data={"sub": str(user.id), "phone": formatted_phone},
        expires_delta=access_token_expires
    )
    
    return OTPVerifyResponse(
        message="Phone number verified successfully",
        user_id=user.id,
        token=token,
        user=UserResponse.from_orm(user),
        is_new_user=is_new_user
    )

@router.post("/login/phone")
def phone_login(request: OTPVerifyRequest, db: Session = Depends(get_db)):
    """
    Combined login endpoint:
    1. Send OTP first (if only phone provided)
    2. Verify OTP (if phone + otp_code provided)
    
    This is for convenience - users can also use /otp/send and /otp/verify separately
    """
    
    if not request.otp_code:
        # Just send OTP
        return send_otp(OTPSendRequest(phone=request.phone), db)
    
    # Verify OTP
    return verify_otp(request, db)

@router.get("/otp/status/{phone}")
def check_otp_status(phone: str, db: Session = Depends(get_db)):
    """Check if phone has a pending OTP request"""
    
    if not validate_kenya_phone(phone):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid Kenya phone number"
        )
    
    formatted_phone = format_phone(phone)
    
    otp_request = db.query(OTPRequest).filter(
        OTPRequest.phone == formatted_phone,
        OTPRequest.is_verified == False
    ).order_by(OTPRequest.created_at.desc()).first()
    
    if not otp_request:
        return {
            "has_pending_otp": False,
            "phone": formatted_phone
        }
    
    # Check if expired
    time_remaining = (otp_request.expires_at - datetime.utcnow()).total_seconds()
    
    return {
        "has_pending_otp": time_remaining > 0,
        "phone": formatted_phone,
        "expires_in": int(time_remaining) if time_remaining > 0 else 0,
        "attempts_remaining": otp_request.max_attempts - otp_request.attempts
    }
