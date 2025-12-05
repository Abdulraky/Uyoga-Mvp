import os
from twilio.rest import Client
import logging

logger = logging.getLogger(__name__)

class TwilioSMSService:
    """SMS service using Twilio"""
    
    def __init__(self):
        self.account_sid = os.getenv("TWILIO_ACCOUNT_SID")
        self.auth_token = os.getenv("TWILIO_AUTH_TOKEN")
        self.from_number = os.getenv("TWILIO_PHONE_NUMBER")  # e.g., +16175551212
        
        if not all([self.account_sid, self.auth_token, self.from_number]):
            logger.warning("Twilio credentials not fully configured")
            self.client = None
        else:
            self.client = Client(self.account_sid, self.auth_token)
    
    def send_otp(self, phone: str, otp_code: str) -> dict:
        """Send OTP SMS to farmer
        
        Args:
            phone: Phone number in format +254712345678
            otp_code: 6-digit OTP code
            
        Returns:
            dict with success status and message SID or error
        """
        if not self.client:
            return {
                "success": False,
                "error": "SMS service not configured"
            }
        
        message = f"Your Uyoga verification code is: {otp_code}. Valid for 10 minutes."
        
        try:
            result = self.client.messages.create(
                body=message,
                from_=self.from_number,
                to=phone
            )
            
            logger.info(f"OTP sent to {phone}, SID: {result.sid}")
            
            return {
                "success": True,
                "message_sid": result.sid,
                "status": result.status,
                "phone": phone
            }
        except Exception as e:
            logger.error(f"Failed to send OTP to {phone}: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "phone": phone
            }
    
    def send_notification(self, phone: str, title: str, message: str) -> dict:
        """Send notification SMS to farmer
        
        Args:
            phone: Phone number in format +254712345678
            title: Notification title/heading
            message: Notification message
            
        Returns:
            dict with success status and message SID or error
        """
        if not self.client:
            return {
                "success": False,
                "error": "SMS service not configured"
            }
        
        full_message = f"{title}\n{message}"
        
        try:
            result = self.client.messages.create(
                body=full_message,
                from_=self.from_number,
                to=phone
            )
            
            logger.info(f"Notification sent to {phone}, SID: {result.sid}")
            
            return {
                "success": True,
                "message_sid": result.sid,
                "status": result.status,
                "phone": phone
            }
        except Exception as e:
            logger.error(f"Failed to send notification to {phone}: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "phone": phone
            }
    
    def send_health_alert(self, phone: str, crop_name: str, issue: str, recommendation: str) -> dict:
        """Send crop health alert SMS to farmer
        
        Args:
            phone: Phone number
            crop_name: Name of the crop
            issue: Health issue detected
            recommendation: Recommended action
            
        Returns:
            dict with success status
        """
        if not self.client:
            return {
                "success": False,
                "error": "SMS service not configured"
            }
        
        message = f"🚨 {crop_name} Alert!\nIssue: {issue}\nAction: {recommendation}"
        
        try:
            result = self.client.messages.create(
                body=message,
                from_=self.from_number,
                to=phone
            )
            
            logger.info(f"Health alert sent to {phone}, SID: {result.sid}")
            
            return {
                "success": True,
                "message_sid": result.sid,
                "status": result.status,
                "phone": phone
            }
        except Exception as e:
            logger.error(f"Failed to send health alert to {phone}: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "phone": phone
            }
    
    def send_payment_notification(self, phone: str, amount: float, reference: str) -> dict:
        """Send payment notification SMS
        
        Args:
            phone: Phone number
            amount: Payment amount in KES
            reference: Payment reference/description
            
        Returns:
            dict with success status
        """
        if not self.client:
            return {
                "success": False,
                "error": "SMS service not configured"
            }
        
        message = f"Payment of KES {amount} for {reference} initiated. Check your phone for M-Pesa prompt."
        
        try:
            result = self.client.messages.create(
                body=message,
                from_=self.from_number,
                to=phone
            )
            
            logger.info(f"Payment notification sent to {phone}, SID: {result.sid}")
            
            return {
                "success": True,
                "message_sid": result.sid,
                "status": result.status,
                "phone": phone
            }
        except Exception as e:
            logger.error(f"Failed to send payment notification to {phone}: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "phone": phone
            }
