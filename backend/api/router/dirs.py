from fastapi import APIRouter

from api.schemas.dirs import DirCreate, DirResponse, DirUpdate

router = APIRouter()


@router.post("/dirs", tags=["dirs"], response_model=DirResponse)
async def create_dir(dir_create: DirCreate):
    """
    ディレクトリの作成。

    親ディレクトリが指定されていない場合は、ルートディレクトリに作成される。
    """

    dir_id = 1  # 仮のIDを生成（実際にはDBに保存してIDを取得する）

    return DirResponse(
        id=dir_id, dir_name=dir_create.dir_name, parent_id=dir_create.parent_id
    )


@router.patch("/dirs/{id}", tags=["dirs"], response_model=DirResponse)
async def update_dir(id: int, dir_update: DirUpdate):
    """
    ディレクトリの更新。
    """
    return DirResponse(
        id=id, dir_name=dir_update.dir_name, parent_id=dir_update.parent_id
    )


@router.delete("/dirs/{id}", tags=["dirs"])
async def delete_dir(id: int):
    """
    ディレクトリの削除。
    """
    return {"message": f"Directory with id {id} deleted successfully!"}
