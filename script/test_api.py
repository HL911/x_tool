#!/usr/bin/env python3
"""
快速测试API脚本
"""
import httpx
import asyncio


async def test_api():
    """测试API端点"""
    base_url = "http://localhost:8000"
    
    async with httpx.AsyncClient() as client:
        # 测试根路径
        print("📡 测试根路径...")
        response = await client.get(f"{base_url}/")
        print(f"✅ 状态码: {response.status_code}")
        print(f"📄 响应: {response.json()}\n")
        
        # 测试健康检查
        print("🏥 测试健康检查...")
        response = await client.get(f"{base_url}/health")
        print(f"✅ 状态码: {response.status_code}")
        print(f"📄 响应: {response.json()}\n")
        
        # 测试获取监听用户列表
        print("👥 测试获取监听用户列表...")
        response = await client.get(f"{base_url}/api/v1/monitored-users/")
        print(f"✅ 状态码: {response.status_code}")
        print(f"📄 响应: {response.json()}\n")
        
        # 测试添加监听用户
        print("➕ 测试添加监听用户...")
        test_user = {
            "twitter_id": 44196397,
            "twitter_name": "elonmusk",
            "display_name": "Elon Musk",
            "notes": "测试用户"
        }
        response = await client.post(
            f"{base_url}/api/v1/monitored-users/",
            params=test_user
        )
        print(f"✅ 状态码: {response.status_code}")
        print(f"📄 响应: {response.json()}\n")
        
        # 再次获取监听用户列表
        print("👥 再次获取监听用户列表...")
        response = await client.get(f"{base_url}/api/v1/monitored-users/")
        print(f"✅ 状态码: {response.status_code}")
        print(f"📄 响应: {response.json()}\n")


if __name__ == "__main__":
    print("=" * 50)
    print("🚀 开始测试Twitter Bot API")
    print("=" * 50 + "\n")
    
    asyncio.run(test_api())
    
    print("=" * 50)
    print("✅ 测试完成！")
    print("=" * 50)
