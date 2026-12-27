from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel

from app import __version__

router = APIRouter(tags=["health"])


class HealthResponse(BaseModel):
    status: Literal["ok"]
    version: str


# /health is for infrastructure (Render, Docker, CI). Browsers use /api/v1/status because
# EasyPrivacy, enabled by default in Brave, blocks "||onrender.com/health".
@router.get("/health")
@router.get("/api/v1/status")
async def health() -> HealthResponse:
    return HealthResponse(status="ok", version=__version__)
