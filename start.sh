#!/bin/bash

echo "🚀 启动推特机器人项目..."

# 检查Docker是否运行
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker未运行，请先启动Docker"
    exit 1
fi

# 启动数据库服务
echo "📦 启动数据库服务..."
docker-compose up -d postgres redis

# 等待PostgreSQL启动
echo "⏳ 等待PostgreSQL启动..."
sleep 10

# 检查数据库连接
until docker-compose exec -T postgres pg_isready -U twitter_user > /dev/null 2>&1; do
    echo "等待PostgreSQL连接..."
    sleep 2
done

echo "✅ 数据库已就绪"

# 执行数据库迁移
echo "🔄 执行数据库迁移..."
alembic upgrade head

if [ $? -eq 0 ]; then
    echo "✅ 数据库迁移完成"
else
    echo "❌ 数据库迁移失败"
    exit 1
fi

# 启动FastAPI应用
echo "🌐 启动FastAPI应用..."
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
