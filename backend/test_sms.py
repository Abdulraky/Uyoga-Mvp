#!/usr/bin/env python3
"""
Test SMS sending with Twilio
"""
import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add backend to path
sys.path.insert(0, '/Users/abduliraki/Uyoga/backend')

from services.sms_service import TwilioSMSService

def test_sms():
    print("=" * 60)
    print("🚀 Uyoga SMS Service Test")
    print("=" * 60)
    print()
    
    # Initialize SMS service
    sms = TwilioSMSService()
    
    print("✓ SMS service initialized")
    print()
    
    # Get phone number from user
    phone = input("Enter your phone number (e.g., +254712345678): ").strip()
    
    if not phone.startswith("+"):
        phone = "+" + phone
    
    print()
    print(f"Sending test OTP to: {phone}")
    print("Please wait...")
    print()
    
    # Send OTP
    result = sms.send_otp(phone, "123456")
    
    print("=" * 60)
    print("📤 SMS Response:")
    print("=" * 60)
    
    if result.get("success"):
        print("✅ SMS SENT SUCCESSFULLY!")
        print()
        print(f"Status: {result.get('status')}")
        print(f"Message SID: {result.get('message_sid')}")
        print(f"Phone: {result.get('phone')}")
        print()
        print("📱 Check your phone for the SMS!")
        print("   It should arrive within 5 seconds.")
    else:
        print("❌ Failed to send SMS")
        print()
        print(f"Error: {result.get('error')}")
    
    print()
    print("=" * 60)

if __name__ == "__main__":
    test_sms()
