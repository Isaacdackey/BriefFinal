from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import meta, generation
from app.config.settings import settings

app = FastAPI(title="IA Brief Generator API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.FRONTEND_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(meta.router)
app.include_router(generation.router)

# Health
@app.get("/api/health")
def health():
    return {"status": "ok", "provider": settings.PROVIDER, "debug": settings.DEBUG_MODE}