from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models.models import Handbook, HandbookPurchase
from schemas.schemas import HandbookCreate, HandbookResponse, HandbookUpdate
from typing import List

router = APIRouter()

@router.post("/", response_model=HandbookResponse)
def create_handbook(handbook_data: HandbookCreate, db: Session = Depends(get_db)):
    """Create a new handbook"""
    new_handbook = Handbook(
        title=handbook_data.title,
        description=handbook_data.description,
        pdf_url=handbook_data.pdf_url,
        price=handbook_data.price,
        author=handbook_data.author,
        category=handbook_data.category
    )
    
    db.add(new_handbook)
    db.commit()
    db.refresh(new_handbook)
    return new_handbook

@router.get("/", response_model=List[HandbookResponse])
def list_handbooks(category: str = None, db: Session = Depends(get_db)):
    """List all handbooks, optionally filtered by category"""
    query = db.query(Handbook)
    
    if category:
        query = query.filter(Handbook.category == category)
    
    handbooks = query.all()
    return handbooks

@router.get("/{handbook_id}", response_model=HandbookResponse)
def get_handbook(handbook_id: int, db: Session = Depends(get_db)):
    """Get handbook details"""
    handbook = db.query(Handbook).filter(Handbook.id == handbook_id).first()
    if not handbook:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Handbook not found"
        )
    return handbook

@router.put("/{handbook_id}", response_model=HandbookResponse)
def update_handbook(handbook_id: int, handbook_data: HandbookUpdate, db: Session = Depends(get_db)):
    """Update handbook"""
    handbook = db.query(Handbook).filter(Handbook.id == handbook_id).first()
    if not handbook:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Handbook not found"
        )
    
    if handbook_data.title:
        handbook.title = handbook_data.title
    if handbook_data.description:
        handbook.description = handbook_data.description
    if handbook_data.price is not None:
        handbook.price = handbook_data.price
    if handbook_data.category:
        handbook.category = handbook_data.category
    
    db.commit()
    db.refresh(handbook)
    return handbook

@router.post("/{handbook_id}/purchase")
def purchase_handbook(handbook_id: int, user_id: int, db: Session = Depends(get_db)):
    """Record handbook purchase"""
    handbook = db.query(Handbook).filter(Handbook.id == handbook_id).first()
    if not handbook:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Handbook not found"
        )
    
    # Check if user already purchased
    existing_purchase = db.query(HandbookPurchase).filter(
        HandbookPurchase.user_id == user_id,
        HandbookPurchase.handbook_id == handbook_id
    ).first()
    
    if existing_purchase:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User already owns this handbook"
        )
    
    purchase = HandbookPurchase(
        user_id=user_id,
        handbook_id=handbook_id,
        status="completed"
    )
    
    db.add(purchase)
    db.commit()
    db.refresh(purchase)
    
    return {"message": "Handbook purchased successfully", "pdf_url": handbook.pdf_url}

@router.get("/user/{user_id}/handbooks")
def get_user_handbooks(user_id: int, db: Session = Depends(get_db)):
    """Get all handbooks owned by a user"""
    purchases = db.query(HandbookPurchase).filter(HandbookPurchase.user_id == user_id).all()
    return [{"handbook_id": p.handbook_id, "purchased_at": p.purchase_date, "pdf_url": p.handbook.pdf_url} for p in purchases]

@router.delete("/{handbook_id}")
def delete_handbook(handbook_id: int, db: Session = Depends(get_db)):
    """Delete handbook"""
    handbook = db.query(Handbook).filter(Handbook.id == handbook_id).first()
    if not handbook:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Handbook not found"
        )
    
    db.delete(handbook)
    db.commit()
    return {"message": "Handbook deleted successfully"}
