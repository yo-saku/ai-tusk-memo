from __future__ import annotations

from pydantic import BaseModel


class Dir(BaseModel):
    id: int
    dir_name: str
    parent_id: int | None = None
