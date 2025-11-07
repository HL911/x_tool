from sqlalchemy import Column, BigInteger, String, Integer, Boolean, DateTime, func, Text, UniqueConstraint
from sqlalchemy.dialects.postgresql import JSONB
from app.db.database import Base


class TargetUserFollowers(Base):
    """被关注用户的关注者统计表"""
    __tablename__ = "target_users_followers"
    
    id = Column(BigInteger, primary_key=True, index=True, comment="主键ID")
    target_twitter_id = Column(BigInteger, nullable=False, unique=True, index=True, comment="被关注用户的推特ID")
    target_twitter_name = Column(String(50), nullable=False, index=True, comment="被关注用户的推特用户名")
    target_display_name = Column(String(100), comment="被关注用户的显示名称")
    target_profile_image_url = Column(Text, comment="被关注用户的头像URL")
    followers_data = Column(JSONB, nullable=False, comment="关注此用户的所有监听用户信息（JSON格式，包含关注时间）")
    followers_count = Column(Integer, default=0, index=True, comment="关注此用户的监听用户总数")
    first_followed_at = Column(DateTime(timezone=True), server_default=func.now(), comment="首次被任一监听用户关注的时间")
    last_updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), comment="关注者信息最后更新时间")
    is_hot = Column(Boolean, default=False, index=True, comment="是否标记为热门用户（被多个监听用户关注）")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="记录创建时间")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), comment="记录更新时间")
    
    def __repr__(self):
        return f"<TargetUserFollowers(id={self.id}, target_twitter_name='{self.target_twitter_name}', followers_count={self.followers_count})>"
