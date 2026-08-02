from typing import TYPE_CHECKING

from sqlmodel import Field, Relationship, SQLModel

from api.models.memo_tag import MemoTag

if TYPE_CHECKING:
    from api.models.dir import Dir
    from api.models.tag import Tag


class Memo(SQLModel, table=True):
    __tablename__ = "memos"

    id: int | None = Field(default=None, primary_key=True)
    dir_id: int = Field(foreign_key="dirs.id")
    title: str
    content: str | None = None

    dir: "Dir" = Relationship(back_populates="memos")
    tags: list["Tag"] = Relationship(back_populates="memos", link_model=MemoTag)
