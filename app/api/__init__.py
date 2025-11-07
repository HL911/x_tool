from fastapi import APIRouter
from .endpoints import monitored_users, following_snapshots, target_users, following_changes

api_router = APIRouter()

# 包含各个端点路由
api_router.include_router(
    monitored_users.router,
    prefix="/monitored-users",
    tags=["监听用户管理"]
)

api_router.include_router(
    following_snapshots.router,
    prefix="/following-snapshots",
    tags=["关注快照管理"]
)

api_router.include_router(
    target_users.router,
    prefix="/target-users",
    tags=["目标用户管理"]
)

api_router.include_router(
    following_changes.router,
    prefix="/following-changes",
    tags=["关注变化管理"]
)
