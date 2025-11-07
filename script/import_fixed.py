#!/usr/bin/env python3
"""
修复版导入脚本 - 逐个处理避免冲突
"""
import hashlib
import sys
import os
import random

# 添加项目路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from sqlalchemy.exc import IntegrityError
from app.db.database import SessionLocal
from app.models.monitored_users import MonitoredUser


def generate_unique_twitter_id(twitter_name: str, db) -> int:
    """生成唯一的Twitter ID"""
    base_id = int(hashlib.md5(twitter_name.encode()).hexdigest()[:8], 16)
    
    # 检查是否已存在，如果存在则加随机数
    attempt = 0
    while True:
        test_id = base_id + attempt
        existing = db.query(MonitoredUser).filter(MonitoredUser.twitter_id == test_id).first()
        if not existing:
            return test_id
        attempt += random.randint(1, 1000)
        if attempt > 10000:  # 防止无限循环
            return base_id + random.randint(10000, 99999)


def import_accounts_safe():
    """安全导入账号 - 逐个处理"""
    print("🚀 开始安全导入推特账号...")
    
    # 读取文件
    accounts = []
    try:
        with open('acc.txt', 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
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
        for i, (twitter_name, description) in enumerate(accounts, 1):
            try:
                # 检查用户名是否存在
                existing = db.query(MonitoredUser).filter(
                    MonitoredUser.twitter_name == twitter_name
                ).first()
                
                if existing:
                    # 更新现有用户的描述
                    existing.notes = description
                    db.commit()
                    duplicates += 1
                    print(f"🔄 [{i}/{len(accounts)}] 更新: @{twitter_name}")
                else:
                    # 生成唯一ID并创建新用户
                    unique_id = generate_unique_twitter_id(twitter_name, db)
                    
                    user = MonitoredUser(
                        twitter_id=unique_id,
                        twitter_name=twitter_name,
                        display_name=twitter_name,
                        notes=description,
                        is_active=True
                    )
                    
                    db.add(user)
                    db.commit()
                    success += 1
                    print(f"✅ [{i}/{len(accounts)}] 新增: @{twitter_name} (ID: {unique_id})")
                
            except IntegrityError as e:
                db.rollback()
                errors += 1
                print(f"❌ [{i}/{len(accounts)}] 约束错误: @{twitter_name} - {e}")
            except Exception as e:
                db.rollback()
                errors += 1
                print(f"❌ [{i}/{len(accounts)}] 其他错误: @{twitter_name} - {e}")
        
        print(f"\n📊 导入完成:")
        print(f"✅ 新增: {success}")
        print(f"🔄 更新: {duplicates}")
        print(f"❌ 错误: {errors}")
        
        # 显示总数
        total = db.query(MonitoredUser).count()
        print(f"📈 数据库总用户数: {total}")
        
    except Exception as e:
        print(f"❌ 数据库连接失败: {e}")
    finally:
        db.close()


if __name__ == "__main__":
    import_accounts_safe()
