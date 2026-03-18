from passlib.context import CryptContext
from jose import jwt 
from datetime import datetime, timedelta, timezone
import hashlib

SECRET_KEY ="segredo-hyper-forte"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_senha(senha: str):
    senha_bytes = senha.encode("utf-8")
    senha_hash = hashlib.sha256(senha_bytes).hexdigest()
    return pwd_context.hash(senha_hash)

def verificar_senha(senha: str, hash: str):
    senha_bytes = senha.encode("utf-8")
    senha_hash = hashlib.sha256(senha_bytes).hexdigest()
    return pwd_context.verify(senha_hash, hash)

def criar_token(data: dict): 
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)