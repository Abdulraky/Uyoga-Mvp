from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from database import get_db
from models.models import DiscussionTopic, DiscussionPost, User, UserRole
from schemas.schemas import (
    DiscussionTopicCreate, DiscussionTopicResponse,
    DiscussionPostCreate, DiscussionPostResponse,
    DiscussionTopicDetailResponse
)
from typing import List
from datetime import datetime

router = APIRouter(prefix="/discussions", tags=["discussions"])

# Categories
CATEGORIES = [
    "disease_management",
    "market_access",
    "soil_substrate",
    "pest_control",
    "equipment",
    "production_tips",
    "supply_chain"
]

# ==================== TOPICS ENDPOINTS ====================

@router.get("/topics", response_model=List[DiscussionTopicResponse])
def get_topics(
    db: Session = Depends(get_db),
    category: str = Query(None),
    approved_only: bool = Query(True),
    skip: int = Query(0),
    limit: int = Query(10)
):
    """Get all discussion topics with optional filtering"""
    query = db.query(DiscussionTopic)
    
    if approved_only:
        query = query.filter(DiscussionTopic.is_approved == True)
    
    if category and category in CATEGORIES:
        query = query.filter(DiscussionTopic.category == category)
    
    topics = query.order_by(
        DiscussionTopic.is_pinned.desc(),
        DiscussionTopic.created_at.desc()
    ).offset(skip).limit(limit).all()
    
    return topics

@router.get("/topics/{topic_id}", response_model=DiscussionTopicDetailResponse)
def get_topic_detail(topic_id: int, db: Session = Depends(get_db)):
    """Get a specific topic with all its posts"""
    topic = db.query(DiscussionTopic).filter(DiscussionTopic.id == topic_id).first()
    
    if not topic:
        raise HTTPException(status_code=404, detail="Topic not found")
    
    # Increment views
    topic.views_count += 1
    db.commit()
    
    return topic

@router.post("/topics", response_model=DiscussionTopicResponse)
def create_topic(
    topic: DiscussionTopicCreate,
    farmer_id: int = Query(...),
    db: Session = Depends(get_db)
):
    """Create a new discussion topic (requires moderation)"""
    
    # Verify user exists
    user = db.query(User).filter(User.id == farmer_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Validate category
    if topic.category not in CATEGORIES:
        raise HTTPException(status_code=400, detail=f"Invalid category. Must be one of: {CATEGORIES}")
    
    db_topic = DiscussionTopic(
        title=topic.title,
        description=topic.description,
        category=topic.category,
        farmer_id=farmer_id,
        is_approved=False  # Requires admin approval
    )
    
    db.add(db_topic)
    db.commit()
    db.refresh(db_topic)
    
    return db_topic

@router.put("/topics/{topic_id}/approve")
def approve_topic(
    topic_id: int,
    admin_id: int = Query(...),
    rejection_reason: str = Query(None),
    db: Session = Depends(get_db)
):
    """Admin endpoint to approve or reject a topic"""
    
    # Verify admin
    admin = db.query(User).filter(User.id == admin_id).first()
    if not admin or admin.role != UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="Only admins can approve topics")
    
    topic = db.query(DiscussionTopic).filter(DiscussionTopic.id == topic_id).first()
    if not topic:
        raise HTTPException(status_code=404, detail="Topic not found")
    
    if rejection_reason:
        topic.is_approved = False
        topic.rejection_reason = rejection_reason
    else:
        topic.is_approved = True
    
    topic.moderated_by = admin_id
    topic.moderated_at = datetime.utcnow()
    
    db.commit()
    db.refresh(topic)
    
    return {"message": "Topic updated", "topic": topic}

@router.put("/topics/{topic_id}/pin")
def pin_topic(
    topic_id: int,
    admin_id: int = Query(...),
    db: Session = Depends(get_db)
):
    """Admin endpoint to pin/unpin a topic"""
    
    admin = db.query(User).filter(User.id == admin_id).first()
    if not admin or admin.role != UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="Only admins can pin topics")
    
    topic = db.query(DiscussionTopic).filter(DiscussionTopic.id == topic_id).first()
    if not topic:
        raise HTTPException(status_code=404, detail="Topic not found")
    
    topic.is_pinned = not topic.is_pinned
    db.commit()
    db.refresh(topic)
    
    return {"message": "Topic pinned status updated", "is_pinned": topic.is_pinned}

# ==================== POSTS ENDPOINTS ====================

@router.get("/topics/{topic_id}/posts", response_model=List[DiscussionPostResponse])
def get_topic_posts(
    topic_id: int,
    db: Session = Depends(get_db),
    approved_only: bool = Query(True),
    skip: int = Query(0),
    limit: int = Query(20)
):
    """Get all posts for a topic"""
    
    topic = db.query(DiscussionTopic).filter(DiscussionTopic.id == topic_id).first()
    if not topic:
        raise HTTPException(status_code=404, detail="Topic not found")
    
    query = db.query(DiscussionPost).filter(DiscussionPost.topic_id == topic_id)
    
    if approved_only:
        query = query.filter(DiscussionPost.is_approved == True)
    
    posts = query.order_by(
        DiscussionPost.is_marked_helpful.desc(),
        DiscussionPost.created_at.asc()
    ).offset(skip).limit(limit).all()
    
    return posts

@router.post("/topics/{topic_id}/posts", response_model=DiscussionPostResponse)
def create_post(
    topic_id: int,
    post: DiscussionPostCreate,
    farmer_id: int = Query(...),
    db: Session = Depends(get_db)
):
    """Create a new post/reply in a topic (requires moderation)"""
    
    topic = db.query(DiscussionTopic).filter(DiscussionTopic.id == topic_id).first()
    if not topic:
        raise HTTPException(status_code=404, detail="Topic not found")
    
    user = db.query(User).filter(User.id == farmer_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    db_post = DiscussionPost(
        topic_id=topic_id,
        farmer_id=farmer_id,
        content=post.content,
        is_approved=False  # Requires admin approval
    )
    
    db.add(db_post)
    topic.replies_count += 1
    db.commit()
    db.refresh(db_post)
    
    return db_post

@router.put("/posts/{post_id}/approve")
def approve_post(
    post_id: int,
    admin_id: int = Query(...),
    rejection_reason: str = Query(None),
    db: Session = Depends(get_db)
):
    """Admin endpoint to approve or reject a post"""
    
    admin = db.query(User).filter(User.id == admin_id).first()
    if not admin or admin.role != UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="Only admins can approve posts")
    
    post = db.query(DiscussionPost).filter(DiscussionPost.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    if rejection_reason:
        post.is_approved = False
        post.rejection_reason = rejection_reason
    else:
        post.is_approved = True
    
    post.moderated_by = admin_id
    post.moderated_at = datetime.utcnow()
    
    db.commit()
    db.refresh(post)
    
    return {"message": "Post updated", "post": post}

@router.put("/posts/{post_id}/mark-helpful")
def mark_post_helpful(
    post_id: int,
    admin_id: int = Query(...),
    db: Session = Depends(get_db)
):
    """Admin endpoint to mark a post as helpful"""
    
    admin = db.query(User).filter(User.id == admin_id).first()
    if not admin or admin.role != UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="Only admins can mark posts as helpful")
    
    post = db.query(DiscussionPost).filter(DiscussionPost.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    post.is_marked_helpful = not post.is_marked_helpful
    db.commit()
    db.refresh(post)
    
    return {"message": "Post helpful status updated", "is_marked_helpful": post.is_marked_helpful}

@router.delete("/posts/{post_id}")
def delete_post(
    post_id: int,
    admin_id: int = Query(...),
    db: Session = Depends(get_db)
):
    """Admin endpoint to delete a post"""
    
    admin = db.query(User).filter(User.id == admin_id).first()
    if not admin or admin.role != UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="Only admins can delete posts")
    
    post = db.query(DiscussionPost).filter(DiscussionPost.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    topic = post.topic
    topic.replies_count -= 1
    
    db.delete(post)
    db.commit()
    
    return {"message": "Post deleted"}

# ==================== ADMIN ENDPOINTS ====================

@router.get("/admin/pending-topics")
def get_pending_topics(
    admin_id: int = Query(...),
    db: Session = Depends(get_db)
):
    """Get all topics pending admin review"""
    
    admin = db.query(User).filter(User.id == admin_id).first()
    if not admin or admin.role != UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="Only admins can access this endpoint")
    
    topics = db.query(DiscussionTopic).filter(
        DiscussionTopic.is_approved == False
    ).order_by(DiscussionTopic.created_at.asc()).all()
    
    return topics

@router.get("/admin/pending-posts")
def get_pending_posts(
    admin_id: int = Query(...),
    db: Session = Depends(get_db)
):
    """Get all posts pending admin review"""
    
    admin = db.query(User).filter(User.id == admin_id).first()
    if not admin or admin.role != UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="Only admins can access this endpoint")
    
    posts = db.query(DiscussionPost).filter(
        DiscussionPost.is_approved == False
    ).order_by(DiscussionPost.created_at.asc()).all()
    
    return posts

@router.get("/admin/moderation-stats")
def get_moderation_stats(
    admin_id: int = Query(...),
    db: Session = Depends(get_db)
):
    """Get moderation statistics"""
    
    admin = db.query(User).filter(User.id == admin_id).first()
    if not admin or admin.role != UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="Only admins can access this endpoint")
    
    total_topics = db.query(DiscussionTopic).count()
    approved_topics = db.query(DiscussionTopic).filter(DiscussionTopic.is_approved == True).count()
    pending_topics = db.query(DiscussionTopic).filter(DiscussionTopic.is_approved == False).count()
    
    total_posts = db.query(DiscussionPost).count()
    approved_posts = db.query(DiscussionPost).filter(DiscussionPost.is_approved == True).count()
    pending_posts = db.query(DiscussionPost).filter(DiscussionPost.is_approved == False).count()
    
    return {
        "topics": {
            "total": total_topics,
            "approved": approved_topics,
            "pending": pending_topics
        },
        "posts": {
            "total": total_posts,
            "approved": approved_posts,
            "pending": pending_posts
        }
    }
