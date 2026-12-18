"""An access code sold to a student: dormant until activated, then valid for its duration."""

from datetime import datetime, timezone

from sqlmodel import Field, SQLModel


class PCAccessCode(SQLModel, table=True):
    __tablename__ = "pc_access_code"

    id: int | None = Field(default=None, primary_key=True)
    code: str = Field(unique=True, index=True)
    label: str = ""
    duration_days: int = 30
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    activated_at: datetime | None = None
    expires_at: datetime | None = None
    revoked: bool = False
