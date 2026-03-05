"""Middleware de autenticação e rate limiting."""
import time
from typing import List, Optional
from fastapi import Depends, HTTPException, status, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError

from app.config.settings import Settings, get_settings


security = HTTPBearer(auto_error=False)


class RateLimiter:
    """Rate limiter baseado em IP."""
    
    def __init__(self):
        self.ip_table: dict = {}
    
    def is_allowed(self, ip: str, max_requests: int, window_seconds: int) -> bool:
        """Verifica se requisição é permitida."""
        now = time.time()
        
        if ip not in self.ip_table:
            self.ip_table[ip] = {"count": 0, "window_end": now + window_seconds}
        
        entry = self.ip_table[ip]
        
        # Reset da janela se expirou
        if now > entry["window_end"]:
            entry["count"] = 0
            entry["window_end"] = now + window_seconds
        
        entry["count"] += 1
        
        if entry["count"] > max_requests:
            return False
        
        return True


# Instância global de rate limiter
rate_limiter = RateLimiter()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    settings: Settings = Depends(get_settings)
) -> dict:
    """
    Dependency para obter usuário atual do token JWT.
    
    Retorna dict com usuario_id e tipo_usuario.
    """
    if not credentials:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authorization header é obrigatório",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    token = credentials.credentials
    
    try:
        payload = jwt.decode(
            token,
            settings.jwt_secret,
            algorithms=[settings.jwt_algorithm]
        )
        
        usuario_id = payload.get("sub")
        tipo_usuario = payload.get("tipo_usuario")
        
        if usuario_id is None or tipo_usuario is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token inválido",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        return {"usuario_id": usuario_id, "tipo_usuario": tipo_usuario}
        
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido ou expirado",
            headers={"WWW-Authenticate": "Bearer"},
        )


def require_role(allowed_roles: List[str]):
    """
    Dependency factory para exigir role específico do usuário.
    """
    async def role_checker(
        current_user: dict = Depends(get_current_user)
    ):
        if current_user["tipo_usuario"] not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Acesso negado para o seu perfil"
            )
        return current_user
    
    return role_checker


def rate_limit_check(max_requests: int = 10, window_seconds: int = 60):
    """
    Dependency para rate limiting.
    Deve ser usado em rotas específicas.
    """
    async def rate_limit(request: Request):
        ip = request.client.host
        
        if not rate_limiter.is_allowed(ip, max_requests, window_seconds):
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="Muitas tentativas. Aguarde um momento antes de tentar novamente.",
                headers={"Retry-After": str(window_seconds)}
            )
    
    return rate_limit
