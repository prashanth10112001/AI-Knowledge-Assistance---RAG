from contextlib import asynccontextmanager

from app.core.logging import configure_logging, logger
from app.core.request_context import RequestContextMiddleware
from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app: FastAPI):
    configure_logging()

    logger.info("application_startup", service="api")

    yield

    logger.info("application_shutdown", service="api")


app = FastAPI(title="AI Knowledge Assistant", version="0.0.1", lifespan=lifespan)

app.add_middleware(RequestContextMiddleware)


@app.get("/")
async def root() -> dict[str, str]:
    return {"message": "AI knowledge assistant API"}
