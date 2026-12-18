from db import get_session_maker
from db.accessors import pc_access_code, pc_content, pc_solve
from db.models.pc_access_code import PCAccessCode
from db.models.pc_content import LEVELS, PCContent
from fastapi import APIRouter, Depends, HTTPException, Query, status
from pydantic import BaseModel

from api.routers.api.v1._access import require_admin

router = APIRouter(dependencies=[Depends(require_admin)])


class CodeReply(BaseModel):
    code: str
    label: str
    duration_days: int
    activated_at: str | None
    expires_at: str | None
    revoked: bool


class GenerateCodes(BaseModel):
    count: int = 1
    days: int = 30
    label: str = ""


class NewContent(BaseModel):
    level: str
    chapter: str
    kind: str  # "fiche" or "exercise"
    title: str
    body: str
    answer: str | None = None


class StatsReply(BaseModel):
    content_count: int
    codes_total: int
    codes_active: int
    solves_total: int


def _code_reply(access_code: PCAccessCode) -> CodeReply:
    return CodeReply(
        code=access_code.code,
        label=access_code.label,
        duration_days=access_code.duration_days,
        activated_at=access_code.activated_at.isoformat() if access_code.activated_at else None,
        expires_at=access_code.expires_at.isoformat() if access_code.expires_at else None,
        revoked=access_code.revoked,
    )


@router.post("/codes", operation_id="create_access_codes", summary="Generate access codes to sell")
async def generate(body: GenerateCodes) -> list[CodeReply]:
    if not 1 <= body.count <= 50:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="Générez entre 1 et 50 codes.")
    if not 1 <= body.days <= 365:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="La durée va de 1 à 365 jours.")
    async with get_session_maker()() as session:
        created = [
            await pc_access_code.add(session, PCAccessCode(code=pc_access_code.generate(), label=body.label, duration_days=body.days))
            for _ in range(body.count)
        ]
    return [_code_reply(access_code) for access_code in created]


@router.get("/codes", operation_id="list_access_codes", summary="Every access code, sold or not")
async def codes() -> list[CodeReply]:
    async with get_session_maker()() as session:
        found = await pc_access_code.list_all(session)
    return [_code_reply(access_code) for access_code in found]


@router.post("/codes/revoke/{code}", operation_id="revoke_access_code", summary="Withdraw an access code")
async def revoke(code: str) -> CodeReply:
    async with get_session_maker()() as session:
        access_code = await pc_access_code.by_code(session, code)
        if access_code is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Code introuvable.")
        access_code.revoked = True
        await session.commit()
    return _code_reply(access_code)


@router.post("/content", operation_id="add_content", summary="Add a fiche or an exercise to the base")
async def add_content(body: NewContent) -> CodeReply | dict[str, str]:
    if body.level not in LEVELS:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=f"Niveau inconnu : {body.level}")
    if body.kind not in ("fiche", "exercise"):
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="Le type est « fiche » ou « exercise ».")
    if body.kind == "exercise" and not (body.answer or "").strip():
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="Un exercice doit avoir sa correction.")
    content = PCContent(level=body.level, chapter=body.chapter, kind=body.kind, title=body.title, body=body.body, answer=body.answer)
    async with get_session_maker()() as session:
        added = await pc_content.add(session, content)
    return {"id": str(added.id or 0), "status": "added"}


@router.get("/stats", operation_id="usage_stats", summary="Usage: content, codes, solves")
async def stats() -> StatsReply:
    async with get_session_maker()() as session:
        content_count = await pc_content.count(session)
        codes_list = await pc_access_code.list_all(session)
        solves = await pc_solve.recent(session, limit=10000)
    return StatsReply(
        content_count=content_count,
        codes_total=len(codes_list),
        codes_active=sum(1 for access_code in codes_list if not access_code.revoked),
        solves_total=len(solves),
    )
