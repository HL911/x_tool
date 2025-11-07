.PHONY: help install dev-install db-up db-down db-reset migrate upgrade downgrade run test clean

help:  ## 显示帮助信息
	@echo "可用命令:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install:  ## 安装依赖
	pip install -r requirements.txt

dev-install:  ## 安装开发依赖
	pip install -r requirements.txt
	pip install black isort flake8 mypy

db-up:  ## 启动数据库服务
	docker-compose up -d postgres redis

db-down:  ## 停止数据库服务
	docker-compose down

db-reset:  ## 重置数据库（删除所有数据）
	docker-compose down -v
	docker-compose up -d postgres redis
	sleep 5
	alembic upgrade head

migrate:  ## 生成新的迁移文件
	alembic revision --autogenerate -m "$(msg)"

upgrade:  ## 执行数据库迁移
	alembic upgrade head

downgrade:  ## 回滚数据库迁移
	alembic downgrade -1

run:  ## 启动FastAPI应用
	uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

run-prod:  ## 生产环境启动
	uvicorn app.main:app --host 0.0.0.0 --port 8000

test:  ## 运行测试
	pytest

clean:  ## 清理缓存文件
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +

format:  ## 格式化代码
	black app/
	isort app/

lint:  ## 代码检查
	flake8 app/
	mypy app/
