from datetime import datetime, timezone

from db import get_session_maker
from db.accessors import pc_access_code
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel

from api.routers.api.v1._access import expiry_sentence

router = APIRouter()


class Activation(BaseModel):
    code: str


class ActivationReply(BaseModel):
    code: str
    message: str


@router.post("/activate", operation_id="activate_access_code", summary="Activate an access code and start its validity")
async def activate(body: Activation) -> ActivationReply:
    code = body.code.strip().upper()
    async with get_session_maker()() as session:
        access_code = await pc_access_code.by_code(session, code)
        if access_code is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ce code n'existe pas. Vérifiez la saisie.")
        if access_code.revoked:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Ce code a été retiré.")
        pc_access_code.activate(access_code)
        await session.commit()
    message = (
        expiry_sentence(access_code.expires_at)
        if access_code.activated_at is not None
        else "Ce code n'est pas encore activé : contactez le vendeur."
    )
    return ActivationReply(code=code, message=message)
