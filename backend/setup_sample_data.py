#!/usr/bin/env python3
"""
Setup script to create sample production cycle data for testing API integration
"""
import sys
sys.path.insert(0, '/Users/abduliraki/Uyoga/backend')

from datetime import datetime, timedelta
from database import SessionLocal, engine, Base
from models.models import User, ProductionCycle

def create_sample_data():
    # Create all tables first
    Base.metadata.create_all(bind=engine)
    print("✓ Database tables created")
    
    db = SessionLocal()
    
    try:
        # Check if we already have sample data
        existing_cycles = db.query(ProductionCycle).filter(
            ProductionCycle.farmer_id == 1
        ).all()
        
        if len(existing_cycles) >= 5:
            print("✓ Sample data already exists")
            return
        
        # Create sample cycles for farmer 1
        sample_cycles = [
            {
                'farmer_id': 1,
                'crop_id': 1,
                'cycle_number': 1,
                'mushroom_type': 'Button Mushroom',
                'status': 'completed',
                'expected_yield': 25.0,
                'actual_yield': 29.0,
                'total_cost': 8500.0,
                'total_revenue': 15200.0,
                'total_profit': 6700.0,
                'start_date': datetime.utcnow() - timedelta(days=60),
                'end_date': datetime.utcnow() - timedelta(days=45),
            },
            {
                'farmer_id': 1,
                'crop_id': 2,
                'cycle_number': 2,
                'mushroom_type': 'Oyster Mushroom',
                'status': 'completed',
                'expected_yield': 30.0,
                'actual_yield': 35.0,
                'total_cost': 7200.0,
                'total_revenue': 14800.0,
                'total_profit': 7600.0,
                'start_date': datetime.utcnow() - timedelta(days=50),
                'end_date': datetime.utcnow() - timedelta(days=30),
            },
            {
                'farmer_id': 1,
                'crop_id': 3,
                'cycle_number': 3,
                'mushroom_type': 'Button Mushroom',
                'status': 'running',
                'expected_yield': 28.0,
                'actual_yield': 16.0,
                'total_cost': 8800.0,
                'total_revenue': 9200.0,
                'total_profit': 400.0,
                'start_date': datetime.utcnow() - timedelta(days=20),
                'end_date': None,
            },
            {
                'farmer_id': 1,
                'crop_id': 1,
                'cycle_number': 4,
                'mushroom_type': 'Oyster Mushroom',
                'status': 'planning',
                'expected_yield': 32.0,
                'actual_yield': None,
                'total_cost': 7500.0,
                'total_revenue': 0.0,
                'total_profit': 0.0,
                'start_date': datetime.utcnow() + timedelta(days=5),
                'end_date': None,
            },
            {
                'farmer_id': 1,
                'crop_id': 2,
                'cycle_number': 5,
                'mushroom_type': 'Shiitake',
                'status': 'completed',
                'expected_yield': 20.0,
                'actual_yield': 23.5,
                'total_cost': 6500.0,
                'total_revenue': 12800.0,
                'total_profit': 6300.0,
                'start_date': datetime.utcnow() - timedelta(days=90),
                'end_date': datetime.utcnow() - timedelta(days=70),
            },
        ]
        
        for cycle_data in sample_cycles:
            cycle = ProductionCycle(**cycle_data)
            db.add(cycle)
        
        db.commit()
        print(f"✓ Created {len(sample_cycles)} sample production cycles for farmer 1")
        
    except Exception as e:
        db.rollback()
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    create_sample_data()
