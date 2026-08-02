from pydantic import BaseModel

from api.domain.dir import Dir


class DirCreate(BaseModel):
    dir_name: str
    parent_id: int | None = None


class DirUpdate(BaseModel):
    dir_name: str | None = None
    parent_id: int | None = None


class DirResponse(Dir):
    pass
