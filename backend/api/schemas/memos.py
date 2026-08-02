from pydantic import BaseModel

from api.domain.memo import Memo


class MemoCreate(BaseModel):
    dir_id: int
    title: str
    content: str | None = None


class MemoUpdate(BaseModel):
    title: str | None = None
    content: str | None = None


class MemoResponse(Memo):
    pass
