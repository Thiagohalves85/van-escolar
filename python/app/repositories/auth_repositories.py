"""Repositories de autenticação."""
from sqlalchemy.orm import Session
from sqlalchemy import select
from typing import Optional

from app.models.auth_models import Usuario, Perfil, RefreshToken


class UsuarioRepository:
    """Repositório de Usuário."""

    def __init__(self, db: Session):
        self.db = db

    def create(self, usuario: Usuario) -> Usuario:
        """Cria um novo usuário."""
        self.db.add(usuario)
        self.db.commit()
        self.db.refresh(usuario)
        return usuario

    def get_by_email(self, email: str) -> Optional[Usuario]:
        """Busca usuário por email."""
        stmt = select(Usuario).where(Usuario.email == email)
        return self.db.execute(stmt).scalars().first()

    def get_by_cpf_cnpj(self, cpf_cnpj: str) -> Optional[Usuario]:
        """Busca usuário por CPF ou CNPJ."""
        stmt = select(Usuario).where(Usuario.cpf_cnpj == cpf_cnpj)
        return self.db.execute(stmt).scalars().first()

    def get_by_email_or_cpf_cnpj(self, identifier: str) -> Optional[Usuario]:
        """Busca usuário por email ou CPF/CNPJ."""
        stmt = select(Usuario).where(
            (Usuario.email == identifier) | (Usuario.cpf_cnpj == identifier)
        )
        return self.db.execute(stmt).scalars().first()

    def get_by_id(self, id: str) -> Optional[Usuario]:
        """Busca usuário por ID."""
        stmt = select(Usuario).where(Usuario.id == id)
        return self.db.execute(stmt).scalars().first()

    def update_password(self, usuario_id: str, new_password_hash: str) -> bool:
        """Atualiza a senha do usuário."""
        usuario = self.get_by_id(usuario_id)
        if usuario:
            usuario.senha_hash = new_password_hash
            usuario.primeiro_acesso = False
            self.db.commit()
            return True
        return False

    def update_primeiro_acesso(self, usuario_id: str, primeiro_acesso: bool) -> bool:
        """Atualiza flag de primeiro acesso."""
        usuario = self.get_by_id(usuario_id)
        if usuario:
            usuario.primeiro_acesso = primeiro_acesso
            self.db.commit()
            return True
        return False

    def update_fcm_token(self, usuario_id: str, fcm_token: str) -> bool:
        """Atualiza o token FCM do usuário."""
        usuario = self.get_by_id(usuario_id)
        if usuario:
            usuario.fcm_token = fcm_token
            self.db.commit()
            return True
        return False

    def get_fcm_token(self, usuario_id: str) -> Optional[str]:
        """Obtém o token FCM do usuário."""
        usuario = self.get_by_id(usuario_id)
        if usuario:
            return usuario.fcm_token
        return None


class PerfilRepository:
    """Repositório de Perfil."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create(self, perfil: Perfil) -> Perfil:
        """Cria um novo perfil."""
        self.db.add(perfil)
        self.db.commit()
        self.db.refresh(perfil)
        return perfil
    
    def get_by_usuario_id(self, usuario_id: str) -> Optional[Perfil]:
        """Busca perfil por ID do usuário."""
        stmt = select(Perfil).where(Perfil.usuario_id == usuario_id)
        return self.db.execute(stmt).scalars().first()


class RefreshTokenRepository:
    """Repositório de RefreshToken."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create(self, refresh_token: RefreshToken) -> RefreshToken:
        """Cria um novo refresh token."""
        self.db.add(refresh_token)
        self.db.commit()
        self.db.refresh(refresh_token)
        return refresh_token
    
    def get_by_token(self, token: str) -> Optional[RefreshToken]:
        """Busca refresh token pelo valor do token."""
        stmt = select(RefreshToken).where(RefreshToken.token == token)
        return self.db.execute(stmt).scalars().first()
    
    def revoke(self, token: str) -> bool:
        """Revoga um refresh token."""
        rt = self.get_by_token(token)
        if rt:
            rt.revoked = True
            self.db.commit()
            return True
        return False
