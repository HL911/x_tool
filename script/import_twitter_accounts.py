#!/usr/bin/env python3
"""
批量导入推特账号到数据库
从acc.txt文件读取推特用户名和标签，保存到monitored_users表
"""
import re
import sys
from typing import List, Tuple, Optional
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.db.database import SessionLocal, engine
from app.models.monitored_users import MonitoredUser


def parse_twitter_accounts(file_path: str) -> List[Tuple[str, str]]:
    """
    解析推特账号文件
    
    Args:
        file_path: 文件路径
        
    Returns:
        List[Tuple[str, str]]: [(twitter_name, description), ...]
    """
    accounts = []
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                
                # 跳过空行
                if not line:
                    continue
                
                # 使用制表符分割用户名和描述
                parts = line.split('\t')
                if len(parts) >= 2:
                    twitter_name = parts[0].strip()
                    description = parts[1].strip()
                    
                    # 移除@符号
                    if twitter_name.startswith('@'):
                        twitter_name = twitter_name[1:]
                    
                    # 验证用户名格式（推特用户名规则）
                    if re.match(r'^[A-Za-z0-9_]+$', twitter_name) and len(twitter_name) <= 15:
                        accounts.append((twitter_name, description))
                        print(f"✅ 第{line_num}行: @{twitter_name} - {description}")
                    else:
                        print(f"⚠️  第{line_num}行: 用户名格式无效: {twitter_name}")
                else:
                    print(f"⚠️  第{line_num}行: 格式错误，跳过: {line}")
                    
    except FileNotFoundError:
        print(f"❌ 文件不存在: {file_path}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 读取文件出错: {e}")
        sys.exit(1)
    
    return accounts


def generate_fake_twitter_id(twitter_name: str) -> int:
    """
    生成假的Twitter ID（用于演示）
    实际应用中应该通过Twitter API获取真实ID
    
    Args:
        twitter_name: 推特用户名
        
    Returns:
        int: 生成的假ID
    """
    # 使用用户名的哈希值生成一个假的ID
    import hashlib
    hash_object = hashlib.md5(twitter_name.encode())
    hex_dig = hash_object.hexdigest()
    # 取前8位转换为整数，确保是正数
    fake_id = int(hex_dig[:8], 16)
    return fake_id


def save_to_database(accounts: List[Tuple[str, str]], db: Session) -> Tuple[int, int, int]:
    """
    保存账号到数据库
    
    Args:
        accounts: 账号列表
        db: 数据库会话
        
    Returns:
        Tuple[int, int, int]: (成功数量, 重复数量, 错误数量)
    """
    success_count = 0
    duplicate_count = 0
    error_count = 0
    
    for twitter_name, description in accounts:
        try:
            # 检查是否已存在
            existing_user = db.query(MonitoredUser).filter(
                MonitoredUser.twitter_name == twitter_name
            ).first()
            
            if existing_user:
                print(f"🔄 用户已存在，更新描述: @{twitter_name}")
                existing_user.notes = description
                duplicate_count += 1
            else:
                # 创建新用户
                fake_twitter_id = generate_fake_twitter_id(twitter_name)
                
                new_user = MonitoredUser(
                    twitter_id=fake_twitter_id,
                    twitter_name=twitter_name,
                    display_name=twitter_name,  # 暂时使用用户名作为显示名
                    notes=description,
                    is_active=True
                )
                
                db.add(new_user)
                success_count += 1
                print(f"✅ 新增用户: @{twitter_name} (ID: {fake_twitter_id})")
            
            # 每10个用户提交一次
            if (success_count + duplicate_count) % 10 == 0:
                db.commit()
                
        except IntegrityError as e:
            db.rollback()
            print(f"❌ 数据库约束错误: @{twitter_name} - {e}")
            error_count += 1
        except Exception as e:
            db.rollback()
            print(f"❌ 保存用户出错: @{twitter_name} - {e}")
            error_count += 1
    
    # 最终提交
    try:
        db.commit()
        print("💾 数据已提交到数据库")
    except Exception as e:
        db.rollback()
        print(f"❌ 最终提交失败: {e}")
    
    return success_count, duplicate_count, error_count


def main():
    """主函数"""
    print("=" * 60)
    print("🚀 开始导入推特账号到数据库")
    print("=" * 60)
    
    # 文件路径
    file_path = "acc.txt"
    
    # 解析账号文件
    print(f"📖 读取文件: {file_path}")
    accounts = parse_twitter_accounts(file_path)
    
    if not accounts:
        print("❌ 没有找到有效的账号数据")
        return
    
    print(f"\n📊 解析结果: 共找到 {len(accounts)} 个有效账号")
    
    # 显示前几个账号作为预览
    print("\n👀 账号预览:")
    for i, (name, desc) in enumerate(accounts[:5]):
        print(f"  {i+1}. @{name} - {desc}")
    if len(accounts) > 5:
        print(f"  ... 还有 {len(accounts) - 5} 个账号")
    
    # 确认导入
    confirm = input(f"\n❓ 确认导入这 {len(accounts)} 个账号到数据库吗? (y/N): ").strip().lower()
    if confirm not in ['y', 'yes']:
        print("❌ 用户取消导入")
        return
    
    # 连接数据库
    print("\n🔌 连接数据库...")
    db = SessionLocal()
    
    try:
        # 测试数据库连接
        db.execute("SELECT 1")
        print("✅ 数据库连接成功")
        
        # 保存到数据库
        print("\n💾 开始保存到数据库...")
        success_count, duplicate_count, error_count = save_to_database(accounts, db)
        
        # 显示结果
        print("\n" + "=" * 60)
        print("📊 导入完成统计:")
        print(f"✅ 成功新增: {success_count} 个账号")
        print(f"🔄 更新重复: {duplicate_count} 个账号")
        print(f"❌ 导入失败: {error_count} 个账号")
        print(f"📈 总计处理: {len(accounts)} 个账号")
        print("=" * 60)
        
        # 查询数据库中的总数
        total_users = db.query(MonitoredUser).count()
        print(f"📊 数据库中总用户数: {total_users}")
        
    except Exception as e:
        print(f"❌ 数据库操作失败: {e}")
    finally:
        db.close()
        print("🔌 数据库连接已关闭")


if __name__ == "__main__":
    main()
