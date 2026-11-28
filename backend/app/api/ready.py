from fastapi import APIRouter, HTTPException
from sqlalchemy import text

from app.core.redis import redis_client
from app.db.session import engine

router = APIRouter(tags=["Health"])


@router.get("/ready")
async def ready_check() -> dict[str, str]:
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        redis_client.ping()

        return {"status": "ready"}
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Service not ready: {e!s}") from e
