from fastapi import HTTPException
from database import get_connection
from uuid import uuid4

def criar_tarefa_service(dados, user_id: str):
    conn = get_connection()
    cursor = conn.cursor()

    tarefa_id = str(uuid4())

    cursor.execute("""
    INSERT INTO tarefas (id, titulo, descricao, concluida, usuario_id)
    VALUES (?, ?, ?, ?, ?)
     """, (tarefa_id, dados.titulo, dados.descricao, int(dados.concluida), user_id))
    
    conn.commit()
    conn.close()

    return {
        "id": tarefa_id,
        "usuario_id": user_id,
        **dados.dict()
    }

def listar_tarefas_service(concluida=None, user_id=None):
    conn = get_connection()
    cursor = conn.cursor()

    if concluida is None:
        cursor.execute("SELECT * FROM tarefas WHERE usuario_id = ?",
            (user_id,))
    else:
        cursor.execute(
            "SELECT * FROM tarefas WHERE concluida = ? AND usuario_id = ?",
            (int(concluida), user_id)
        )

    tarefas = cursor.fetchall()
    conn.close()

    return [dict(zip(t.keys(), t)) for t in tarefas]

def buscar_tarefa_service(tarefa_id: str, user_id=None):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM tarefas WHERE id = ? AND usuario_id = ?",
        (tarefa_id, user_id)
    )

    tarefa = cursor.fetchone()
    conn.close()

    if not tarefa:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    
    return dict(tarefa)

def atualizar_tarefa_service(tarefa_id: str, dados, user_id=None):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
    UPDATE tarefas
    SET titulo = ?, descricao = ?, concluida = ?
    WHERE id = ?
    AND usuario_id = ?
    """,
    (dados.titulo, dados.descricao, dados.concluida, tarefa_id, user_id)
    )

    if cursor.rowcount == 0:
        conn.close()
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    
    conn.commit()
    conn.close()

    return {
        "id": tarefa_id,
        **dados.dict()
    }

def deletar_tarefa_service(tarefa_id: str, user_id=None):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM tarefas WHERE id = ? AND usuario_id = ?",
        (tarefa_id, user_id)
    )

    if cursor.rowcount == 0:
        conn.close()
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    
    conn.commit()
    conn.close()