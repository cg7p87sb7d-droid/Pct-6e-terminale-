"""The access code a student bought, checked on every student route."""

from datetime import datetime, timezone

from db import get_session_maker
from db.accessors import pc_access_code
from fastapi import HTTPException, Request, status


async def require_access(request: Request) -> str:
    """The access code carried by the request, checked against the base."""
    code = request.headers.get("x-access-code", "").strip()
    if not code:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Entrez votre code d'accès pour utiliser l'application.",
            headers={"WWW-Authenticate": "AccessCode"},
        )
    async with get_session_maker()() as session:
        access_code = await pc_access_code.by_code(session, code)
    if access_code is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Ce code n'existe pas.")
    if not pc_access_code.is_usable(access_code):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Ce code a expiré ou a été retiré. Achetez un nouveau code.",
        )
    return code


async def require_admin(request: Request) -> None:
    from env.pct import env as pct_env

    if request.headers.get("x-admin-code", "").strip() != pct_env.pct_admin_code:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Code administrateur refusé.")


def expiry_sentence(expires_at: datetime | None) -> str:
    if expires_at is None:
        return "Code actif sans date d'expiration."
    return f"Code valable jusqu'au {expires_at.astimezone().strftime('%d/%m/%Y à %H:%M')}."
