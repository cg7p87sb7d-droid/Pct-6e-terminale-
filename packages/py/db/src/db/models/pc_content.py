"""One course fiche or one corrected exercise of the physique-chimie base, per level."""

from datetime import datetime, timezone

from sqlmodel import Field, SQLModel

LEVELS = ("6e", "5e", "4e", "3e", "2nde", "1ere", "tle")


class PCContent(SQLModel, table=True):
    __tablename__ = "pc_content"

    id: int | None = Field(default=None, primary_key=True)
    level: str = Field(index=True)
    chapter: str
    kind: str = Field(index=True)  # "fiche" or "exercise"
    title: str
    body: str
    answer: str | None = None  # the correction of an exercise
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
