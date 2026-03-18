from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer
from jose import jwt, JWTError
from utils.security import SECRET_KEY, ALGORITHM
from typing import List, Optional
from schemas.tarefa import Tarefa, TarefaResponse
from services.tarefa_service import ( criar_tarefa_service, listar_tarefas_service, buscar_tarefa_service, deletar_tarefa_service, atualizar_tarefa_service )

router = APIRouter(prefix="/tarefas", tags=["Tarefas"])
security = HTTPBearer()


def get_current_user(token=Depends(security)):
    try:
        payload = jwt.decode(token.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        return payload["sub"]
    except JWTError:
        raise HTTPException(status_code=401, detail="Token inválido")

@router.post("", response_model=TarefaResponse, status_code=201)
def criar_tarefa(tarefa: Tarefa, user_id=Depends(get_current_user)):
    return criar_tarefa_service(tarefa, user_id)

@router.get("", response_model=List[TarefaResponse])
def listar_tarefa(concluida: Optional[bool] = None, user_id=Depends(get_current_user)):
    return listar_tarefas_service(concluida, user_id)

@router.get("/{tarefa_id}", response_model=TarefaResponse)
def buscar_tarefa(tarefa_id: str, user_id=Depends(get_current_user)):
    return buscar_tarefa_service(tarefa_id, user_id)

@router.put("/{tarefa_id}", response_model=TarefaResponse)
def atualizar_tarefa(tarefa_id: str, dados: Tarefa, user_id=Depends(get_current_user)):
    return atualizar_tarefa_service(tarefa_id, dados, user_id)

@router.delete("/{tarefa_id}", status_code=204)
def deletar_tarefa(tarefa_id: str, user_id=Depends(get_current_user)):
    return deletar_tarefa_service(tarefa_id, user_id)