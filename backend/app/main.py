from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.endpoints.demograph_endpoints import router as demograph_router

app = FastAPI(
    title="Demograph API",
    description="API de acompanhamento populacional dos municípios brasileiros (estimativa IBGE 2025).",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(demograph_router)


@app.get("/", tags=["status"])
def root():
    return {"app": "Demograph", "docs": "/docs", "kpis": "/caroline-nomura/kpis"}
