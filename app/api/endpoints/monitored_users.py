from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.db.database import get_db
from app.models.monitored_users import MonitoredUser

router = APIRouter()


@router.get("/", summary="获取所有监听用户")
async def get_monitored_users(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """获取所有监听用户列表"""
    users = db.query(MonitoredUser).offset(skip).limit(limit).all()
    return users


@router.get("/{user_id}", summary="获取单个监听用户")
async def get_monitored_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    """根据ID获取单个监听用户"""
    user = db.query(MonitoredUser).filter(MonitoredUser.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    return user


@router.post("/", summary="添加监听用户")
async def create_monitored_user(
    twitter_id: int,
    twitter_name: str,
    display_name: str = None,
    profile_image_url: str = None,
    notes: str = None,
    db: Session = Depends(get_db)
):
    """添加新的监听用户"""
    # 检查用户是否已存在
    existing_user = db.query(MonitoredUser).filter(
        MonitoredUser.twitter_id == twitter_id
    ).first()
    
    if existing_user:
        raise HTTPException(status_code=400, detail="用户已存在")
    
    # 创建新用户
    new_user = MonitoredUser(
        twitter_id=twitter_id,
        twitter_name=twitter_name,
        display_name=display_name,
        profile_image_url=profile_image_url,
        notes=notes
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user


@router.put("/{user_id}/toggle", summary="切换用户监听状态")
async def toggle_user_status(
    user_id: int,
    db: Session = Depends(get_db)
):
    """切换用户的监听状态"""
    user = db.query(MonitoredUser).filter(MonitoredUser.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    user.is_active = not user.is_active
    db.commit()
    db.refresh(user)
    
    return {"message": f"用户 {user.twitter_name} 监听状态已{'启用' if user.is_active else '禁用'}"}
