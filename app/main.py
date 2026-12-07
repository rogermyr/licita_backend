# app/main.py
import logging

# 1. Configuração de Logging deve ser a PRIMEIRA coisa
logging.basicConfig(
    level=logging.INFO, 
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    force=True # Força a aplicação desta configuração
)
logger = logging.getLogger(__name__)

# 2. Imports com o prefixo 'app.'
from fastapi import FastAPI, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import text       

# 4. Importação de configurações e routers
from app.core.config import CORS_SETTINGS
from app.api.endpoints import auth, profiles, search, ia, acompanhamento
from app.api.endpoints import user as user_router
from app.db.session import get_db

API_PREFIX = "/api" 

app = FastAPI(
    title="Licitou API",
    description="API para monitoramento de licitações públicas.",
    version="1.0.0",
    docs_url=f"{API_PREFIX}/docs",
    redoc_url=f"{API_PREFIX}/redoc"
)

# Adiciona o middleware CORS
app.add_middleware(CORSMiddleware, **CORS_SETTINGS)


# Inclui as rotas, aplicando o prefixo /api
app.include_router(auth.router, prefix=API_PREFIX) 
app.include_router(profiles.router, prefix=f"{API_PREFIX}/perfis", tags=["perfis"]) 
app.include_router(search.router, prefix=API_PREFIX, tags=["search"]) 
app.include_router(ia.router, prefix=f"{API_PREFIX}/ia", tags=["IA Analysis"]) 
app.include_router(acompanhamento.router, prefix=API_PREFIX) 

# CRÍTICO: INCLUI A ROTA DE USUÁRIO
# Rota /api/users/me (Conforme definido no prefixo do user.py)
app.include_router(user_router.router, prefix=API_PREFIX) # MODIFICADO

@app.get(f"{API_PREFIX}/")
def read_root():
    return {"message": "API Licitou rodando!"}

