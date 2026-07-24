from sqlmodel import Field, SQLModel


class MemoTag(SQLModel, table=True):
    __tablename__ = "memo_tags"

    memo_id: int = Field(foreign_key="memos.id", primary_key=True)
    tag_id: int = Field(foreign_key="tags.id", primary_key=True)
