from fastapi import APIRouter

router = APIRouter()


@router.get("/memos", tags=["memos"])
async def get_memos():
    """
    全てのmemoの取得

    """

    return {"memos": ["Memo 1", "Memo 2", "Memo 3"]}


@router.get("/memos/{id}", tags=["memos"])
async def get_memo(id: int):
    """
    特定のmemoの取得

    """

    return {"memos": ["Memo 1", "Memo 2", "Memo 3"]}


@router.post("/memos", tags=["memos"])
async def create_memo(memo: str):
    """
    memoの作成
    """

    return {"message": f"Memo '{memo}' created successfully!"}


@router.patch("/memos/{id}", tags=["memos"])
async def update_memo(id: int, memo: str):
    """
    memoの更新
    """
    return {"message": f"Memo with id {id} updated to '{memo}' successfully!"}


@router.delete("/memos/{id}", tags=["memos"])
async def delete_memo(id: int):
    """
    memoの削除
    """
    return {"message": f"Memo with id {id} deleted successfully!"}
