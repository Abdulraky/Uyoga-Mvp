from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models.models import User, UserRole
from schemas.schemas import UserCreate, UserResponse, UserUpdate
from passlib.context import CryptContext

router = APIRouter()

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

@router.post("/register", response_model=UserResponse)
def register_user(user_data: UserCreate, db: Session = Depends(get_db)):
    """Register a new user"""
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    hashed_password = hash_password(user_data.password)
    new_user = User(
        name=user_data.name,
        email=user_data.email,
        phone=user_data.phone,
        location=user_data.location,
        password_hash=hashed_password,
        role=UserRole[user_data.role.upper()] if user_data.role else UserRole.FARMER
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    """Get user by ID"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user

@router.put("/users/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user_data: UserUpdate, db: Session = Depends(get_db)):
    """Update user information"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    if user_data.name:
        user.name = user_data.name
    if user_data.phone:
        user.phone = user_data.phone
    if user_data.location:
        user.location = user_data.location
    if user_data.mushroom_types is not None:
        user.mushroom_types = user_data.mushroom_types
    if user_data.farm_size is not None:
        user.farm_size = user_data.farm_size
    if user_data.production_capacity is not None:
        user.production_capacity = user_data.production_capacity
    if user_data.county is not None:
        user.county = user_data.county
    if user_data.baseline_income is not None:
        user.baseline_income = user_data.baseline_income
    
    db.commit()
    db.refresh(user)
    return user

@router.get("/users/{user_id}/profile", response_model=UserResponse)
def get_user_profile(user_id: int, db: Session = Depends(get_db)):
    """Get complete farm profile for a user"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user

@router.put("/users/{user_id}/profile", response_model=UserResponse)
def update_user_profile(user_id: int, user_data: UserUpdate, db: Session = Depends(get_db)):
    """Update complete farm profile"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    if user_data.name:
        user.name = user_data.name
    if user_data.phone:
        user.phone = user_data.phone
    if user_data.location:
        user.location = user_data.location
    if user_data.mushroom_types is not None:
        user.mushroom_types = user_data.mushroom_types
    if user_data.farm_size is not None:
        user.farm_size = user_data.farm_size
    if user_data.production_capacity is not None:
        user.production_capacity = user_data.production_capacity
    if user_data.county is not None:
        user.county = user_data.county
    if user_data.baseline_income is not None:
        user.baseline_income = user_data.baseline_income
    
    db.commit()
    db.refresh(user)
    return user

@router.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    """Delete a user"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    db.delete(user)
    db.commit()
    return {"message": "User deleted successfully"}
