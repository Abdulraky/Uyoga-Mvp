#!/usr/bin/env python3
"""
Interactive Twilio Phone Verification Helper
Shows you step-by-step what's happening
"""
import os
import sys
from dotenv import load_dotenv

sys.path.insert(0, '/Users/abduliraki/Uyoga/backend')
load_dotenv()

print("=" * 70)
print("🔍 TWILIO ACCOUNT INSPECTION")
print("=" * 70)
print()

# Check credentials
account_sid = os.getenv('TWILIO_ACCOUNT_SID')
auth_token = os.getenv('TWILIO_AUTH_TOKEN')
twilio_phone = os.getenv('TWILIO_PHONE_NUMBER')

print("✓ Credentials found:")
print(f"  Account SID: {account_sid[:10]}...{account_sid[-4:]}")
print(f"  Auth Token: {auth_token[:10]}...{auth_token[-4:]}")
print(f"  Twilio Phone: {twilio_phone}")
print()

# Initialize Twilio client
from twilio.rest import Client
client = Client(account_sid, auth_token)

print("=" * 70)
print("📋 YOUR TWILIO ACCOUNT INFO")
print("=" * 70)
print()

# Get account info
account = client.api.account.fetch()
print(f"Account Status: {account.status}")
print(f"Account Type: {account.type}")
print()

# Check verified numbers
print("=" * 70)
print("✓ VERIFIED CALLER IDs (Phone Numbers You Can SMS):")
print("=" * 70)
print()

incoming_numbers = client.incoming_phone_numbers.stream()
verified_count = 0
for number in incoming_numbers:
    verified_count += 1
    print(f"  ✓ {number.phone_number}")
    print(f"    Friendly Name: {number.friendly_name}")
    print()

if verified_count == 0:
    print("  ⚠️  No verified numbers found yet!")
    print()
    print("  📍 To add verified numbers:")
    print("     1. Go to: https://www.twilio.com/console/phone-numbers/verified")
    print("     2. Click red '+' button")
    print("     3. Enter phone number (e.g., +254712345678)")
    print("     4. Choose 'Call Me' for verification")
    print("     5. Enter code you receive")
    print()

print("=" * 70)
print("🧪 TEST A PHONE NUMBER")
print("=" * 70)
print()

test_phone = input("Enter a phone number to test (+254...): ").strip()

if not test_phone.startswith("+"):
    test_phone = "+" + test_phone

print(f"\nAttempting to send SMS to: {test_phone}")
print("Please wait...")
print()

try:
    from services.sms_service import TwilioSMSService
    sms = TwilioSMSService()
    result = sms.send_otp(test_phone, "123456")
    
    if result.get("success"):
        print("✅ SMS SENT SUCCESSFULLY!")
        print(f"   Status: {result.get('status')}")
        print(f"   Message ID: {result.get('message_sid')}")
        print()
        print("📱 Check your phone for the test SMS!")
        print("   It should arrive within 5 seconds")
    else:
        print("❌ SMS Failed")
        print(f"   Error: {result.get('error', 'Unknown error')}")
        print()
        if "unverified" in str(result.get('error', '')).lower():
            print("💡 This number needs to be verified!")
            print("   Go to: https://www.twilio.com/console/phone-numbers/verified")
            print("   Add this number and verify it")
except Exception as e:
    print(f"❌ Error: {e}")

print()
print("=" * 70)
