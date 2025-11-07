#!/usr/bin/env python3
"""
检查导入的数据
"""
import sys
import os

# 添加项目路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.db.database import SessionLocal
from app.models.monitored_users import MonitoredUser


def check_imported_data():
    """检查导入的数据"""
    print("🔍 检查导入的推特账号数据...")
    
    db = SessionLocal()
    
    try:
        # 获取总数
        total_count = db.query(MonitoredUser).count()
        print(f"📊 总用户数: {total_count}")
        
        # 按公司分组统计
        print("\n📈 按公司分组统计:")
        
        companies = {}
        users = db.query(MonitoredUser).all()
        
        for user in users:
            if user.notes:
                # 提取公司名称
                if 'A16Z' in user.notes:
                    company = 'A16Z'
                elif 'Paradigm' in user.notes:
                    company = 'Paradigm'
                elif 'Coinbase' in user.notes:
                    company = 'Coinbase'
                elif 'Pantera' in user.notes:
                    company = 'Pantera'
                elif 'Dragonfly' in user.notes:
                    company = 'Dragonfly'
                elif 'NGC' in user.notes:
                    company = 'NGC'
                elif 'Blockchain Cap' in user.notes:
                    company = 'Blockchain Cap'
                elif 'Multicoin' in user.notes:
                    company = 'Multicoin'
                elif 'Electric' in user.notes:
                    company = 'Electric'
                elif 'Fabric' in user.notes:
                    company = 'Fabric'
                elif 'Variant' in user.notes:
                    company = 'Variant'
                elif 'Spartan' in user.notes:
                    company = 'Spartan'
                elif 'Coinfund' in user.notes:
                    company = 'Coinfund'
                else:
                    company = '其他'
                
                companies[company] = companies.get(company, 0) + 1
        
        # 显示统计
        for company, count in sorted(companies.items(), key=lambda x: x[1], reverse=True):
            print(f"  {company}: {count} 人")
        
        # 显示前10个用户
        print(f"\n👥 前10个用户:")
        top_users = db.query(MonitoredUser).limit(10).all()
        for i, user in enumerate(top_users, 1):
            print(f"  {i}. @{user.twitter_name} - {user.notes}")
        
        # 检查重复的用户名
        print(f"\n🔍 检查重复数据:")
        from sqlalchemy import func
        duplicates = db.query(MonitoredUser.twitter_name).group_by(MonitoredUser.twitter_name).having(func.count(MonitoredUser.twitter_name) > 1).all()
        
        if duplicates:
            print(f"⚠️  发现 {len(duplicates)} 个重复的用户名:")
            for dup in duplicates:
                print(f"  - @{dup[0]}")
        else:
            print("✅ 没有发现重复的用户名")
        
        # 检查活跃用户
        active_count = db.query(MonitoredUser).filter(MonitoredUser.is_active == True).count()
        print(f"\n📊 活跃用户数: {active_count}/{total_count}")
        
    except Exception as e:
        print(f"❌ 查询失败: {e}")
    finally:
        db.close()


if __name__ == "__main__":
    check_imported_data()
