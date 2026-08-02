from fastapi import APIRouter

from api.schemas.memos import MemoCreate, MemoResponse, MemoUpdate

router = APIRouter()


@router.get("/memos", tags=["memos"], response_model=list[MemoResponse])
async def get_memos():
    """
    全てのmemoの取得

    """

    return [
        MemoResponse(id=1, dir_id=1, title="Memo 1", content=None),
        MemoResponse(id=2, dir_id=1, title="Memo 2", content=None),
        MemoResponse(id=3, dir_id=1, title="Memo 3", content=None),
    ]


@router.get("/memos/{id}", tags=["memos"], response_model=MemoResponse)
async def get_memo(id: int):
    """
    特定のmemoの取得

    """

    return MemoResponse(id=id, dir_id=1, title=f"Memo {id}", content=None)


@router.post("/memos", tags=["memos"], response_model=MemoResponse)
async def create_memo(memo_create: MemoCreate):
    """
    memoの作成
    """

    memo_id = 1  # 仮のIDを生成（実際にはDBに保存してIDを取得する）

    return MemoResponse(
        id=memo_id,
        dir_id=memo_create.dir_id,
        title=memo_create.title,
        content=memo_create.content,
    )


@router.patch("/memos/{id}", tags=["memos"], response_model=MemoResponse)
async def update_memo(id: int, memo_update: MemoUpdate):
    """
    memoの更新
    """

    return MemoResponse(
        id=id,
        dir_id=1,
        title=memo_update.title,
        content=memo_update.content,
    )


@router.delete("/memos/{id}", tags=["memos"])
async def delete_memo(id: int):
    """
    memoの削除
    """
    return {"message": f"Memo with id {id} deleted successfully!"}
