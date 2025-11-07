from fastapi import APIRouter

router = APIRouter()


@router.get("/", summary="获取目标用户列表")
async def get_target_users():
    """获取目标用户列表"""
    return {"message": "目标用户功能待实现"}
