"""Models principais do domínio."""
from sqlalchemy import Column, String, Boolean, DateTime, Integer, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database.connection import Base
from app.models.auth_models import generate_uuid


class Empresa(Base):
    """Modelo de empresa de transporte escolar."""
    __tablename__ = "empresas"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    nome = Column(String(255), nullable=False)
    cnpj = Column(String(50), unique=True)
    email = Column(String(255))
    telefone = Column(String(50))
    endereco_completo = Column(Text)
    ativa = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Motorista(Base):
    """Modelo de motorista de van escolar."""
    __tablename__ = "motoristas"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    nome = Column(String(255), nullable=False)
    cpf = Column(String(50), unique=True)
    cnh = Column(String(50))
    telefone = Column(String(50))
    ativo = Column(Boolean, default=True)
    empresa_id = Column(String(36), ForeignKey("empresas.id"), nullable=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Responsavel(Base):
    """Modelo de responsável por crianças."""
    __tablename__ = "responsaveis"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    nome = Column(String(255), nullable=False)
    cpf = Column(String(50), unique=True)
    telefone = Column(String(50))
    email = Column(String(255))
    ativo = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    criancas = relationship("Crianca", back_populates="responsavel_principal")
    vinculos = relationship("VinculoResponsavelCrianca", back_populates="responsavel")


class Crianca(Base):
    """Modelo de criança transportada."""
    __tablename__ = "criancas"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    nome = Column(String(255), nullable=False)
    data_nascimento = Column(DateTime, nullable=False)
    escola = Column(String(255))
    serie = Column(String(50))
    responsavel_principal_id = Column(String(36), ForeignKey("responsaveis.id"), nullable=False, index=True)
    ativa = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    responsavel_principal = relationship("Responsavel", back_populates="criancas")
    vinculos_responsavel = relationship("VinculoResponsavelCrianca", back_populates="crianca")
    vinculos_van = relationship("VinculoVanCrianca", back_populates="crianca")


class Van(Base):
    """Modelo de veículo de transporte escolar."""
    __tablename__ = "vans"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    placa = Column(String(20), nullable=False, index=True)
    modelo = Column(String(100))
    cor = Column(String(50))
    capacidade = Column(Integer, default=0)
    empresa_id = Column(String(36), ForeignKey("empresas.id"), nullable=False, index=True)
    motorista_id = Column(String(36), ForeignKey("motoristas.id"), nullable=True, index=True)
    ativa = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    empresa = relationship("Empresa")
    motorista = relationship("Motorista")
    vinculos_crianca = relationship("VinculoVanCrianca", back_populates="van")


class VinculoResponsavelCrianca(Base):
    """Modelo de vínculo entre responsável e criança."""
    __tablename__ = "responsavel_crianca"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    responsavel_id = Column(String(36), ForeignKey("responsaveis.id"), nullable=False, index=True)
    crianca_id = Column(String(36), ForeignKey("criancas.id"), nullable=False, index=True)
    tipo_vinculo = Column(String(50), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    responsavel = relationship("Responsavel", back_populates="vinculos")
    crianca = relationship("Crianca", back_populates="vinculos_responsavel")


class VinculoVanCrianca(Base):
    """Modelo de vínculo entre van e criança."""
    __tablename__ = "van_crianca"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    van_id = Column(String(36), ForeignKey("vans.id"), nullable=False, index=True)
    crianca_id = Column(String(36), ForeignKey("criancas.id"), nullable=False, index=True)
    ativa = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    van = relationship("Van", back_populates="vinculos_crianca")
    crianca = relationship("Crianca", back_populates="vinculos_van")
