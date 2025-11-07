# Twitter Bot API

推特机器人API项目，用于监听推特用户关注变化并构建关注图谱。

## 功能特性

- 🔍 监听推特用户关注列表变化
- 📊 构建关注关系图谱
- 🔥 识别热门用户（被多人关注）
- 📱 实时通知关注变化
- 💾 高效的快照存储机制

## 技术栈

- **后端框架**: FastAPI
- **数据库**: PostgreSQL
- **ORM**: SQLAlchemy
- **数据库迁移**: Alembic
- **缓存**: Redis
- **容器化**: Docker & Docker Compose

## 快速开始

### 1. 克隆项目
```bash
git clone <repository-url>
cd x_tool
```

### 2. 安装依赖
```bash
make install
```

### 3. 启动数据库服务
```bash
make db-up
```

### 4. 执行数据库迁移
```bash
make upgrade
```

### 5. 启动应用
```bash
make run
```

应用将在 http://localhost:8000 启动

## 数据库管理

### 启动数据库
```bash
make db-up
```

### 生成迁移文件
```bash
make migrate msg="描述信息"
```

### 执行迁移
```bash
make upgrade
```

### 回滚迁移
```bash
make downgrade
```

### 重置数据库
```bash
make db-reset
```

## API文档

启动应用后，访问以下地址查看API文档：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 数据库管理界面

访问 http://localhost:8080 使用Adminer管理数据库
- 服务器: postgres
- 用户名: twitter_user
- 密码: twitter_password
- 数据库: twitter_bot

## 项目结构

```
x_tool/
├── app/                    # 应用代码
│   ├── api/               # API路由
│   ├── core/              # 核心配置
│   ├── db/                # 数据库配置
│   ├── models/            # SQLAlchemy模型
│   ├── schemas/           # Pydantic模式
│   ├── services/          # 业务逻辑
│   └── utils/             # 工具函数
├── alembic/               # 数据库迁移
├── docker-compose.yml     # Docker配置
├── requirements.txt       # Python依赖
├── .env                   # 环境变量
└── Makefile              # 便捷命令
```

## 环境变量

复制 `.env` 文件并根据需要修改配置：

```bash
# 数据库配置
DATABASE_URL=postgresql://twitter_user:twitter_password@localhost:5432/twitter_bot

# Redis配置  
REDIS_URL=redis://localhost:6379/0

# Twitter API配置
TWITTER_BEARER_TOKEN=your_token_here
```

## 开发命令

```bash
make help          # 查看所有可用命令
make install       # 安装依赖
make db-up         # 启动数据库
make migrate       # 生成迁移文件
make upgrade       # 执行迁移
make run           # 启动应用
make test          # 运行测试
make format        # 格式化代码
make lint          # 代码检查
```

## 贡献指南

1. Fork 项目
2. 创建功能分支
3. 提交更改
4. 推送到分支
5. 创建 Pull Request

## 许可证

MIT License
