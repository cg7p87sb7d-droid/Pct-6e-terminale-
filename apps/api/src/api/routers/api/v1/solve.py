from typing import Annotated

from typing import Annotated

from db import get_session_maker
from db.accessors import pc_solve
from db.models.pc_solve import PCSolve
from fastapi import APIRouter, Depends, HTTPException, UploadFile, status
from pydantic import BaseModel

from api.pc import solver
from api.routers.api.v1._access import require_access
from utils.mistral import mistral_client

router = APIRouter()

MAX_BYTES = 15 * 1024 * 1024
IMAGE_TYPES = ("image/jpeg", "image/png", "image/webp")


class SolveReply(BaseModel):
    source: str
    resolution: str


class HistoryReply(BaseModel):
    id: int
    source: str
    resolution: str
    created_at: str


@router.get("/history", operation_id="solve_history", summary="The student's recent solves")
async def history(code: Annotated[str, Depends(require_access)]) -> list[HistoryReply]:
    async with get_session_maker()() as session:
        found = await pc_solve.recent_by_code(session, code)
    return [
        HistoryReply(
            id=solve.id or 0,
            source=solve.source,
            resolution=solve.resolution,
            created_at=solve.created_at.isoformat(),
        )
        for solve in found
    ]


@router.post("/image", operation_id="solve_image", summary="Solve a photographed exercise")
async def solve_image(
    image: UploadFile,
    code: Annotated[str, Depends(require_access)],
) -> SolveReply:
    content = await image.read()
    if not content:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="L'image est vide : réessayez.")
    if len(content) > MAX_BYTES:
        raise HTTPException(status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE, detail="Image trop lourde (15 Mo maximum).")
    if (image.content_type or "") not in IMAGE_TYPES:
        raise HTTPException(status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE, detail="Format d'image non reconnu : utilisez JPEG, PNG ou WebP.")
    client = mistral_client()
    try:
        resolution = await solver.solve_image(client, content, image.content_type or "image/jpeg")
    except Exception as error:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="La résolution a échoué : vérifiez la connexion, puis réessayez.",
        ) from error
    if not resolution:
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Aucune résolution produite : réessayez.")
    async with get_session_maker()() as session:
        await pc_solve.add(session, PCSolve(source="image", question=None, resolution=resolution, code=code))
    return SolveReply(source="image", resolution=resolution)


@router.post("/file", operation_id="solve_file", summary="Solve an exercise sent as a PDF")
async def solve_file(
    file: UploadFile,
    code: Annotated[str, Depends(require_access)],
) -> SolveReply:
    content = await file.read()
    if not content:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="Le fichier est vide : réessayez.")
    if len(content) > MAX_BYTES:
        raise HTTPException(status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE, detail="Fichier trop lourd (15 Mo maximum).")
    if (file.content_type or "") != "application/pdf":
        raise HTTPException(status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE, detail="Seuls les PDF sont acceptés ici : pour une photo, utilisez la capture.")
    client = mistral_client()
    try:
        resolution = await solver.solve_pdf(client, content)
    except Exception as error:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="La résolution a échoué : vérifiez la connexion, puis réessayez.",
        ) from error
    if not resolution:
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Aucune résolution produite : réessayez.")
    async with get_session_maker()() as session:
        await pc_solve.add(session, PCSolve(source="pdf", question=None, resolution=resolution, code=code))
    return SolveReply(source="pdf", resolution=resolution)
