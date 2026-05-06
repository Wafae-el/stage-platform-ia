
from fastapi import FastAPI
from routes import router
from functions import create_index, get_model, MODELS_CONFIG
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    print(" Démarrage du serveur...")
    
    for model_name in MODELS_CONFIG:
        
        print(f" Préparation du modèle : {model_name}")
        get_model(model_name)
        
        
        create_index(model_name)
        
    print(" Serveur prêt et modèles chargés localement.")
    yield

app = FastAPI(title="API de Recherche Sémantique ESITH", lifespan=lifespan)
app.include_router(router)