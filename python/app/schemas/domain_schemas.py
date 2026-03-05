"""Schemas das entidades de domínio."""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


# ==================== Responsavel ====================

class ResponsavelCreate(BaseModel):
    """Schema para criar responsável."""
    nome: str
    cpf: str
    telefone: str
    email: str


class ResponsavelResponse(BaseModel):
    """Schema de resposta de responsável."""
    id: str
    nome: str
    cpf: str
    telefone: str
    email: str
    ativo: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ==================== Crianca ====================

class CriancaCreate(BaseModel):
    """Schema para criar criança."""
    nome: str
    data_nascimento: str = Field(..., description="Formato: YYYY-MM-DD")
    escola: Optional[str] = None
    serie: Optional[str] = None


class CriancaResponse(BaseModel):
    """Schema de resposta de criança."""
    id: str
    nome: str
    data_nascimento: datetime
    escola: Optional[str]
    serie: Optional[str]
    responsavel_principal_id: str
    ativa: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ==================== Motorista ====================

class MotoristaCreate(BaseModel):
    """Schema para criar motorista."""
    nome: str
    cpf: str
    cnh: str
    telefone: str
    empresa_id: Optional[str] = None


class MotoristaResponse(BaseModel):
    """Schema de resposta de motorista."""
    id: str
    nome: str
    cpf: str
    cnh: str
    telefone: str
    ativo: bool
    empresa_id: Optional[str]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ==================== Empresa ====================

class EmpresaCreate(BaseModel):
    """Schema para criar empresa."""
    nome: str
    cnpj: str
    email: Optional[str] = None
    telefone: Optional[str] = None
    endereco_completo: Optional[str] = None


class EmpresaResponse(BaseModel):
    """Schema de resposta de empresa."""
    id: str
    nome: str
    cnpj: str
    email: Optional[str]
    telefone: Optional[str]
    endereco_completo: Optional[str]
    ativa: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ==================== Van ====================

class VanCreate(BaseModel):
    """Schema para criar van."""
    placa: str
    modelo: str
    cor: str
    capacidade: int = Field(..., ge=1)


class VanResponse(BaseModel):
    """Schema de resposta de van."""
    id: str
    placa: str
    modelo: str
    cor: str
    capacidade: int
    empresa_id: str
    motorista_id: Optional[str]
    ativa: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class VanMotoristaVinculo(BaseModel):
    """Schema para vincular motorista à van."""
    motorista_id: str


class VanCriancaVinculo(BaseModel):
    """Schema para vincular criança à van."""
    crianca_id: str
