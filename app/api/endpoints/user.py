from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError # NOVO: Importar para capturar erros de DB
from app.db.session import get_db
from app.core.security import get_current_user
from app.models.user import Usuario # Assumindo que Usuario está definido aqui
from app.schemas.user import UserResponse, UserUpdate
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

router = APIRouter(tags=["Usuário"], prefix="/users")



# --- ROTAS DE PRODUÇÃO ---

@router.get("/eu", response_model=UserResponse)
def get_user_me(current_user: Usuario = Depends(get_current_user)):
    logger.info(f"Usuário: {current_user.nome_completo} | Cargo: {current_user.cargo}")
    return current_user

@router.put("/eu", response_model=UserResponse)
def update_user_me(
    user_data: UserUpdate,
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Atualiza dados do perfil do usuário logado."""
    # Princípio SOLID (LSP) e Manutenibilidade: Usando setattr para atualização dinâmica
    for field, value in user_data.model_dump(exclude_unset=True).items():
        setattr(current_user, field, value)

    db.commit()
    db.refresh(current_user)
    return current_user