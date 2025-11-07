-- 创建数据库初始化脚本
-- 设置时区
SET timezone = 'Asia/Shanghai';

-- 创建扩展
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 创建注释
COMMENT ON DATABASE twitter_bot IS '推特机器人数据库';
