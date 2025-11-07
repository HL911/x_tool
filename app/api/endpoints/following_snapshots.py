from fastapi import APIRouter

router = APIRouter()


@router.get("/", summary="获取关注快照列表")
async def get_following_snapshots():
    """获取关注快照列表"""
    return {"message": "关注快照功能待实现"}
