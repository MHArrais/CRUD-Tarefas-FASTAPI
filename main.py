from fastapi import FastAPI
from database import get_connection
from routers import tarefas
from auth.auth_router import router as auth_router

app = FastAPI(title="API Tarefas")

def criar_tabela():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tarefas (
        id TEXT PRIMARY KEY,
        titulo TEXT NOT NULL,
        descricao TEXT NOT NULL,
        concluida BOOLEAN NOT NULL,
        usuario_id TEXT NOT NULL
        )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
    id TEXT PRIMARY KEY,
    email TEXT  UNIQUE NOT NULL,
    senha TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()

@app.on_event("startup")
def on_startup():
    criar_tabela()

app.include_router(tarefas.router)
app.include_router(auth_router)