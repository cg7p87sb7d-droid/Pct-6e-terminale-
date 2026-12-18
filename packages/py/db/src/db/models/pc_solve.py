"""One problem a student had solved, kept so they find their history."""

from datetime import datetime, timezone

from sqlmodel import Field, SQLModel


class PCSolve(SQLModel, table=True):
    __tablename__ = "pc_solve"

    id: int | None = Field(default=None, primary_key=True)
    source: str  # "image" or "pdf"
    question: str | None = None  # the extracted statement, when the reader got one
    resolution: str
    code: str | None = Field(default=None, index=True)  # the access code that asked
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
