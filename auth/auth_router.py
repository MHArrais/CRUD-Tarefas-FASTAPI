from fastapi import APIRouter
from pydantic import BaseModel
from auth.auth_service import criar_usuario, login_usuario

router = APIRouter(prefix="/auth", tags=["Auth"])

class AuthRequest(BaseModel):
    email: str
    senha: str

@router.post("/register")
def register(data:AuthRequest):
    return criar_usuario(data.email, data.senha)

@router.post("/login")
def login(data: AuthRequest):
    return login_usuario(data.email, data.senha)
