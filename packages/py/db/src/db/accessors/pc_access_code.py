"""Reads and writes of the access codes sold to students."""

import secrets
from datetime import datetime, timedelta, timezone

from sqlmodel import Session, select

from db.models.pc_access_code import PCAccessCode


async def by_code(session: Session, code: str) -> PCAccessCode | None:
    statement = select(PCAccessCode).where(PCAccessCode.code == code)
    return (await session.exec(statement)).first()


async def add(session: Session, access_code: PCAccessCode) -> PCAccessCode:
    session.add(access_code)
    await session.commit()
    await session.refresh(access_code)
    return access_code


async def list_all(session: Session) -> list[PCAccessCode]:
    statement = select(PCAccessCode).order_by(PCAccessCode.created_at.desc())
    return list((await session.exec(statement)).all())


def is_usable(access_code: PCAccessCode) -> bool:
    """Whether the code opens the app now: not revoked, and not expired once activated."""
    if access_code.revoked:
        return False
    if access_code.expires_at is None:
        return True
    return access_code.expires_at > datetime.now(timezone.utc)


def activate(access_code: PCAccessCode) -> PCAccessCode:
    """Set the activation and expiry of a dormant code; an activated one is left as it is."""
    if access_code.activated_at is not None:
        return access_code
    access_code.activated_at = datetime.now(timezone.utc)
    access_code.expires_at = access_code.activated_at + timedelta(days=access_code.duration_days)
    return access_code


def generate() -> str:
    """A readable code, drawn at random so it cannot be guessed."""
    alphabet = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"  # no I, L, O, 0, 1: they read alike
    body = "".join(secrets.choice(alphabet) for _ in range(8))
    return f"PCT-{body[:4]}-{body[4:]}"
