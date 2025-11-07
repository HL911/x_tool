#!/usr/bin/env python3
"""
快速导入脚本 - 将acc.txt中的推特账号导入数据库
"""
import hashlib
import sys
import os

# 添加项目路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from sqlalchemy.exc import IntegrityError
from app.db.database import SessionLocal
from app.models.monitored_users import MonitoredUser


def generate_twitter_id(twitter_name: str) -> int:
    """生成假的Twitter ID"""
    hash_object = hashlib.md5(twitter_name.encode())
    hex_dig = hash_object.hexdigest()
    return int(hex_dig[:8], 16)


def import_accounts():
    """导入账号"""
    print("🚀 开始导入推特账号...")
    
    # 读取文件
    accounts = []
    try:
        with open('acc.txt', 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line or '\t' not in line:
                    continue
                
                parts = line.split('\t')
                if len(parts) >= 2:
                    twitter_name = parts[0].strip()
                    description = parts[1].strip()
                    
                    # 移除@符号
                    if twitter_name.startswith('@'):
                        twitter_name = twitter_name[1:]
                    
                    if twitter_name:
                        accounts.append((twitter_name, description))
    
    except FileNotFoundError:
        print("❌ 找不到acc.txt文件")
        return
    
    print(f"📊 找到 {len(accounts)} 个账号")
    
    # 连接数据库
    db = SessionLocal()
    success = 0
    duplicates = 0
    errors = 0
    
    try:
        for twitter_name, description in accounts:
            try:
                # 检查是否存在
                existing = db.query(MonitoredUser).filter(
                    MonitoredUser.twitter_name == twitter_name
                ).first()
                
                if existing:
                    existing.notes = description
                    duplicates += 1
                    print(f"🔄 更新: @{twitter_name}")
                else:
                    # 创建新用户
                    user = MonitoredUser(
                        twitter_id=generate_twitter_id(twitter_name),
                        twitter_name=twitter_name,
                        display_name=twitter_name,
                        notes=description,
                        is_active=True
                    )
                    db.add(user)
                    success += 1
                    print(f"✅ 新增: @{twitter_name}")
                
            except Exception as e:
                errors += 1
                print(f"❌ 错误: @{twitter_name} - {e}")
        
        # 提交所有更改
        db.commit()
        print(f"\n📊 导入完成:")
        print(f"✅ 新增: {success}")
        print(f"🔄 更新: {duplicates}")
        print(f"❌ 错误: {errors}")
        
        # 显示总数
        total = db.query(MonitoredUser).count()
        print(f"📈 数据库总用户数: {total}")
        
    except Exception as e:
        db.rollback()
        print(f"❌ 数据库操作失败: {e}")
    finally:
        db.close()


if __name__ == "__main__":
    import_accounts()
