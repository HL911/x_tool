from sqlalchemy import Column, BigInteger, String, Integer, Boolean, DateTime, func, ForeignKey, CheckConstraint
from sqlalchemy.orm import relationship
from app.db.database import Base


class FollowingChange(Base):
    """关注变化记录表（用于通知）"""
    __tablename__ = "following_changes"
    
    id = Column(BigInteger, primary_key=True, index=True, comment="主键ID")
    monitored_user_id = Column(BigInteger, ForeignKey("monitored_users.id", ondelete="CASCADE"), nullable=False, index=True, comment="监听用户ID（关联monitored_users表）")
    change_type = Column(String(10), nullable=False, comment="变化类型（follow=新关注，unfollow=取消关注）")
    target_twitter_id = Column(BigInteger, nullable=False, index=True, comment="目标用户的推特官方ID")
    target_twitter_name = Column(String(50), nullable=False, comment="目标用户的推特用户名")
    target_display_name = Column(String(100), comment="目标用户的显示名称（昵称）")
    detected_at = Column(DateTime(timezone=True), server_default=func.now(), index=True, comment="检测到此变化的时间")
    processed = Column(Boolean, default=False, index=True, comment="是否已发送通知处理（true=已处理，false=待处理）")
    processed_at = Column(DateTime(timezone=True), comment="处理通知的具体时间")
    mutual_followers_count = Column(Integer, default=0, comment="共同关注此用户的监听用户数量（发生变化时的快照）")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="记录创建时间")
    
    # 添加检查约束
    __table_args__ = (
        CheckConstraint("change_type IN ('follow', 'unfollow')", name="check_change_type"),
    )
    
    # 关系
    monitored_user = relationship("MonitoredUser", back_populates="following_changes")
    
    def __repr__(self):
        return f"<FollowingChange(id={self.id}, change_type='{self.change_type}', target_twitter_name='{self.target_twitter_name}')>"
