from __future__ import annotations

from fastapi import APIRouter, Request

router = APIRouter(prefix="/observability", tags=["observability"])


@router.get("/summary")
async def observability_summary(request: Request) -> dict[str, object]:
    telemetry = request.app.state.request_telemetry
    return telemetry.summary()
