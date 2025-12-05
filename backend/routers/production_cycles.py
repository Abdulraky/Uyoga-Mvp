from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas.schemas import (
    ProductionCycleCreate, ProductionCycleUpdate, ProductionCycleResponse,
    InventoryCreate, InventoryUpdate, InventoryResponse,
    FinancialRecordCreate, FinancialRecordUpdate, FinancialRecordResponse,
    HarvestLogCreate, HarvestLogUpdate, HarvestLogResponse,
    GuideResponse, DiseaseResponse, HealthCheckCycleCreate, HealthCheckCycleResponse
)
from models.models import (
    ProductionCycle, Inventory, FinancialRecord, HarvestLog, 
    Guide, Disease, HealthCheckCycle, User
)
from database import get_db
from typing import List

router = APIRouter(prefix="/production-cycles", tags=["Production Cycles"])

# ==================== PRODUCTION CYCLE ENDPOINTS ====================

@router.post("/", response_model=ProductionCycleResponse)
def create_production_cycle(cycle: ProductionCycleCreate, db: Session = Depends(get_db)):
    """Create a new production cycle for a farmer"""
    # Optional: Verify farmer exists, but allow creation anyway
    farmer = db.query(User).filter(User.id == cycle.crop_id).first()
    # If farmer doesn't exist, just use crop_id as farmer_id anyway (for testing)
    
    db_cycle = ProductionCycle(
        farmer_id=cycle.crop_id,  # Use crop_id as farmer_id temporarily
        crop_id=cycle.crop_id,
        cycle_number=cycle.cycle_number,
        expected_yield=cycle.expected_yield,
        status="planning"
    )
    db.add(db_cycle)
    db.commit()
    db.refresh(db_cycle)
    return db_cycle

@router.get("/{cycle_id}", response_model=ProductionCycleResponse)
def get_production_cycle(cycle_id: int, db: Session = Depends(get_db)):
    """Get a specific production cycle"""
    cycle = db.query(ProductionCycle).filter(ProductionCycle.id == cycle_id).first()
    if not cycle:
        raise HTTPException(status_code=404, detail="Production cycle not found")
    return cycle

@router.get("/farmer/{farmer_id}", response_model=List[ProductionCycleResponse])
def get_farmer_cycles(farmer_id: int, db: Session = Depends(get_db)):
    """Get all production cycles for a farmer"""
    cycles = db.query(ProductionCycle).filter(ProductionCycle.farmer_id == farmer_id).all()
    return cycles

@router.put("/{cycle_id}", response_model=ProductionCycleResponse)
def update_production_cycle(cycle_id: int, cycle: ProductionCycleUpdate, db: Session = Depends(get_db)):
    """Update a production cycle"""
    db_cycle = db.query(ProductionCycle).filter(ProductionCycle.id == cycle_id).first()
    if not db_cycle:
        raise HTTPException(status_code=404, detail="Production cycle not found")
    
    if cycle.status:
        db_cycle.status = cycle.status
    if cycle.actual_yield is not None:
        db_cycle.actual_yield = cycle.actual_yield
    if cycle.end_date:
        db_cycle.end_date = cycle.end_date
    
    db.commit()
    db.refresh(db_cycle)
    return db_cycle

@router.delete("/{cycle_id}")
def delete_production_cycle(cycle_id: int, db: Session = Depends(get_db)):
    """Delete a production cycle"""
    cycle = db.query(ProductionCycle).filter(ProductionCycle.id == cycle_id).first()
    if not cycle:
        raise HTTPException(status_code=404, detail="Production cycle not found")
    db.delete(cycle)
    db.commit()
    return {"message": "Production cycle deleted"}

# ==================== INVENTORY ENDPOINTS ====================

@router.post("/{cycle_id}/inventory", response_model=InventoryResponse)
def add_inventory_item(cycle_id: int, item: InventoryCreate, db: Session = Depends(get_db)):
    """Add inventory item to a production cycle"""
    cycle = db.query(ProductionCycle).filter(ProductionCycle.id == cycle_id).first()
    if not cycle:
        raise HTTPException(status_code=404, detail="Production cycle not found")
    
    db_item = Inventory(
        cycle_id=cycle_id,
        item_type=item.item_type,
        quantity=item.quantity,
        unit=item.unit,
        unit_cost=item.unit_cost,
        supplier=item.supplier
    )
    db.add(db_item)
    
    # Update cycle total cost
    cycle.total_cost = db.query(Inventory).filter(
        Inventory.cycle_id == cycle_id
    ).all()
    cycle.total_cost = sum([inv.quantity * inv.unit_cost for inv in cycle.total_cost] + [item.quantity * item.unit_cost])
    
    db.commit()
    db.refresh(db_item)
    return db_item

@router.get("/{cycle_id}/inventory", response_model=List[InventoryResponse])
def get_cycle_inventory(cycle_id: int, db: Session = Depends(get_db)):
    """Get all inventory items for a production cycle"""
    items = db.query(Inventory).filter(Inventory.cycle_id == cycle_id).all()
    return items

@router.put("/inventory/{item_id}", response_model=InventoryResponse)
def update_inventory_item(item_id: int, item: InventoryUpdate, db: Session = Depends(get_db)):
    """Update an inventory item"""
    db_item = db.query(Inventory).filter(Inventory.id == item_id).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Inventory item not found")
    
    if item.quantity is not None:
        db_item.quantity = item.quantity
    if item.unit_cost is not None:
        db_item.unit_cost = item.unit_cost
    if item.supplier is not None:
        db_item.supplier = item.supplier
    
    db.commit()
    db.refresh(db_item)
    return db_item

@router.delete("/inventory/{item_id}")
def delete_inventory_item(item_id: int, db: Session = Depends(get_db)):
    """Delete an inventory item"""
    item = db.query(Inventory).filter(Inventory.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Inventory item not found")
    db.delete(item)
    db.commit()
    return {"message": "Inventory item deleted"}

# ==================== FINANCIAL RECORD ENDPOINTS ====================

@router.post("/{cycle_id}/financials", response_model=FinancialRecordResponse)
def create_financial_record(cycle_id: int, record: FinancialRecordCreate, db: Session = Depends(get_db)):
    """Create financial record for a production cycle"""
    cycle = db.query(ProductionCycle).filter(ProductionCycle.id == cycle_id).first()
    if not cycle:
        raise HTTPException(status_code=404, detail="Production cycle not found")
    
    # Calculate input costs from inventory
    inventory_items = db.query(Inventory).filter(Inventory.cycle_id == cycle_id).all()
    input_costs = sum([item.quantity * item.unit_cost for item in inventory_items])
    
    db_record = FinancialRecord(
        cycle_id=cycle_id,
        input_costs=input_costs,
        labour_cost=record.labour_cost or 0,
        transport_cost=record.transport_cost or 0,
        other_costs=record.other_costs or 0
    )
    
    # Calculate totals
    db_record.total_costs = db_record.input_costs + db_record.labour_cost + db_record.transport_cost + db_record.other_costs
    
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record

@router.get("/{cycle_id}/financials", response_model=FinancialRecordResponse)
def get_financial_record(cycle_id: int, db: Session = Depends(get_db)):
    """Get financial record for a production cycle"""
    record = db.query(FinancialRecord).filter(FinancialRecord.cycle_id == cycle_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Financial record not found")
    return record

@router.put("/{cycle_id}/financials", response_model=FinancialRecordResponse)
def update_financial_record(cycle_id: int, record: FinancialRecordUpdate, db: Session = Depends(get_db)):
    """Update financial record"""
    db_record = db.query(FinancialRecord).filter(FinancialRecord.cycle_id == cycle_id).first()
    if not db_record:
        raise HTTPException(status_code=404, detail="Financial record not found")
    
    if record.labour_cost is not None:
        db_record.labour_cost = record.labour_cost
    if record.transport_cost is not None:
        db_record.transport_cost = record.transport_cost
    if record.other_costs is not None:
        db_record.other_costs = record.other_costs
    
    # Recalculate totals
    db_record.total_costs = db_record.input_costs + db_record.labour_cost + db_record.transport_cost + db_record.other_costs
    
    db.commit()
    db.refresh(db_record)
    return db_record

# ==================== HARVEST LOG ENDPOINTS ====================

@router.post("/{cycle_id}/harvest-log", response_model=HarvestLogResponse)
def add_harvest_log(cycle_id: int, log: HarvestLogCreate, db: Session = Depends(get_db)):
    """Add harvest entry to a production cycle"""
    cycle = db.query(ProductionCycle).filter(ProductionCycle.id == cycle_id).first()
    if not cycle:
        raise HTTPException(status_code=404, detail="Production cycle not found")
    
    total_revenue = (log.price_per_kg or 0) * log.quantity_kg
    
    db_log = HarvestLog(
        cycle_id=cycle_id,
        quantity_kg=log.quantity_kg,
        grade=log.grade,
        buyer_name=log.buyer_name,
        price_per_kg=log.price_per_kg,
        total_revenue=total_revenue,
        post_harvest_loss_kg=log.post_harvest_loss_kg or 0
    )
    
    db.add(db_log)
    
    # Update cycle total revenue
    harvest_logs = db.query(HarvestLog).filter(HarvestLog.cycle_id == cycle_id).all()
    cycle.total_revenue = sum([h.total_revenue or 0 for h in harvest_logs]) + total_revenue
    
    db.commit()
    db.refresh(db_log)
    return db_log

@router.get("/{cycle_id}/harvest-log", response_model=List[HarvestLogResponse])
def get_harvest_logs(cycle_id: int, db: Session = Depends(get_db)):
    """Get all harvest logs for a production cycle"""
    logs = db.query(HarvestLog).filter(HarvestLog.cycle_id == cycle_id).all()
    return logs

@router.put("/harvest-log/{log_id}", response_model=HarvestLogResponse)
def update_harvest_log(log_id: int, log: HarvestLogUpdate, db: Session = Depends(get_db)):
    """Update a harvest log entry"""
    db_log = db.query(HarvestLog).filter(HarvestLog.id == log_id).first()
    if not db_log:
        raise HTTPException(status_code=404, detail="Harvest log not found")
    
    if log.quantity_kg is not None:
        db_log.quantity_kg = log.quantity_kg
    if log.price_per_kg is not None:
        db_log.price_per_kg = log.price_per_kg
    if log.grade is not None:
        db_log.grade = log.grade
    if log.buyer_name is not None:
        db_log.buyer_name = log.buyer_name
    if log.post_harvest_loss_kg is not None:
        db_log.post_harvest_loss_kg = log.post_harvest_loss_kg
    
    # Recalculate revenue
    db_log.total_revenue = (db_log.price_per_kg or 0) * db_log.quantity_kg
    
    db.commit()
    db.refresh(db_log)
    return db_log

@router.delete("/harvest-log/{log_id}")
def delete_harvest_log(log_id: int, db: Session = Depends(get_db)):
    """Delete a harvest log entry"""
    log = db.query(HarvestLog).filter(HarvestLog.id == log_id).first()
    if not log:
        raise HTTPException(status_code=404, detail="Harvest log not found")
    db.delete(log)
    db.commit()
    return {"message": "Harvest log deleted"}

# ==================== GUIDES ENDPOINTS ====================

@router.get("/guides/{mushroom_type}", response_model=List[GuideResponse])
def get_guides_by_mushroom(mushroom_type: str, db: Session = Depends(get_db)):
    """Get all guides for a specific mushroom type"""
    guides = db.query(Guide).filter(Guide.mushroom_type == mushroom_type).all()
    return guides

@router.get("/guides/stage/{stage}", response_model=List[GuideResponse])
def get_guides_by_stage(stage: str, db: Session = Depends(get_db)):
    """Get all guides for a specific production stage"""
    guides = db.query(Guide).filter(Guide.stage == stage).all()
    return guides

# ==================== DISEASE DIAGNOSIS ENDPOINTS ====================

@router.get("/diseases", response_model=List[DiseaseResponse])
def get_all_diseases(db: Session = Depends(get_db)):
    """Get all disease/contamination records"""
    diseases = db.query(Disease).all()
    return diseases

@router.get("/diseases/{mushroom_type}", response_model=List[DiseaseResponse])
def get_diseases_by_mushroom(mushroom_type: str, db: Session = Depends(get_db)):
    """Get diseases affecting a specific mushroom type"""
    diseases = db.query(Disease).all()
    return [d for d in diseases if mushroom_type in (d.affected_mushroom_types or "").split(",")]

# ==================== HEALTH CHECK CYCLE ENDPOINTS ====================

@router.post("/{cycle_id}/health-check", response_model=HealthCheckCycleResponse)
def add_health_check(cycle_id: int, check: HealthCheckCycleCreate, db: Session = Depends(get_db)):
    """Add health check for a production cycle"""
    cycle = db.query(ProductionCycle).filter(ProductionCycle.id == cycle_id).first()
    if not cycle:
        raise HTTPException(status_code=404, detail="Production cycle not found")
    
    # Determine assessment based on temperature and humidity
    alert_triggered = False
    assessment = "healthy"
    recommendation = None
    
    if check.temperature < 22 or check.temperature > 28 or check.humidity < 70 or check.humidity > 90:
        assessment = "stressed"
        alert_triggered = True
        recommendation = "Environmental conditions are outside optimal range. Adjust temperature/humidity."
    
    db_check = HealthCheckCycle(
        cycle_id=cycle_id,
        temperature=check.temperature,
        humidity=check.humidity,
        co2_level=check.co2_level,
        observations=check.observations,
        assessment=assessment,
        alert_triggered=alert_triggered,
        recommendation=recommendation
    )
    
    db.add(db_check)
    db.commit()
    db.refresh(db_check)
    return db_check

@router.get("/{cycle_id}/health-checks", response_model=List[HealthCheckCycleResponse])
def get_health_checks(cycle_id: int, db: Session = Depends(get_db)):
    """Get all health checks for a production cycle"""
    checks = db.query(HealthCheckCycle).filter(HealthCheckCycle.cycle_id == cycle_id).all()
    return checks
