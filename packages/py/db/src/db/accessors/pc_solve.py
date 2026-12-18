"""Reads and writes of the students' solve history."""

from sqlmodel import Session, select

from db.models.pc_solve import PCSolve


async def add(session: Session, solve: PCSolve) -> PCSolve:
    session.add(solve)
    await session.commit()
    await session.refresh(solve)
    return solve


async def recent(session: Session, limit: int = 50) -> list[PCSolve]:
    statement = select(PCSolve).order_by(PCSolve.created_at.desc()).limit(limit)
    return list((await session.exec(statement)).all())


async def recent_by_code(session: Session, code: str, limit: int = 50) -> list[PCSolve]:
    statement = (
        select(PCSolve).where(PCSolve.code == code).order_by(PCSolve.created_at.desc()).limit(limit)
    )
    return list((await session.exec(statement)).all())
