from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routers import users, crops, experts, handbooks, payments, production_cycles, otp, upload, discussions
import os
from dotenv import load_dotenv

load_dotenv()

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Uyoga API",
    description="Smart Mushroom Farming Companion API",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure properly in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(users.router, prefix="/api/users", tags=["users"])
app.include_router(otp.router, prefix="/api", tags=["authentication"])
app.include_router(upload.router, prefix="/api", tags=["file-upload"])
app.include_router(crops.router, prefix="/api/crops", tags=["crops"])
app.include_router(experts.router, prefix="/api/experts", tags=["experts"])
app.include_router(handbooks.router, prefix="/api/handbooks", tags=["handbooks"])
app.include_router(payments.router, prefix="/api/payments", tags=["payments"])
app.include_router(production_cycles.router, prefix="/api", tags=["production-cycles"])
app.include_router(discussions.router, prefix="/api", tags=["discussions"])

@app.get("/")
def read_root():
    return {
        "message": "Welcome to Uyoga - Smart Mushroom Farming Companion",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
