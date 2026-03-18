from database import get_connection
from fastapi import HTTPException
from uuid import uuid4
from utils.security import hash_senha, verificar_senha, criar_token

def criar_usuario(email: str, senha: str):
    conn = get_connection()
    cursor = conn.cursor()

    senha_hash = hash_senha(senha)

    try: 
        cursor.execute(
            """
            INSERT INTO usuarios (id, email, senha)
            VALUES (?, ?, ?)
            """, (str(uuid4()), email, senha_hash)
        )
        conn.commit()
    
    except: 
        raise HTTPException(status_code=400, detail="Usuário já existe")
    
    conn.close()

    return {"email": email}

def login_usuario(email: str, senha: str):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM usuarios WHERE email = ?",
        (email,)
    )

    user = cursor.fetchone()
    conn.close()

    if not user:
        raise HTTPException(status_code=401, detail="Credenciais inválidas")
    
    user = dict(user)

    if not verificar_senha(senha, user["senha"]):
        raise HTTPException(status_code=401, detail="Credenciais inválidas")
    
    token = criar_token({"sub": user["id"]})

    return {"access_token": token}