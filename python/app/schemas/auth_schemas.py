"""Schemas de autenticação."""
from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional

from app.models.enums import TipoUsuario


class RegisterRequest(BaseModel):
    """Schema para registro de usuário."""
    email: EmailStr
    senha: str = Field(..., min_length=6)
    tipo_usuario: TipoUsuario


class RegisterResponse(BaseModel):
    """Schema de resposta de registro."""
    message: str
    user_id: str


class RoleRegisterRequest(BaseModel):
    """Schema para registro com role específico (Flutter)."""
    firebase_uid: Optional[str] = None
    email: EmailStr
    senha: Optional[str] = None
    nome: Optional[str] = None
    telefone: Optional[str] = None
    cnpj: Optional[str] = None
    cpf: Optional[str] = None
    cnh: Optional[str] = None


class LoginRequest(BaseModel):
    """Schema para login."""
    login: str = Field(..., description="Email, CPF ou CNPJ")
    senha: str


class LoginResponse(BaseModel):
    """Schema de resposta de login."""
    token: str
    refresh_token: str
    expires_in: int
    usuario_id: str
    tipo_usuario: TipoUsuario
    primeiro_acesso: bool = False


class RefreshTokenRequest(BaseModel):
    """Schema para refresh de token."""
    refresh_token: str


class GetMeResponse(BaseModel):
    """Schema de resposta do perfil do usuário."""
    id: str
    email: str
    tipo_usuario: TipoUsuario
    ativo: bool
    perfil_id: str
    empresa_id: Optional[str] = None
    motorista_id: Optional[str] = None
    responsavel_id: Optional[str] = None


class UsuarioResponse(BaseModel):
    """Schema de usuário."""
    id: str
    email: str
    cpf_cnpj: Optional[str] = None
    ativo: bool
    primeiro_acesso: bool
    tipo_usuario: TipoUsuario
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ChangePasswordRequest(BaseModel):
    """Schema para mudança de senha (primeiro acesso)."""
    senha_atual: str = Field(..., min_length=1, description="Senha temporária atual")
    nova_senha: str = Field(..., min_length=8, description="Nova senha (mínimo 8 caracteres)")
    confirmar_senha: str = Field(..., min_length=8, description="Confirmação da nova senha")


class ChangePasswordResponse(BaseModel):
    """Schema de resposta de mudança de senha."""
    message: str
    token: Optional[str] = None
    refresh_token: Optional[str] = None


# ==================== Pré-cadastro ====================

class PreCadastroMotoristaRequest(BaseModel):
    """Schema para pré-cadastro de motorista pela empresa."""
    nome: str
    cpf: str
    cnh: str
    telefone: str
    email: Optional[EmailStr] = None


class PreCadastroResponsavelRequest(BaseModel):
    """Schema para pré-cadastro de responsável pela empresa."""
    nome: str
    cpf: str
    telefone: str
    email: Optional[EmailStr] = None


class PreCadastroCriancaRequest(BaseModel):
    """Schema para pré-cadastro de criança pela empresa."""
    nome: str
    data_nascimento: str = Field(..., description="Formato: YYYY-MM-DD")
    escola: Optional[str] = None
    serie: Optional[str] = None
    responsavel_cpf: str = Field(..., description="CPF do responsável pela criança")


class PreCadastroResponse(BaseModel):
    """Schema de resposta de pré-cadastro."""
    message: str
    usuario_id: str
    login_temporario: str  # CPF ou CNPJ
    senha_temporaria: str = "Senha@123"
