import bcrypt
from datetime import datetime ,timedelta ,timezone
from jose import jwt ,JWTError
from app.core.config import settings
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends ,HTTPException ,status
from app.core.database import get_db
from app.modules.utilisateurs.model import Utilisateur
from sqlalchemy.orm import Session
from typing import List


def hash_password(password :str)->str:
    
    password_bytes =password.encode("utf-8")
    
    salt =bcrypt.gensalt()
    
    hashed = bcrypt.hashpw(password_bytes ,salt)
    
    return hashed.decode("utf-8")
    
    
    
def verify_password(password:str ,hashed_password:str)->bool:
    password_bytes =password.encode("utf-8")
    hashed_password_bytes =hashed_password.encode("utf-8")
    
    return bcrypt.checkpw(password_bytes ,hashed_password_bytes)

    
def create_access_token(user_id :int ,role :str)->str:
    expire =datetime.now(timezone.utc) + timedelta(minutes=settings.ACCES_TOKEN_EXPIRE_MINUTE)
    
    payload = {
        "sub" :str(user_id),
        "role":role,
        "exp" :expire
    }
    
    token =jwt.encode(
        payload ,
        settings.SECRET_KEY,
        settings.JWT_ALGORITHM
    )
    
    return token

def verify_access_token(token :str)->dict:
    try:
        payload =jwt.decode(
            token ,
            settings.SECRET_KEY,
            algorithms= [settings.JWT_ALGORITHM]
        )
        
        user_id =payload.get("sub")
        role =payload.get("role")
        
        if user_id is None or role is None:
            raise ValueError("informations manquantes .")
        
        return payload
        
    except JWTError as e:
        raise ValueError("token invalide ou expire") from e
    
    
oauth2_scheme =OAuth2PasswordBearer(
    tokenUrl="auth/login"
)


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Token invalide ou expiré.",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:
        payload = verify_access_token(token)
        user_id = int(payload["sub"])

    except (ValueError, KeyError, TypeError):
        raise credentials_exception

    user = db.get(Utilisateur, user_id)

    if user is None:
        raise credentials_exception

    return user


# Vérifier le role de l'utilisateur
def require_role(allowed_roles: List[str]):
    def role_checker(
        current_user: Utilisateur = Depends(get_current_user)
    ):
        if current_user.role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Accès interdit."
            )

        return current_user

    return role_checker