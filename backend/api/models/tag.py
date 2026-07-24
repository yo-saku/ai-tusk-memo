from typing import TYPE_CHECKING

from sqlmodel import Field, Relationship, SQLModel

from api.models.memo_tag import MemoTag

if TYPE_CHECKING:
    from api.models.memo import Memo


class Tag(SQLModel, table=True):
    __tablename__ = "tags"

    id: int | None = Field(default=None, primary_key=True)
    tag_name: str | None = None

    memos: list["Memo"] = Relationship(back_populates="tags", link_model=MemoTag)
