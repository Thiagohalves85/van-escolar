"""Modelo de notificações."""
from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey, Text, Enum as SQLEnum
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database.connection import Base
from app.models.auth_models import generate_uuid
from app.models.enums import TipoNotificacao, CanalNotificacao


class Notificacao(Base):
    """Modelo de notificações do sistema."""
    __tablename__ = "notificacoes"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    tipo = Column(SQLEnum(TipoNotificacao), nullable=False)
    mensagem = Column(Text, nullable=False)
    crianca_id = Column(String(36), ForeignKey("criancas.id"), nullable=True, index=True)
    responsavel_id = Column(String(36), ForeignKey("responsaveis.id"), nullable=True, index=True)
    motorista_id = Column(String(36), ForeignKey("motoristas.id"), nullable=True, index=True)
    empresa_id = Column(String(36), ForeignKey("empresas.id"), nullable=True, index=True)
    van_id = Column(String(36), ForeignKey("vans.id"), nullable=True, index=True)
    lida = Column(Boolean, default=False)
    canal = Column(SQLEnum(CanalNotificacao), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    crianca = relationship("Crianca")
    responsavel = relationship("Responsavel")
    motorista = relationship("Motorista")
    empresa = relationship("Empresa")
    van = relationship("Van")
