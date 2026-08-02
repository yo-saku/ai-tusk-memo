from pydantic import BaseModel


class Memo(BaseModel):
    id: int
    dir_id: int
    title: str
    content: str | None = None
