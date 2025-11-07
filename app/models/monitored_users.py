from sqlalchemy import Column, BigInteger, String, Boolean, Text, DateTime, func
from sqlalchemy.orm import relationship
from app.db.database import Base


class MonitoredUser(Base):
    """监听的推特用户表"""
    __tablename__ = "monitored_users"
    
    id = Column(BigInteger, primary_key=True, index=True, comment="主键ID")
    twitter_id = Column(BigInteger, unique=True, nullable=False, index=True, comment="推特用户ID（推特官方唯一标识）")
    twitter_name = Column(String(50), nullable=False, index=True, comment="推特用户名（@后面的用户名）")
    display_name = Column(String(100), comment="推特显示名称（用户昵称）")
    profile_image_url = Column(Text, comment="用户头像URL地址")
    is_active = Column(Boolean, default=True, index=True, comment="是否启用监听（true=启用，false=暂停）")
    added_at = Column(DateTime(timezone=True), server_default=func.now(), comment="添加到监听列表的时间")
    last_check_at = Column(DateTime(timezone=True), comment="最后一次检查关注列表的时间")
    notes = Column(Text, comment="备注信息")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="记录创建时间")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), comment="记录最后更新时间")
    
    # 关系
    following_snapshots = relationship("FollowingSnapshot", back_populates="monitored_user", cascade="all, delete-orphan")
    following_changes = relationship("FollowingChange", back_populates="monitored_user", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<MonitoredUser(id={self.id}, twitter_name='{self.twitter_name}', is_active={self.is_active})>"
