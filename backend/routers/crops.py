from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models.models import Crop, HealthCheck
from schemas.schemas import CropCreate, CropResponse, CropUpdate, HealthCheckCreate, HealthCheckResponse
from typing import List

router = APIRouter()

# Health assessment logic based on conditions
def assess_crop_health(temperature: float, humidity: float, has_mold: bool) -> tuple:
    """
    Assess crop health based on temperature, humidity, and mold presence
    Returns (assessment, recommendations)
    """
    assessment = "healthy"
    recommendations = []
    
    # Temperature check
    if 22 <= temperature <= 28:
        recommendations.append("✓ Temperature is optimal (22-28°C)")
    elif temperature < 22:
        recommendations.append("⚠ Temperature too low. Increase heating. Ideal: 22-28°C")
        assessment = "stressed"
    elif temperature > 28:
        recommendations.append("⚠ Temperature too high. Improve ventilation. Ideal: 22-28°C")
        assessment = "stressed"
    
    # Humidity check
    if 70 <= humidity <= 90:
        recommendations.append("✓ Humidity is optimal (70-90%)")
    elif humidity < 70:
        recommendations.append("⚠ Humidity too low. Mist frequently. Ideal: 70-90%")
        assessment = "stressed"
    elif humidity > 90:
        recommendations.append("⚠ Humidity too high. Improve ventilation. Ideal: 70-90%")
        assessment = "stressed"
    
    # Mold check
    if has_mold:
        recommendations.append("🚨 Mold detected! Increase air circulation and reduce humidity immediately")
        assessment = "critical"
    
    return assessment, recommendations

@router.post("/", response_model=CropResponse)
def create_crop(crop_data: CropCreate, farmer_id: int, db: Session = Depends(get_db)):
    """Create a new crop entry"""
    new_crop = Crop(
        farmer_id=farmer_id,
        crop_name=crop_data.crop_name,
        mushroom_type=crop_data.mushroom_type,
        location=crop_data.location,
        stage=crop_data.stage,
        temperature=crop_data.temperature,
        humidity=crop_data.humidity,
        substrate=crop_data.substrate,
        has_mold=crop_data.has_mold,
        notes=crop_data.notes
    )
    
    # Assess health
    assessment, recommendations = assess_crop_health(
        crop_data.temperature,
        crop_data.humidity,
        crop_data.has_mold
    )
    new_crop.health_status = assessment
    
    db.add(new_crop)
    db.commit()
    db.refresh(new_crop)
    return new_crop

@router.get("/farmer/{farmer_id}", response_model=List[CropResponse])
def get_farmer_crops(farmer_id: int, db: Session = Depends(get_db)):
    """Get all crops for a specific farmer"""
    crops = db.query(Crop).filter(Crop.farmer_id == farmer_id).all()
    return crops

@router.get("/{crop_id}", response_model=CropResponse)
def get_crop(crop_id: int, db: Session = Depends(get_db)):
    """Get a specific crop"""
    crop = db.query(Crop).filter(Crop.id == crop_id).first()
    if not crop:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Crop not found"
        )
    return crop

@router.put("/{crop_id}", response_model=CropResponse)
def update_crop(crop_id: int, crop_data: CropUpdate, db: Session = Depends(get_db)):
    """Update crop information"""
    crop = db.query(Crop).filter(Crop.id == crop_id).first()
    if not crop:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Crop not found"
        )
    
    if crop_data.stage:
        crop.stage = crop_data.stage
    if crop_data.temperature is not None:
        crop.temperature = crop_data.temperature
    if crop_data.humidity is not None:
        crop.humidity = crop_data.humidity
    if crop_data.has_mold is not None:
        crop.has_mold = crop_data.has_mold
    if crop_data.notes:
        crop.notes = crop_data.notes
    
    # Re-assess health
    assessment, _ = assess_crop_health(crop.temperature, crop.humidity, crop.has_mold)
    crop.health_status = assessment
    
    db.commit()
    db.refresh(crop)
    return crop

@router.post("/{crop_id}/health-check", response_model=HealthCheckResponse)
def perform_health_check(crop_id: int, check_data: HealthCheckCreate, db: Session = Depends(get_db)):
    """Perform a health check on a crop"""
    crop = db.query(Crop).filter(Crop.id == crop_id).first()
    if not crop:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Crop not found"
        )
    
    assessment, recommendations = assess_crop_health(
        check_data.temperature,
        check_data.humidity,
        False  # Assume no mold for general health check
    )
    
    health_check = HealthCheck(
        crop_id=crop_id,
        temperature=check_data.temperature,
        humidity=check_data.humidity,
        observations=check_data.observations,
        assessment=assessment,
        recommendations="\n".join(recommendations)
    )
    
    db.add(health_check)
    db.commit()
    db.refresh(health_check)
    return health_check

@router.get("/{crop_id}/health-history", response_model=List[HealthCheckResponse])
def get_crop_health_history(crop_id: int, db: Session = Depends(get_db)):
    """Get health check history for a crop"""
    checks = db.query(HealthCheck).filter(HealthCheck.crop_id == crop_id).all()
    return checks

@router.delete("/{crop_id}")
def delete_crop(crop_id: int, db: Session = Depends(get_db)):
    """Delete a crop entry"""
    crop = db.query(Crop).filter(Crop.id == crop_id).first()
    if not crop:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Crop not found"
        )
    
    db.delete(crop)
    db.commit()
    return {"message": "Crop deleted successfully"}
