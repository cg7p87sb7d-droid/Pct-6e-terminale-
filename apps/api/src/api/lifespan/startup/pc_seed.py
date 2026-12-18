"""Insert the starter content the first time the app starts on an empty base."""

import structlog
from db import get_session_maker
from db.accessors import pc_content
from fastapi import FastAPI

from api.pc.seed import rows

logger = structlog.get_logger("lifespan.startup.pc_seed")


async def startup(app: FastAPI) -> None:
    try:
        session_maker = get_session_maker()
        async with session_maker() as session:
            if await pc_content.count(session) > 0:
                return
            for row in rows():
                await pc_content.add(session, row)
        logger.info("pc_seed_inserted", count=len(rows()))
    except Exception as error:
        # A base that is down must not keep the API from starting; the seed runs again next start.
        logger.warning("pc_seed_skipped", error=str(error))
