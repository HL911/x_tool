from sqlalchemy import Column, BigInteger, Integer, Boolean, DateTime, func, ForeignKey, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship
from app.db.database import Base


class FollowingSnapshot(Base):
    """关注列表快照存储表"""
    __tablename__ = "following_snapshots"
    
    id = Column(BigInteger, primary_key=True, index=True, comment="主键ID")
    monitored_user_id = Column(BigInteger, ForeignKey("monitored_users.id", ondelete="CASCADE"), nullable=False, index=True, comment="监听用户ID（关联monitored_users表）")
    following_list = Column(JSONB, nullable=False, comment="该监听用户关注的所有用户信息（JSONB格式）")
    following_count = Column(Integer, default=0, comment="该监听用户关注的用户总数")
    snapshot_at = Column(DateTime(timezone=True), server_default=func.now(), index=True, comment="快照拍摄时间")
    has_changes = Column(Boolean, default=False, index=True, comment="相比上一次快照是否有变化")
    api_response_time = Column(Integer, comment="Twitter API响应耗时（毫秒）")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="记录创建时间")
    
    # 关系
    monitored_user = relationship("MonitoredUser", back_populates="following_snapshots")
    
    def __repr__(self):
        return f"<FollowingSnapshot(id={self.id}, monitored_user_id={self.monitored_user_id}, following_count={self.following_count})>"
