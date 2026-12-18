from db import get_session_maker
from db.accessors import pc_content
from db.models.pc_content import LEVELS, PCContent
from fastapi import APIRouter, Depends, HTTPException, Query, status
from pydantic import BaseModel

from api.routers.api.v1._access import require_access

router = APIRouter(dependencies=[Depends(require_access)])


class ContentItem(BaseModel):
    id: int
    level: str
    chapter: str
    kind: str
    title: str
    body: str
    answer: str | None


class LevelReply(BaseModel):
    level: str
    items: list[ContentItem]


def _item(content: PCContent) -> ContentItem:
    return ContentItem(
        id=content.id or 0,
        level=content.level,
        chapter=content.chapter,
        kind=content.kind,
        title=content.title,
        body=content.body,
        answer=content.answer,
    )


@router.get("/levels", operation_id="list_levels", summary="The levels of the base")
async def levels() -> list[str]:
    return list(LEVELS)


@router.get("", operation_id="list_content", summary="The fiches and exercises of one level")
async def content_of_level(level: str = Query(alias="level")) -> LevelReply:
    if level not in LEVELS:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Niveau inconnu : {level}")
    async with get_session_maker()() as session:
        items = await pc_content.list_by_level(session, level)
    return LevelReply(level=level, items=[_item(content) for content in items])
