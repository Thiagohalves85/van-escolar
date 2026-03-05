"""Models de autenticação."""
from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid

from app.database.connection import Base
from app.models.enums import TipoUsuario


def generate_uuid() -> str:
    """Gera um UUID string."""
    return str(uuid.uuid4())


class Usuario(Base):
    """Modelo de usuário para autenticação."""
    __tablename__ = "usuarios"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    email = Column(String(255), unique=True, nullable=False, index=True)
    cpf_cnpj = Column(String(20), unique=True, nullable=True, index=True)
    senha_hash = Column(String(255), nullable=False)
    ativo = Column(Boolean, default=True)
    tipo_usuario = Column(String(50), nullable=False)
    primeiro_acesso = Column(Boolean, default=False)
    fcm_token = Column(String(255), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    perfil = relationship("Perfil", back_populates="usuario", uselist=False)
    refresh_tokens = relationship("RefreshToken", back_populates="usuario")


class Perfil(Base):
    """Modelo de perfil - liga usuário aos dados concretos."""
    __tablename__ = "perfis"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    usuario_id = Column(String(36), ForeignKey("usuarios.id"), nullable=False, index=True)
    empresa_id = Column(String(36), nullable=True)
    motorista_id = Column(String(36), nullable=True)
    responsavel_id = Column(String(36), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    usuario = relationship("Usuario", back_populates="perfil")


class RefreshToken(Base):
    """Modelo de refresh token para renovação de sessão."""
    __tablename__ = "refresh_tokens"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    usuario_id = Column(String(36), ForeignKey("usuarios.id"), nullable=False, index=True)
    token = Column(String(255), unique=True, nullable=False, index=True)
    expires_at = Column(DateTime, nullable=False)
    revoked = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    usuario = relationship("Usuario", back_populates="refresh_tokens")
