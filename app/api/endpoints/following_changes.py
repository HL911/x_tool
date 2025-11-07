from fastapi import APIRouter

router = APIRouter()


@router.get("/", summary="获取关注变化列表")
async def get_following_changes():
    """获取关注变化列表"""
    return {"message": "关注变化功能待实现"}
