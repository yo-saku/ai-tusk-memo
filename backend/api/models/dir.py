from typing import TYPE_CHECKING

from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from api.models.memo import Memo


class Dir(SQLModel, table=True):
    __tablename__ = "dirs"

    id: int | None = Field(default=None, primary_key=True)
    parent_id: int | None = Field(default=None, foreign_key="dirs.id")
    dir_name: str | None = None

    memos: list["Memo"] = Relationship(back_populates="dir")
