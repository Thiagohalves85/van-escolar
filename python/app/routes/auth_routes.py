"""Rotas de autenticação."""
from fastapi import APIRouter, Depends, HTTPException, status, Request
from fastapi.security import HTTPBearer
from datetime import datetime
import logging
import traceback

from app.schemas.auth_schemas import (
    RegisterRequest,
    RegisterResponse,
    RoleRegisterRequest,
    LoginRequest,
    LoginResponse,
    RefreshTokenRequest,
    GetMeResponse,
    ChangePasswordRequest,
    ChangePasswordResponse,
    PreCadastroMotoristaRequest,
    PreCadastroResponsavelRequest,
    PreCadastroResponse
)
from app.services.auth_usecase import (
    AuthUseCase,
    EmailEmUsoError,
    CredenciaisInvalidasError,
    RefreshTokenInvalidoError,
    UsuarioNaoEncontradoError
)
from app.models.enums import TipoUsuario
from app.database.connection import SessionLocal
from app.repositories.auth_repositories import (
    UsuarioRepository,
    PerfilRepository,
    RefreshTokenRepository
)
from app.config.settings import Settings, get_settings
from app.routes.middleware import get_current_user, rate_limit_check

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/auth",
    tags=["🔐 Autenticação"],
    responses={
        400: {"description": "Requisição inválida"},
        401: {"description": "Não autorizado - Credenciais inválidas"},
        404: {"description": "Não encontrado"},
        409: {"description": "Conflito - Email já cadastrado"},
        429: {"description": "Muitas requisições (Rate Limit)"},
        500: {"description": "Erro interno do servidor"}
    }
)


def get_auth_use_case(settings: Settings = Depends(get_settings)) -> AuthUseCase:
    """Dependency para obter AuthUseCase."""
    db = SessionLocal()
    try:
        usuario_repo = UsuarioRepository(db)
        perfil_repo = PerfilRepository(db)
        refresh_token_repo = RefreshTokenRepository(db)
        return AuthUseCase(usuario_repo, perfil_repo, refresh_token_repo, settings)
    finally:
        db.close()


@router.post(
    "/register",
    response_model=RegisterResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Registrar Usuário",
    description="Registra um novo usuário no sistema.",
    responses={
        201: {
            "description": "Usuário registrado com sucesso",
            "content": {
                "application/json": {
                    "example": {
                        "message": "Usuário registrado com sucesso",
                        "user_id": "abc123def456"
                    }
                }
            }
        },
        409: {
            "description": "Email já está em uso",
            "content": {
                "application/json": {
                    "example": {"detail": "Email já está em uso"}
                }
            }
        }
    }
)
async def register(
    request: RegisterRequest,
    auth_use_case: AuthUseCase = Depends(get_auth_use_case)
):
    """Registra um novo usuário."""
    try:
        usuario = auth_use_case.register(
            email=request.email,
            senha=request.senha,
            tipo_usuario=request.tipo_usuario
        )
        return {
            "message": "Usuário registrado com sucesso",
            "user_id": usuario.id
        }
    except EmailEmUsoError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email já está em uso"
        )
    except Exception as e:
        logger.error(f"Erro no registro: {e}")
        logger.error(traceback.format_exc())
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro interno: {str(e)}"
        )


@router.post(
    "/register/empresa",
    status_code=status.HTTP_201_CREATED,
    summary="Registrar Empresa",
    description="Registra uma nova empresa de transporte escolar.",
    responses={
        201: {
            "description": "Empresa registrada com sucesso",
            "content": {
                "application/json": {
                    "example": {
                        "message": "Usuário registrado com sucesso",
                        "user_id": "abc123def456",
                        "tipo_usuario": "EMPRESA"
                    }
                }
            }
        },
        409: {
            "description": "Email já está em uso",
            "content": {
                "application/json": {
                    "example": {"detail": "Email já está em uso"}
                }
            }
        }
    }
)
async def register_empresa(
    request: RoleRegisterRequest,
    auth_use_case: AuthUseCase = Depends(get_auth_use_case)
):
    """Registra uma empresa."""
    senha = request.senha if request.senha else "firebase-managed"
    
    try:
        usuario = auth_use_case.register(
            email=request.email,
            senha=senha,
            tipo_usuario=TipoUsuario.EMPRESA
        )
        return {
            "message": "Usuário registrado com sucesso",
            "user_id": usuario.id,
            "tipo_usuario": TipoUsuario.EMPRESA
        }
    except EmailEmUsoError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email já está em uso"
        )


@router.post(
    "/register/responsavel",
    status_code=status.HTTP_201_CREATED,
    summary="Registrar Responsável",
    description="Registra um novo responsável (pai/mãe) no sistema.",
    responses={
        201: {
            "description": "Responsável registrado com sucesso",
            "content": {
                "application/json": {
                    "example": {
                        "message": "Usuário registrado com sucesso",
                        "user_id": "abc123def456",
                        "tipo_usuario": "RESPONSAVEL"
                    }
                }
            }
        },
        409: {
            "description": "Email já está em uso",
            "content": {
                "application/json": {
                    "example": {"detail": "Email já está em uso"}
                }
            }
        }
    }
)
async def register_responsavel(
    request: RoleRegisterRequest,
    auth_use_case: AuthUseCase = Depends(get_auth_use_case)
):
    """Registra um responsável."""
    senha = request.senha if request.senha else "firebase-managed"
    
    try:
        usuario = auth_use_case.register(
            email=request.email,
            senha=senha,
            tipo_usuario=TipoUsuario.RESPONSAVEL
        )
        return {
            "message": "Usuário registrado com sucesso",
            "user_id": usuario.id,
            "tipo_usuario": TipoUsuario.RESPONSAVEL
        }
    except EmailEmUsoError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email já está em uso"
        )


@router.post(
    "/register/motorista",
    status_code=status.HTTP_201_CREATED,
    summary="Registrar Motorista",
    description="Registra um novo motorista de van escolar no sistema.",
    responses={
        201: {
            "description": "Motorista registrado com sucesso",
            "content": {
                "application/json": {
                    "example": {
                        "message": "Usuário registrado com sucesso",
                        "user_id": "abc123def456",
                        "tipo_usuario": "MOTORISTA"
                    }
                }
            }
        },
        409: {
            "description": "Email já está em uso",
            "content": {
                "application/json": {
                    "example": {"detail": "Email já está em uso"}
                }
            }
        }
    }
)
async def register_motorista(
    request: RoleRegisterRequest,
    auth_use_case: AuthUseCase = Depends(get_auth_use_case)
):
    """Registra um motorista."""
    senha = request.senha if request.senha else "firebase-managed"
    
    try:
        usuario = auth_use_case.register(
            email=request.email,
            senha=senha,
            tipo_usuario=TipoUsuario.MOTORISTA
        )
        return {
            "message": "Usuário registrado com sucesso",
            "user_id": usuario.id,
            "tipo_usuario": TipoUsuario.MOTORISTA
        }
    except EmailEmUsoError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email já está em uso"
        )


@router.post(
    "/login",
    response_model=LoginResponse,
    summary="Login",
    description="Realiza login do usuário e retorna tokens de acesso (JWT).\n\n**Use este token para autenticar nas demais requisições!**\n\n**Importante:** O campo `login` aceita Email, CPF ou CNPJ.",
    responses={
        200: {
            "description": "Login realizado com sucesso",
            "content": {
                "application/json": {
                    "example": {
                        "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                        "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                        "expires_in": 3600,
                        "usuario_id": "abc123def456",
                        "tipo_usuario": "RESPONSAVEL",
                        "primeiro_acesso": True  # Será convertido para JSON
                    }
                }
            }
        },
        401: {
            "description": "Credenciais inválidas",
            "content": {
                "application/json": {
                    "example": {"detail": "Credenciais inválidas"}
                }
            }
        }
    },
)
async def login(
    request: LoginRequest,
    auth_use_case: AuthUseCase = Depends(get_auth_use_case),
    _: None = Depends(rate_limit_check(10, 60))  # Rate limit: 10 req/min
):
    """Realiza login do usuário."""
    try:
        access_token, refresh_token, expires_in, usuario_id, tipo_usuario, primeiro_acesso = \
            auth_use_case.login(request.login, request.senha)

        return LoginResponse(
            token=access_token,
            refresh_token=refresh_token,
            expires_in=expires_in,
            usuario_id=usuario_id,
            tipo_usuario=tipo_usuario,
            primeiro_acesso=primeiro_acesso
        )
    except CredenciaisInvalidasError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciais inválidas"
        )


@router.post(
    "/refresh",
    response_model=LoginResponse,
    summary="Refresh Token",
    description="Renova o access token usando o refresh token.",
    responses={
        200: {
            "description": "Token renovado com sucesso",
            "content": {
                "application/json": {
                    "example": {
                        "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                        "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                        "expires_in": 3600,
                        "usuario_id": "abc123def456",
                        "tipo_usuario": "RESPONSAVEL"
                    }
                }
            }
        },
        401: {
            "description": "Refresh token inválido ou expirado",
            "content": {
                "application/json": {
                    "example": {"detail": "Refresh token inválido ou expirado"}
                }
            }
        }
    }
)
async def refresh_token(
    request: RefreshTokenRequest,
    auth_use_case: AuthUseCase = Depends(get_auth_use_case)
):
    """Renova access token usando refresh token."""
    try:
        access_token, refresh_token, expires_in, usuario_id, tipo_usuario = \
            auth_use_case.refresh_access_token(request.refresh_token)
        
        return LoginResponse(
            token=access_token,
            refresh_token=refresh_token,
            expires_in=expires_in,
            usuario_id=usuario_id,
            tipo_usuario=tipo_usuario
        )
    except (RefreshTokenInvalidoError, CredenciaisInvalidasError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Refresh token inválido ou expirado"
        )


@router.get(
    "/me",
    response_model=GetMeResponse,
    summary="Obter Perfil do Usuário",
    description="Obtém informações do usuário autenticado.",
    responses={
        200: {
            "description": "Perfil do usuário recuperado com sucesso",
            "content": {
                "application/json": {
                    "example": {
                        "id": "abc123def456",
                        "email": "responsavel@email.com",
                        "tipo_usuario": "RESPONSAVEL",
                        "ativo": True,
                        "perfil_id": "perfil123",
                        "empresa_id": None,
                        "motorista_id": None,
                        "responsavel_id": "resp123"
                    }
                }
            }
        },
        404: {
            "description": "Usuário não encontrado",
            "content": {
                "application/json": {
                    "example": {"detail": "Usuário não encontrado"}
                }
            }
        }
    }
)
async def get_me(
    current_user: dict = Depends(get_current_user),
    auth_use_case: AuthUseCase = Depends(get_auth_use_case)
):
    """Obtém informações do usuário autenticado."""
    usuario_id = current_user["usuario_id"]

    usuario = auth_use_case.get_usuario_by_id(usuario_id)
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuário não encontrado"
        )

    perfil = auth_use_case.get_perfil_by_usuario_id(usuario_id)
    if not perfil:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro ao buscar perfil"
        )

    return GetMeResponse(
        id=usuario.id,
        email=usuario.email,
        tipo_usuario=usuario.tipo_usuario,
        ativo=usuario.ativo,
        perfil_id=perfil.id,
        empresa_id=perfil.empresa_id,
        motorista_id=perfil.motorista_id,
        responsavel_id=perfil.responsavel_id
    )


# ==================== Novos Endpoints ====================

@router.post(
    "/change-password",
    response_model=ChangePasswordResponse,
    summary="Alterar Senha (Primeiro Acesso)",
    description="Altera a senha do usuário no primeiro acesso. O usuário deve usar a senha temporária 'Senha@123' e definir uma nova senha segura.",
    responses={
        200: {
            "description": "Senha alterada com sucesso",
            "content": {
                "application/json": {
                    "example": {
                        "message": "Senha alterada com sucesso. Faça login com suas novas credenciais."
                    }
                }
            }
        },
        400: {
            "description": "Senhas não conferem",
            "content": {
                "application/json": {
                    "example": {"detail": "Nova senha e confirmação não conferem"}
                }
            }
        },
        401: {
            "description": "Senha atual inválida",
            "content": {
                "application/json": {
                    "example": {"detail": "Senha atual inválida"}
                }
            }
        }
    },
)
async def change_password(
    request: ChangePasswordRequest,
    current_user: dict = Depends(get_current_user),
    auth_use_case: AuthUseCase = Depends(get_auth_use_case)
):
    """Alterar senha do usuário (primeiro acesso)."""
    # Verificar se senhas conferem
    if request.nova_senha != request.confirmar_senha:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Nova senha e confirmação não conferem"
        )

    # Verificar força da senha
    if len(request.nova_senha) < 8:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A nova senha deve ter pelo menos 8 caracteres"
        )

    try:
        success = auth_use_case.change_password(
            usuario_id=current_user["usuario_id"],
            senha_atual=request.senha_atual,
            nova_senha=request.nova_senha
        )

        if not success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Erro ao alterar senha"
            )

        return ChangePasswordResponse(
            message="Senha alterada com sucesso. Faça login com suas novas credenciais."
        )
    except CredenciaisInvalidasError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Senha atual inválida"
        )
    except UsuarioNaoEncontradoError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuário não encontrado"
        )


@router.post(
    "/empresa/{empresa_id}/pre-cadastro/motorista",
    response_model=PreCadastroResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Pré-cadastro de Motorista",
    description="Realiza o pré-cadastro de um motorista pela empresa. O motorista poderá fazer login com o CPF e senha temporária 'Senha@123'.",
    responses={
        201: {
            "description": "Motorista pré-cadastrado com sucesso",
            "content": {
                "application/json": {
                    "example": {
                        "message": "Motorista pré-cadastrado com sucesso",
                        "usuario_id": "abc123def456",
                        "login_temporario": "123.456.789-00",
                        "senha_temporaria": "Senha@123"
                    }
                }
            }
        },
        409: {
            "description": "CPF já cadastrado",
            "content": {
                "application/json": {
                    "example": {"detail": "CPF 123.456.789-00 já está em uso"}
                }
            }
        }
    }
)
async def pre_cadastro_motorista(
    empresa_id: str,
    request: PreCadastroMotoristaRequest,
    current_user: dict = Depends(get_current_user),
    auth_use_case: AuthUseCase = Depends(get_auth_use_case)
):
    """Pré-cadastro de motorista pela empresa."""
    try:
        usuario, senha_temporaria = auth_use_case.pre_cadastro_motorista(
            empresa_id=empresa_id,
            nome=request.nome,
            cpf=request.cpf,
            cnh=request.cnh,
            telefone=request.telefone,
            email=request.email
        )

        return PreCadastroResponse(
            message="Motorista pré-cadastrado com sucesso",
            usuario_id=usuario.id,
            login_temporario=request.cpf,
            senha_temporaria=senha_temporaria
        )
    except EmailEmUsoError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )


@router.post(
    "/empresa/{empresa_id}/pre-cadastro/responsavel",
    response_model=PreCadastroResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Pré-cadastro de Responsável",
    description="Realiza o pré-cadastro de um responsável pela empresa. O responsável poderá fazer login com o CPF e senha temporária 'Senha@123'.",
    responses={
        201: {
            "description": "Responsável pré-cadastrado com sucesso",
            "content": {
                "application/json": {
                    "example": {
                        "message": "Responsável pré-cadastrado com sucesso",
                        "usuario_id": "abc123def456",
                        "login_temporario": "123.456.789-00",
                        "senha_temporaria": "Senha@123"
                    }
                }
            }
        },
        409: {
            "description": "CPF já cadastrado",
            "content": {
                "application/json": {
                    "example": {"detail": "CPF 123.456.789-00 já está em uso"}
                }
            }
        }
    }
)
async def pre_cadastro_responsavel(
    empresa_id: str,
    request: PreCadastroResponsavelRequest,
    current_user: dict = Depends(get_current_user),
    auth_use_case: AuthUseCase = Depends(get_auth_use_case)
):
    """Pré-cadastro de responsável pela empresa."""
    try:
        usuario, senha_temporaria = auth_use_case.pre_cadastro_responsavel(
            empresa_id=empresa_id,
            nome=request.nome,
            cpf=request.cpf,
            telefone=request.telefone,
            email=request.email
        )

        return PreCadastroResponse(
            message="Responsável pré-cadastrado com sucesso",
            usuario_id=usuario.id,
            login_temporario=request.cpf,
            senha_temporaria=senha_temporaria
        )
    except EmailEmUsoError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )
