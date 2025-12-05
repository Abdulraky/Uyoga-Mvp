from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

# User schemas
class UserBase(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None
    location: Optional[str] = None
    role: str = "farmer"

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    location: Optional[str] = None
    mushroom_types: Optional[str] = None  # comma-separated
    farm_size: Optional[float] = None
    production_capacity: Optional[float] = None
    county: Optional[str] = None
    baseline_income: Optional[float] = None

class UserResponse(UserBase):
    id: int
    is_active: bool
    mushroom_types: Optional[str] = None
    farm_size: Optional[float] = None
    production_capacity: Optional[float] = None
    county: Optional[str] = None
    baseline_income: Optional[float] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

# Production Cycle schemas
class ProductionCycleCreate(BaseModel):
    crop_id: int
    cycle_number: int
    expected_yield: Optional[float] = None

class ProductionCycleUpdate(BaseModel):
    status: Optional[str] = None
    actual_yield: Optional[float] = None
    end_date: Optional[datetime] = None

class ProductionCycleResponse(BaseModel):
    id: int
    farmer_id: int
    crop_id: int
    cycle_number: int
    mushroom_type: Optional[str] = None
    status: str
    start_date: datetime
    end_date: Optional[datetime] = None
    expected_yield: Optional[float] = None
    actual_yield: Optional[float] = None
    total_cost: float
    total_revenue: float
    total_profit: float
    created_at: datetime
    
    class Config:
        from_attributes = True

# Inventory schemas
class InventoryCreate(BaseModel):
    cycle_id: int
    item_type: str
    quantity: float
    unit: str
    unit_cost: float
    supplier: Optional[str] = None

class InventoryUpdate(BaseModel):
    quantity: Optional[float] = None
    unit_cost: Optional[float] = None
    supplier: Optional[str] = None

class InventoryResponse(BaseModel):
    id: int
    cycle_id: int
    item_type: str
    quantity: float
    unit: str
    unit_cost: float
    supplier: Optional[str] = None
    purchase_date: datetime
    created_at: datetime
    
    class Config:
        from_attributes = True

# Financial Record schemas
class FinancialRecordCreate(BaseModel):
    cycle_id: int
    labour_cost: Optional[float] = None
    transport_cost: Optional[float] = None
    other_costs: Optional[float] = None

class FinancialRecordUpdate(BaseModel):
    labour_cost: Optional[float] = None
    transport_cost: Optional[float] = None
    other_costs: Optional[float] = None
    notes: Optional[str] = None

class FinancialRecordResponse(BaseModel):
    id: int
    cycle_id: int
    input_costs: float
    labour_cost: float
    transport_cost: float
    other_costs: float
    total_costs: float
    total_revenue: float
    total_profit: float
    roi_percentage: Optional[float] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

# Harvest Log schemas
class HarvestLogCreate(BaseModel):
    cycle_id: int
    quantity_kg: float
    grade: str  # A, B, C
    buyer_name: Optional[str] = None
    price_per_kg: Optional[float] = None
    post_harvest_loss_kg: Optional[float] = None

class HarvestLogUpdate(BaseModel):
    quantity_kg: Optional[float] = None
    grade: Optional[str] = None
    buyer_name: Optional[str] = None
    price_per_kg: Optional[float] = None
    post_harvest_loss_kg: Optional[float] = None

class HarvestLogResponse(BaseModel):
    id: int
    cycle_id: int
    harvest_date: datetime
    quantity_kg: float
    grade: str
    buyer_name: Optional[str] = None
    price_per_kg: Optional[float] = None
    total_revenue: Optional[float] = None
    post_harvest_loss_kg: float
    created_at: datetime
    
    class Config:
        from_attributes = True

# Guide schemas
class GuideCreate(BaseModel):
    mushroom_type: str
    stage: str
    title: str
    description: str
    instructions: str
    temperature_range: Optional[str] = None
    humidity_range: Optional[str] = None
    duration_days: Optional[int] = None
    common_issues: Optional[str] = None
    tips: Optional[str] = None

class GuideResponse(BaseModel):
    id: int
    mushroom_type: str
    stage: str
    title: str
    description: str
    instructions: str
    temperature_range: Optional[str] = None
    humidity_range: Optional[str] = None
    duration_days: Optional[int] = None
    common_issues: Optional[str] = None
    tips: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

# Disease schemas
class DiseaseCreate(BaseModel):
    disease_name: str
    description: str
    symptoms: str  # JSON array
    affected_mushroom_types: str
    treatment: str
    prevention: str
    severity: str
    common_in_counties: Optional[str] = None

class DiseaseResponse(BaseModel):
    id: int
    disease_name: str
    description: str
    symptoms: str
    affected_mushroom_types: str
    treatment: str
    prevention: str
    severity: str
    common_in_counties: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

# Health Check Cycle schemas
class HealthCheckCycleCreate(BaseModel):
    cycle_id: int
    temperature: float
    humidity: float
    co2_level: Optional[float] = None
    observations: Optional[str] = None

class HealthCheckCycleUpdate(BaseModel):
    temperature: Optional[float] = None
    humidity: Optional[float] = None
    observations: Optional[str] = None
    alert_triggered: Optional[bool] = None
    recommendation: Optional[str] = None

class HealthCheckCycleResponse(BaseModel):
    id: int
    cycle_id: int
    temperature: float
    humidity: float
    co2_level: Optional[float] = None
    observations: Optional[str] = None
    assessment: str
    alert_triggered: bool
    recommendation: Optional[str] = None
    county_specific_tip: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

# Crop schemas
class CropBase(BaseModel):
    crop_name: str
    mushroom_type: str
    location: str
    stage: str
    temperature: float
    humidity: float
    substrate: str
    has_mold: bool = False
    notes: Optional[str] = None

class CropCreate(CropBase):
    pass

class CropUpdate(BaseModel):
    stage: Optional[str] = None
    temperature: Optional[float] = None
    humidity: Optional[float] = None
    has_mold: Optional[bool] = None
    notes: Optional[str] = None
    health_status: Optional[str] = None

class CropResponse(CropBase):
    id: int
    farmer_id: int
    health_status: Optional[str] = None
    photo_url: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# Health Check schemas (existing - kept for backward compatibility)
class HealthCheckCreate(BaseModel):
    crop_id: int
    temperature: float
    humidity: float
    observations: Optional[str] = None

class HealthCheckResponse(BaseModel):
    id: int
    crop_id: int
    temperature: float
    humidity: float
    observations: Optional[str] = None
    assessment: str
    recommendations: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# Harvest schemas (existing - kept for backward compatibility)
class HarvestCreate(BaseModel):
    crop_id: int
    yield_kg: float
    notes: Optional[str] = None

class HarvestResponse(BaseModel):
    id: int
    crop_id: int
    yield_kg: float
    harvest_date: datetime
    notes: Optional[str] = None
    
    class Config:
        from_attributes = True

# Expert schemas
class ExpertCreate(BaseModel):
    specialty: str
    bio: Optional[str] = None
    profile_image: Optional[str] = None
    consultation_fee: float = 0

class ExpertUpdate(BaseModel):
    specialty: Optional[str] = None
    bio: Optional[str] = None
    profile_image: Optional[str] = None
    consultation_fee: Optional[float] = None

class ExpertResponse(BaseModel):
    id: int
    user_id: int
    specialty: str
    bio: Optional[str] = None
    profile_image: Optional[str] = None
    consultation_fee: float
    is_verified: bool
    rating: float
    reviews_count: int
    
    class Config:
        from_attributes = True

# Handbook schemas
class HandbookCreate(BaseModel):
    title: str
    description: str
    pdf_url: str
    price: float = 0
    author: str
    category: str

class HandbookUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    category: Optional[str] = None

class HandbookResponse(BaseModel):
    id: int
    title: str
    description: str
    pdf_url: str
    price: float
    author: str
    category: str
    
    class Config:
        from_attributes = True

# Payment schemas
class PaymentCreate(BaseModel):
    amount: float
    payment_method: str
    reference: str

class PaymentResponse(BaseModel):
    id: int
    user_id: int
    amount: float
    payment_method: str
    status: str
    transaction_id: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

# Expert Request schemas
class ExpertRequestCreate(BaseModel):
    description: str
    expert_id: Optional[int] = None

class ExpertRequestResponse(BaseModel):
    id: int
    farmer_id: int
    expert_id: Optional[int] = None
    description: str
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# OTP Authentication schemas
class OTPSendRequest(BaseModel):
    phone: str  # e.g., "0712345678" or "254712345678"

class OTPSendResponse(BaseModel):
    message: str
    phone: str
    expires_in: int  # seconds
    demo_otp: Optional[str] = None  # Only in demo mode

class OTPVerifyRequest(BaseModel):
    phone: str
    otp_code: str

class OTPVerifyResponse(BaseModel):
    message: str
    user_id: Optional[int] = None
    token: str  # JWT token
    user: Optional[UserResponse] = None
    is_new_user: bool  # True if user was just created
    
    class Config:
        from_attributes = True

class PhoneLoginRequest(BaseModel):
    phone: str
    otp_code: str

# Discussion/Community schemas
class DiscussionTopicCreate(BaseModel):
    title: str
    description: str
    category: str

class DiscussionTopicResponse(BaseModel):
    id: int
    title: str
    description: str
    category: str
    farmer_id: int
    is_approved: bool
    is_pinned: bool
    views_count: int
    replies_count: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class DiscussionPostCreate(BaseModel):
    content: str

class DiscussionPostResponse(BaseModel):
    id: int
    topic_id: int
    farmer_id: int
    content: str
    is_approved: bool
    is_marked_helpful: bool
    likes_count: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class DiscussionPostDetailResponse(DiscussionPostResponse):
    # Can extend with farmer details, etc.
    pass

class DiscussionTopicDetailResponse(DiscussionTopicResponse):
    posts: List[DiscussionPostResponse] = []
    
    class Config:
        from_attributes = True
