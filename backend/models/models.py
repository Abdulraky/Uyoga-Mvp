from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Text, Enum as SQLEnum, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime
import enum

class UserRole(str, enum.Enum):
    FARMER = "farmer"
    EXPERT = "expert"
    ADMIN = "admin"

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    phone = Column(String, nullable=True)
    password_hash = Column(String)
    role = Column(SQLEnum(UserRole), default=UserRole.FARMER)
    location = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Enhanced farm profile fields
    mushroom_types = Column(String, nullable=True)  # comma-separated: "button,oyster,shiitake"
    farm_size = Column(Float, nullable=True)  # in square meters
    production_capacity = Column(Float, nullable=True)  # kg per cycle
    county = Column(String, nullable=True)  # Kenya county
    baseline_income = Column(Float, nullable=True)  # KSH per month
    
    crops = relationship("Crop", back_populates="farmer")
    production_cycles = relationship("ProductionCycle", back_populates="farmer")
    expert_profile = relationship("Expert", back_populates="user", uselist=False)

class CropStage(str, enum.Enum):
    SPAWN_RUNNING = "spawn_running"
    PINNING = "pinning"
    FRUITING = "fruiting"

class Substrate(str, enum.Enum):
    SAWDUST = "sawdust"
    STRAW = "straw"
    COMPOST = "compost"
    MIXED = "mixed"

class Crop(Base):
    __tablename__ = "crops"
    
    id = Column(Integer, primary_key=True, index=True)
    farmer_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    crop_name = Column(String, index=True)
    mushroom_type = Column(String)  # e.g., oyster, shiitake, button
    location = Column(String)
    stage = Column(SQLEnum(CropStage), default=CropStage.SPAWN_RUNNING)
    temperature = Column(Float)  # in Celsius
    humidity = Column(Float)  # percentage
    substrate = Column(SQLEnum(Substrate))
    has_mold = Column(Boolean, default=False)
    notes = Column(Text, nullable=True)
    photo_url = Column(String, nullable=True)
    health_status = Column(String, nullable=True)  # healthy/stressed/critical
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    farmer = relationship("User", back_populates="crops")
    health_checks = relationship("HealthCheck", back_populates="crop")
    harvests = relationship("Harvest", back_populates="crop")

class HealthCheck(Base):
    __tablename__ = "health_checks"
    
    id = Column(Integer, primary_key=True, index=True)
    crop_id = Column(Integer, ForeignKey("crops.id"), nullable=False, index=True)
    temperature = Column(Float)
    humidity = Column(Float)
    observations = Column(Text)
    assessment = Column(String)  # healthy/stressed/critical
    recommendations = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    crop = relationship("Crop", back_populates="health_checks")

class Harvest(Base):
    __tablename__ = "harvests"
    
    id = Column(Integer, primary_key=True, index=True)
    crop_id = Column(Integer, ForeignKey("crops.id"), nullable=False, index=True)
    yield_kg = Column(Float)
    harvest_date = Column(DateTime, default=datetime.utcnow)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    crop = relationship("Crop", back_populates="harvests")

class ExpertSpecialty(str, enum.Enum):
    SPAWN_SUPPLY = "spawn_supply"
    SUBSTRATE = "substrate"
    MARKET_ACCESS = "market_access"
    GENERAL_CONSULTING = "general_consulting"
    PEST_MANAGEMENT = "pest_management"

class Expert(Base):
    __tablename__ = "experts"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    specialty = Column(SQLEnum(ExpertSpecialty))
    bio = Column(Text, nullable=True)
    profile_image = Column(String, nullable=True)  # URL to profile image
    consultation_fee = Column(Float, default=0)  # in Ksh
    is_verified = Column(Boolean, default=False)
    rating = Column(Float, default=0)
    reviews_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User", back_populates="expert_profile")

class Handbook(Base):
    __tablename__ = "handbooks"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text)
    pdf_url = Column(String)
    price = Column(Float, default=0)  # in Ksh
    author = Column(String)
    category = Column(String)  # beginner, intermediate, advanced
    created_at = Column(DateTime, default=datetime.utcnow)
    
    purchases = relationship("HandbookPurchase", back_populates="handbook")

class HandbookPurchase(Base):
    __tablename__ = "handbook_purchases"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    handbook_id = Column(Integer, ForeignKey("handbooks.id"), nullable=False, index=True)
    purchase_date = Column(DateTime, default=datetime.utcnow)
    payment_id = Column(String, nullable=True)
    status = Column(String, default="completed")  # pending/completed
    
    handbook = relationship("Handbook", back_populates="purchases")

class Payment(Base):
    __tablename__ = "payments"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    amount = Column(Float)  # in Ksh
    payment_method = Column(String)  # mpesa, card, etc
    status = Column(String, default="pending")  # pending/completed/failed
    transaction_id = Column(String, nullable=True)
    reference = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class ExpertRequest(Base):
    __tablename__ = "expert_requests"
    
    id = Column(Integer, primary_key=True, index=True)
    farmer_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    expert_id = Column(Integer, ForeignKey("experts.id"), nullable=True, index=True)
    description = Column(Text)
    status = Column(String, default="pending")  # pending/assigned/completed
    created_at = Column(DateTime, default=datetime.utcnow)

class ProductionCycle(Base):
    """Track production cycles for each crop (farmers do 3-4 cycles per year)"""
    __tablename__ = "production_cycles"
    
    id = Column(Integer, primary_key=True, index=True)
    farmer_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    crop_id = Column(Integer, ForeignKey("crops.id"), nullable=False, index=True)
    cycle_number = Column(Integer)  # 1st cycle, 2nd cycle, etc
    mushroom_type = Column(String, nullable=True)  # oyster, button, shiitake, etc
    start_date = Column(DateTime, default=datetime.utcnow)
    end_date = Column(DateTime, nullable=True)
    status = Column(String, default="planning")  # planning, running, harvested, completed
    expected_yield = Column(Float, nullable=True)  # kg
    actual_yield = Column(Float, nullable=True)  # kg
    total_cost = Column(Float, default=0)  # calculated from inventory
    total_revenue = Column(Float, default=0)  # calculated from harvest
    total_profit = Column(Float, default=0)  # calculated
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    farmer = relationship("User", back_populates="production_cycles")
    inventory = relationship("Inventory", back_populates="cycle")
    financials = relationship("FinancialRecord", back_populates="cycle")
    harvest_logs = relationship("HarvestLog", back_populates="cycle")
    health_checks = relationship("HealthCheckCycle", back_populates="cycle")

class Inventory(Base):
    """Track inputs/materials for each production cycle"""
    __tablename__ = "inventory"
    
    id = Column(Integer, primary_key=True, index=True)
    cycle_id = Column(Integer, ForeignKey("production_cycles.id"), nullable=False, index=True)
    item_type = Column(String)  # bag, tray, spawn, compost, casing_soil, etc
    quantity = Column(Float)  # number of bags, liters of compost, etc
    unit = Column(String)  # pieces, liters, kg, etc
    unit_cost = Column(Float)  # cost per unit in KSH
    purchase_date = Column(DateTime, default=datetime.utcnow)
    supplier = Column(String, nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    cycle = relationship("ProductionCycle", back_populates="inventory")

class FinancialRecord(Base):
    """Track all costs and revenue for a production cycle"""
    __tablename__ = "financial_records"
    
    id = Column(Integer, primary_key=True, index=True)
    cycle_id = Column(Integer, ForeignKey("production_cycles.id"), nullable=False, index=True)
    input_costs = Column(Float, default=0)  # sum of inventory costs
    labour_cost = Column(Float, default=0)  # manual entry
    transport_cost = Column(Float, default=0)  # manual entry
    other_costs = Column(Float, default=0)  # other expenses
    total_costs = Column(Float, default=0)  # calculated
    total_revenue = Column(Float, default=0)  # from harvest logs
    total_profit = Column(Float, default=0)  # calculated: revenue - costs
    roi_percentage = Column(Float, nullable=True)  # return on investment %
    break_even_date = Column(DateTime, nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    cycle = relationship("ProductionCycle", back_populates="financials")

class HarvestLog(Base):
    """Daily harvest records for tracking yield and sales"""
    __tablename__ = "harvest_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    cycle_id = Column(Integer, ForeignKey("production_cycles.id"), nullable=False, index=True)
    harvest_date = Column(DateTime, default=datetime.utcnow)
    quantity_kg = Column(Float)  # weight harvested
    grade = Column(String)  # A, B, C quality grades
    buyer_name = Column(String, nullable=True)
    price_per_kg = Column(Float, nullable=True)  # KSH per kg
    total_revenue = Column(Float, nullable=True)  # calculated: quantity * price
    post_harvest_loss_kg = Column(Float, default=0)  # kg lost to spoilage
    quality_notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    cycle = relationship("ProductionCycle", back_populates="harvest_logs")

class Guide(Base):
    """Growing guides for different mushroom types and stages"""
    __tablename__ = "guides"
    
    id = Column(Integer, primary_key=True, index=True)
    mushroom_type = Column(String, index=True)  # button, oyster, shiitake
    stage = Column(String)  # composting, spawn_running, casing, pinning, harvesting
    title = Column(String)
    description = Column(Text)
    instructions = Column(Text)  # JSON array of steps
    temperature_range = Column(String, nullable=True)  # e.g., "22-28"
    humidity_range = Column(String, nullable=True)  # e.g., "70-90"
    duration_days = Column(Integer, nullable=True)  # how long this stage takes
    common_issues = Column(Text, nullable=True)  # JSON array of issues
    tips = Column(Text, nullable=True)
    media_url = Column(String, nullable=True)  # video or image URL
    created_at = Column(DateTime, default=datetime.utcnow)

class Disease(Base):
    """Disease/contamination database for diagnosis"""
    __tablename__ = "diseases"
    
    id = Column(Integer, primary_key=True, index=True)
    disease_name = Column(String, index=True)
    description = Column(Text)
    symptoms = Column(Text)  # JSON array of symptoms
    affected_mushroom_types = Column(String)  # comma-separated: button,oyster,shiitake
    treatment = Column(Text)
    prevention = Column(Text)
    severity = Column(String)  # low, medium, high, critical
    common_in_counties = Column(String, nullable=True)  # Kenya counties
    created_at = Column(DateTime, default=datetime.utcnow)

class HealthCheckCycle(Base):
    """Health checks linked to production cycles (extended from original HealthCheck)"""
    __tablename__ = "health_checks_cycle"
    
    id = Column(Integer, primary_key=True, index=True)
    cycle_id = Column(Integer, ForeignKey("production_cycles.id"), nullable=False, index=True)
    temperature = Column(Float)
    humidity = Column(Float)
    co2_level = Column(Float, nullable=True)
    observations = Column(Text)
    assessment = Column(String)  # healthy/stressed/critical
    alert_triggered = Column(Boolean, default=False)
    recommendation = Column(Text, nullable=True)
    county_specific_tip = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    cycle = relationship("ProductionCycle", back_populates="health_checks")

class OTPRequest(Base):
    """Store OTP requests for phone number authentication"""
    __tablename__ = "otp_requests"
    
    id = Column(Integer, primary_key=True, index=True)
    phone = Column(String, index=True)  # e.g., 254712345678
    otp_code = Column(String)  # 6-digit code
    is_verified = Column(Boolean, default=False)
    attempts = Column(Integer, default=0)
    max_attempts = Column(Integer, default=3)
    created_at = Column(DateTime, default=datetime.utcnow)
    expires_at = Column(DateTime)  # OTP expires after 10 minutes
    verified_at = Column(DateTime, nullable=True)

class DiscussionTopic(Base):
    """Community discussion topics - moderated by admin"""
    __tablename__ = "discussion_topics"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text)
    category = Column(String, index=True)  # disease_management, market_access, soil_substrate, pest_control, equipment, production_tips, supply_chain
    farmer_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    is_approved = Column(Boolean, default=False)  # Admin moderation
    is_pinned = Column(Boolean, default=False)  # Admin can pin important topics
    rejection_reason = Column(Text, nullable=True)
    moderated_by = Column(Integer, ForeignKey("users.id"), nullable=True)  # Admin ID
    moderated_at = Column(DateTime, nullable=True)
    views_count = Column(Integer, default=0)
    replies_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    farmer = relationship("User", foreign_keys=[farmer_id])
    moderator = relationship("User", foreign_keys=[moderated_by])
    posts = relationship("DiscussionPost", back_populates="topic")

class DiscussionPost(Base):
    """Posts/replies within a discussion topic - also moderated"""
    __tablename__ = "discussion_posts"
    
    id = Column(Integer, primary_key=True, index=True)
    topic_id = Column(Integer, ForeignKey("discussion_topics.id"), nullable=False, index=True)
    farmer_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    content = Column(Text)
    is_approved = Column(Boolean, default=False)  # Admin moderation
    is_marked_helpful = Column(Boolean, default=False)
    rejection_reason = Column(Text, nullable=True)
    moderated_by = Column(Integer, ForeignKey("users.id"), nullable=True)  # Admin ID
    moderated_at = Column(DateTime, nullable=True)
    likes_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    topic = relationship("DiscussionTopic", back_populates="posts")
    farmer = relationship("User", foreign_keys=[farmer_id])
    moderator = relationship("User", foreign_keys=[moderated_by])
