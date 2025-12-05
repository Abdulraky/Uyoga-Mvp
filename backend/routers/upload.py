from fastapi import APIRouter, UploadFile, File, HTTPException, status, Depends
from sqlalchemy.orm import Session
from database import get_db
import os
import shutil
from pathlib import Path
from datetime import datetime
import uuid

router = APIRouter()

# Upload configuration
UPLOAD_DIR = Path("/Users/abduliraki/Uyoga/frontend/public/images/uploads")
ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB

# Create upload directory if it doesn't exist
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

@router.post("/upload")
async def upload_image(file: UploadFile = File(...), db: Session = Depends(get_db)):
    """
    Upload an image file
    
    - Validates file type (jpg, png, webp)
    - Validates file size (max 5MB)
    - Stores in /frontend/public/images/uploads/
    - Returns URL path for use in frontend
    """
    
    try:
        # Validate file name and extension
        if not file.filename:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No file name provided"
            )
        
        file_ext = Path(file.filename).suffix.lower()
        if file_ext not in ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid file type. Allowed: {', '.join(ALLOWED_EXTENSIONS)}"
            )
        
        # Read file and validate size
        contents = await file.read()
        if len(contents) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                detail=f"File too large. Maximum size is {MAX_FILE_SIZE / 1024 / 1024:.1f}MB"
            )
        
        # Generate unique filename
        timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        unique_id = str(uuid.uuid4())[:8]
        filename = f"{timestamp}_{unique_id}{file_ext}"
        filepath = UPLOAD_DIR / filename
        
        # Save file
        with open(filepath, "wb") as f:
            f.write(contents)
        
        # Return relative URL path
        url_path = f"/images/uploads/{filename}"
        
        return {
            "message": "Image uploaded successfully",
            "filename": filename,
            "url": url_path,
            "size": len(contents),
            "content_type": file.content_type
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Upload failed: {str(e)}"
        )

@router.delete("/upload/{filename}")
async def delete_image(filename: str):
    """
    Delete an uploaded image file
    
    - Validates filename to prevent path traversal
    - Removes file from storage
    """
    
    try:
        # Validate filename (prevent path traversal)
        if ".." in filename or "/" in filename or "\\" in filename:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid filename"
            )
        
        filepath = UPLOAD_DIR / filename
        
        # Check if file exists
        if not filepath.exists():
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="File not found"
            )
        
        # Delete file
        filepath.unlink()
        
        return {
            "message": "Image deleted successfully",
            "filename": filename
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Delete failed: {str(e)}"
        )

@router.get("/uploads")
async def list_uploads():
    """
    List all uploaded images
    
    - Returns list of uploaded files with URLs
    """
    
    try:
        files = []
        if UPLOAD_DIR.exists():
            for file in UPLOAD_DIR.iterdir():
                if file.is_file() and file.suffix.lower() in ALLOWED_EXTENSIONS:
                    files.append({
                        "filename": file.name,
                        "url": f"/images/uploads/{file.name}",
                        "size": file.stat().st_size,
                        "modified": file.stat().st_mtime
                    })
        
        return {
            "count": len(files),
            "files": sorted(files, key=lambda x: x["modified"], reverse=True)
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to list files: {str(e)}"
        )
