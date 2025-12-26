"""Application FastAPI avec monitoring Prometheus"""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from sqlmodel import SQLModel
from prometheus_fastapi_instrumentator import Instrumentator

from app.database import engine
from app.routes.items import router as items_router
from app.monitoring.metrics import app_info


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Gestion du cycle de vie de l'application"""
    # Startup
    SQLModel.metadata.create_all(engine)
    
    app_info.info({
        'version': '1.0.0',
        'environment': 'development'
    })
    
    yield
    
    # Shutdown (optionnel)


# Créer l'application
app = FastAPI(
    title="Items API",
    version="1.0.0",
    description="API de gestion d'items avec monitoring Prometheus",
    lifespan=lifespan
)

# Instrumentation Prometheus
instrumentator = Instrumentator(
    should_group_status_codes=False,
    should_ignore_untemplated=True,
    should_instrument_requests_inprogress=True,
    excluded_handlers=["/metrics"],
)

instrumentator.instrument(app).expose(app, endpoint="/metrics")

# Inclure les routes
app.include_router(items_router, prefix="/items", tags=["items"])


@app.get("/")
def root():
    """Route de test"""
    return {
        "message": "API de monitoring avec Prometheus",
        "docs": "/docs",
        "metrics": "/metrics"
    }
