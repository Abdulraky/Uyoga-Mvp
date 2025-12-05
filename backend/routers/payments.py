from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models.models import Payment
from schemas.schemas import PaymentCreate, PaymentResponse
from typing import List

router = APIRouter()

@router.post("/", response_model=PaymentResponse)
def create_payment(payment_data: PaymentCreate, user_id: int, db: Session = Depends(get_db)):
    """Initiate a payment"""
    new_payment = Payment(
        user_id=user_id,
        amount=payment_data.amount,
        payment_method=payment_data.payment_method,
        reference=payment_data.reference,
        status="pending"
    )
    
    db.add(new_payment)
    db.commit()
    db.refresh(new_payment)
    return new_payment

@router.get("/{payment_id}", response_model=PaymentResponse)
def get_payment(payment_id: int, db: Session = Depends(get_db)):
    """Get payment details"""
    payment = db.query(Payment).filter(Payment.id == payment_id).first()
    if not payment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Payment not found"
        )
    return payment

@router.put("/{payment_id}/confirm")
def confirm_payment(payment_id: int, transaction_id: str, db: Session = Depends(get_db)):
    """Confirm payment (webhook from payment provider)"""
    payment = db.query(Payment).filter(Payment.id == payment_id).first()
    if not payment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Payment not found"
        )
    
    payment.status = "completed"
    payment.transaction_id = transaction_id
    db.commit()
    db.refresh(payment)
    
    return {"message": "Payment confirmed successfully", "status": payment.status}

@router.get("/user/{user_id}/payments", response_model=List[PaymentResponse])
def get_user_payments(user_id: int, db: Session = Depends(get_db)):
    """Get all payments for a user"""
    payments = db.query(Payment).filter(Payment.user_id == user_id).all()
    return payments

@router.post("/{payment_id}/cancel")
def cancel_payment(payment_id: int, db: Session = Depends(get_db)):
    """Cancel a payment"""
    payment = db.query(Payment).filter(Payment.id == payment_id).first()
    if not payment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Payment not found"
        )
    
    if payment.status == "completed":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot cancel completed payment"
        )
    
    payment.status = "failed"
    db.commit()
    return {"message": "Payment cancelled successfully"}
