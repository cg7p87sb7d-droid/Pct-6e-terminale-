"""Reads and writes of the physique-chimie content base."""

from datetime import datetime, timezone

from sqlmodel import Session, select

from db.models.pc_content import PCContent


async def count(session: Session) -> int:
    return len((await session.exec(select(PCContent.id))).all())


async def list_by_level(session: Session, level: str) -> list[PCContent]:
    statement = select(PCContent).where(PCContent.level == level).order_by(PCContent.chapter, PCContent.kind, PCContent.id)
    return list((await session.exec(statement)).all())


async def get(session: Session, content_id: int) -> PCContent | None:
    return await session.get(PCContent, content_id)


async def add(session: Session, content: PCContent) -> PCContent:
    session.add(content)
    await session.commit()
    await session.refresh(content)
    return content


def now() -> datetime:
    return datetime.now(timezone.utc)
