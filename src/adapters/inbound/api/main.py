from fastapi import FastAPI
from fastapi.responses import JSONResponse

from src.adapters.inbound.api.routers.auth_router import router as auth_router
from src.adapters.inbound.api.routers.postings_router import router as postings_router
from src.adapters.inbound.api.routers.predictions_router import router as predictions_router
from src.adapters.inbound.api.routers.lms_router import router as lms_router
from src.adapters.inbound.api.routers.reports_router import router as reports_router
from src.adapters.inbound.api.routers.skills_router import router as skills_router
from src.domain.exceptions.domain_exceptions import DomainError


def create_app() -> FastAPI:
    app = FastAPI(title="Skill Demand Predictor", version="0.1.0")
    app.include_router(auth_router, prefix="/api/v1")
    app.include_router(postings_router, prefix="/api/v1")
    app.include_router(skills_router, prefix="/api/v1")
    app.include_router(predictions_router, prefix="/api/v1")
    app.include_router(reports_router, prefix="/api/v1")
    app.include_router(lms_router, prefix="/api/v1")

    @app.exception_handler(DomainError)
    async def domain_exception_handler(_, exc: DomainError) -> JSONResponse:
        return JSONResponse(status_code=400, content={"detail": str(exc)})

    return app
