from fastapi import FastAPI

from app.modules.zones.router import router as zone_router
from app.modules.clients.router import router as client_router
from app.modules.destinataires.router import router as destinataire_router
from app.modules.livreurs.router import router as livreur_router
from app.modules.colis.router import router as colis_router
from app.modules.HistoriqueLivraison.router import router as historique_router
from app.modules.utilisateurs.router import router as auth_router
from app.modules.chatbot.router import router as chatbot_router

app = FastAPI(
    title="SmartLogi API",
    description="Smart Delivery Management System",
    version="1.0.0"
)


# Enregistrement des routers
app.include_router(zone_router)
app.include_router(client_router)
app.include_router(destinataire_router)
app.include_router(livreur_router)
app.include_router(colis_router)
app.include_router(historique_router)
app.include_router(
    auth_router,
    prefix="/auth",
    tags=["Authentification"]
)
app.include_router(chatbot_router)

@app.get("/")
def root():
    return {
        "message": "Welcome to SmartLogi API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }