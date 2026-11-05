from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os

from app.api.v1 import auth, onboarding, profile, analytics, scoring, dashboard, history, trends


def create_app() -> FastAPI:
    app = FastAPI(title="NairaIQ Backend")

    # Configure CORS through the ALLOWED_ORIGINS environment variable.
    allowed_origins_env = os.getenv("ALLOWED_ORIGINS")
    if allowed_origins_env:
        allowed_origins = [o.strip() for o in allowed_origins_env.split(",") if o.strip()]
    else:
        allowed_origins = []

    app.add_middleware(
        CORSMiddleware,
        allow_origins=allowed_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Simple health endpoint for readiness checks.
    @app.get("/health", tags=["health"])
    async def health():
        return {"status": "ok"}

    app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
    app.include_router(onboarding.router, prefix="/api/v1/onboarding", tags=["onboarding"])
    app.include_router(profile.router, prefix="/api/v1/profile", tags=["profile"])
    app.include_router(analytics.router, prefix="/api/v1/analytics", tags=["analytics"])
    app.include_router(scoring.router, prefix="/api/v1/scoring", tags=["scoring"])
    app.include_router(dashboard.router, prefix="/api/v1/dashboard", tags=["dashboard"])
    app.include_router(history.router, prefix="/api/v1/history", tags=["history"])
    app.include_router(trends.router, prefix="/api/v1/trends", tags=["trends"])

    # On startup, if using a local sqlite DB, create tables automatically
    @app.on_event("startup")
    async def init_sqlite_db():
        try:
            from app.db.session import DATABASE_URL, initialize_database
            if "sqlite" in str(DATABASE_URL):
                await initialize_database()
        except Exception:
            # If anything goes wrong creating tables in dev, don't block startup
            pass

    return app


app = create_app()
