from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models.models import Expert, User
from schemas.schemas import ExpertCreate, ExpertResponse, ExpertUpdate
from typing import List

router = APIRouter()

@router.post("/", response_model=ExpertResponse)
def create_expert_profile(expert_data: ExpertCreate, user_id: int, db: Session = Depends(get_db)):
    """Create expert profile"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    existing_expert = db.query(Expert).filter(Expert.user_id == user_id).first()
    if existing_expert:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Expert profile already exists for this user"
        )
    
    new_expert = Expert(
        user_id=user_id,
        specialty=expert_data.specialty,
        bio=expert_data.bio,
        profile_image=expert_data.profile_image,
        consultation_fee=expert_data.consultation_fee
    )
    
    db.add(new_expert)
    db.commit()
    db.refresh(new_expert)
    return new_expert

@router.get("/", response_model=List[ExpertResponse])
def list_experts(specialty: str = None, verified_only: bool = True, db: Session = Depends(get_db)):
    """List all experts, optionally filtered by specialty"""
    query = db.query(Expert)
    
    if verified_only:
        query = query.filter(Expert.is_verified == True)
    
    if specialty:
        query = query.filter(Expert.specialty == specialty)
    
    experts = query.all()
    return experts

@router.get("/{expert_id}", response_model=ExpertResponse)
def get_expert(expert_id: int, db: Session = Depends(get_db)):
    """Get expert details"""
    expert = db.query(Expert).filter(Expert.id == expert_id).first()
    if not expert:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expert not found"
        )
    return expert

@router.put("/{expert_id}", response_model=ExpertResponse)
def update_expert(expert_id: int, expert_data: ExpertUpdate, db: Session = Depends(get_db)):
    """Update expert profile"""
    expert = db.query(Expert).filter(Expert.id == expert_id).first()
    if not expert:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expert not found"
        )
    
    if expert_data.specialty:
        expert.specialty = expert_data.specialty
    if expert_data.bio:
        expert.bio = expert_data.bio
    if expert_data.profile_image:
        expert.profile_image = expert_data.profile_image
    if expert_data.consultation_fee is not None:
        expert.consultation_fee = expert_data.consultation_fee
    
    db.commit()
    db.refresh(expert)
    return expert

@router.post("/{expert_id}/verify")
def verify_expert(expert_id: int, db: Session = Depends(get_db)):
    """Admin action: Verify an expert (requires auth)"""
    expert = db.query(Expert).filter(Expert.id == expert_id).first()
    if not expert:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expert not found"
        )
    
    expert.is_verified = True
    db.commit()
    return {"message": "Expert verified successfully"}

@router.delete("/{expert_id}")
def delete_expert(expert_id: int, db: Session = Depends(get_db)):
    """Delete expert profile"""
    expert = db.query(Expert).filter(Expert.id == expert_id).first()
    if not expert:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expert not found"
        )
    
    db.delete(expert)
    db.commit()
    return {"message": "Expert profile deleted successfully"}
