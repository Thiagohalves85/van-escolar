"""Services de autenticação."""
from datetime import datetime, timedelta
from typing import Optional, Tuple
from jose import jwt, JWTError
import bcrypt

from app.models.auth_models import Usuario, Perfil, RefreshToken
from app.models.enums import TipoUsuario
from app.repositories.auth_repositories import (
    UsuarioRepository, PerfilRepository, RefreshTokenRepository
)
from app.config.settings import Settings

# Erros de autenticação
class EmailEmUsoError(Exception):
    """Erro quando email já está em uso."""
    pass


class CredenciaisInvalidasError(Exception):
    """Erro quando credenciais são inválidas."""
    pass


class RefreshTokenInvalidoError(Exception):
    """Erro quando refresh token é inválido."""
    pass


class UsuarioNaoEncontradoError(Exception):
    """Erro quando usuário não é encontrado."""
    pass


class AuthUseCase:
    """Caso de uso de autenticação."""
    
    def __init__(
        self,
        usuario_repo: UsuarioRepository,
        perfil_repo: PerfilRepository,
        refresh_token_repo: RefreshTokenRepository,
        settings: Settings
    ):
        self.usuario_repo = usuario_repo
        self.perfil_repo = perfil_repo
        self.refresh_token_repo = refresh_token_repo
        self.settings = settings
    
    def _hash_password(self, password: str) -> str:
        """Gera hash da senha usando bcrypt."""
        return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    
    def _verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """Verifica se senha corresponde ao hash."""
        try:
            return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))
        except Exception:
            return False
    
    def _generate_uuid(self) -> str:
        """Gera UUID."""
        import uuid
        return str(uuid.uuid4())
    
    def register(
        self,
        email: str,
        senha: str,
        tipo_usuario: TipoUsuario
    ) -> Usuario:
        """Registra um novo usuário."""
        # Verificar se email existe
        existing_user = self.usuario_repo.get_by_email(email)
        if existing_user:
            raise EmailEmUsoError(f"Email {email} já está em uso")
        
        # Criar hash da senha
        hashed_password = self._hash_password(senha)
        
        # Criar usuário
        usuario = Usuario(
            id=self._generate_uuid(),
            email=email,
            senha_hash=hashed_password,
            ativo=True,
            tipo_usuario=tipo_usuario,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        self.usuario_repo.create(usuario)
        
        # Criar perfil
        perfil = Perfil(
            id=self._generate_uuid(),
            usuario_id=usuario.id,
            created_at=datetime.utcnow()
        )
        self.perfil_repo.create(perfil)
        
        return usuario
    
    def login(self, login: str, senha: str) -> Tuple[str, str, int, str, TipoUsuario, bool]:
        """
        Realiza login do usuário.
        Retorna: (access_token, refresh_token, expires_in, usuario_id, tipo_usuario, primeiro_acesso)
        """
        # Buscar usuário por email ou CPF/CNPJ
        usuario = self.usuario_repo.get_by_email_or_cpf_cnpj(login)
        if not usuario or not usuario.ativo:
            raise CredenciaisInvalidasError("Credenciais inválidas")

        # Verificar senha
        if not self._verify_password(senha, usuario.senha_hash):
            raise CredenciaisInvalidasError("Credenciais inválidas")

        # Gerar access token
        access_expire = timedelta(minutes=self.settings.access_token_expire_minutes)
        expire = datetime.utcnow() + access_expire
        to_encode = {
            "sub": usuario.id,
            "email": usuario.email,
            "tipo_usuario": usuario.tipo_usuario,
            "exp": expire
        }
        access_token = jwt.encode(
            to_encode,
            self.settings.jwt_secret,
            algorithm=self.settings.jwt_algorithm
        )

        # Gerar refresh token
        refresh_expire = timedelta(days=self.settings.refresh_token_expire_days)
        refresh_token_str = self._generate_uuid()
        refresh_token = RefreshToken(
            id=self._generate_uuid(),
            usuario_id=usuario.id,
            token=refresh_token_str,
            expires_at=datetime.utcnow() + refresh_expire,
            revoked=False,
            created_at=datetime.utcnow()
        )
        self.refresh_token_repo.create(refresh_token)

        return (
            access_token,
            refresh_token_str,
            int(access_expire.total_seconds()),
            usuario.id,
            usuario.tipo_usuario,
            usuario.primeiro_acesso
        )
    
    def refresh_access_token(
        self,
        refresh_token_str: str
    ) -> Tuple[str, str, int, str, TipoUsuario]:
        """
        Renova access token usando refresh token.
        Retorna: (access_token, new_refresh_token, expires_in, usuario_id, tipo_usuario)
        """
        # Buscar refresh token
        rt = self.refresh_token_repo.get_by_token(refresh_token_str)
        if not rt or rt.revoked or datetime.utcnow() > rt.expires_at:
            raise RefreshTokenInvalidoError("Refresh token inválido ou expirado")
        
        # Buscar usuário
        usuario = self.usuario_repo.get_by_id(rt.usuario_id)
        if not usuario:
            raise UsuarioNaoEncontradoError("Usuário não encontrado")
        
        # Revogar token antigo
        self.refresh_token_repo.revoke(refresh_token_str)
        
        # Gerar novo access token
        access_expire = timedelta(minutes=self.settings.access_token_expire_minutes)
        expire = datetime.utcnow() + access_expire
        to_encode = {
            "sub": usuario.id,
            "email": usuario.email,
            "tipo_usuario": usuario.tipo_usuario,
            "exp": expire
        }
        access_token = jwt.encode(
            to_encode,
            self.settings.jwt_secret,
            algorithm=self.settings.jwt_algorithm
        )
        
        # Gerar novo refresh token
        refresh_expire = timedelta(days=self.settings.refresh_token_expire_days)
        new_refresh_token_str = self._generate_uuid()
        new_rt = RefreshToken(
            id=self._generate_uuid(),
            usuario_id=usuario.id,
            token=new_refresh_token_str,
            expires_at=datetime.utcnow() + refresh_expire,
            revoked=False,
            created_at=datetime.utcnow()
        )
        self.refresh_token_repo.create(new_rt)
        
        return (
            access_token,
            new_refresh_token_str,
            int(access_expire.total_seconds()),
            usuario.id,
            usuario.tipo_usuario
        )
    
    def get_usuario_by_id(self, id: str) -> Optional[Usuario]:
        """Busca usuário por ID."""
        return self.usuario_repo.get_by_id(id)

    def get_perfil_by_usuario_id(self, usuario_id: str) -> Optional[Perfil]:
        """Busca perfil por ID do usuário."""
        return self.perfil_repo.get_by_usuario_id(usuario_id)

    def change_password(
        self,
        usuario_id: str,
        senha_atual: str,
        nova_senha: str
    ) -> bool:
        """
        Altera a senha do usuário (primeiro acesso).
        """
        # Buscar usuário
        usuario = self.usuario_repo.get_by_id(usuario_id)
        if not usuario:
            raise UsuarioNaoEncontradoError("Usuário não encontrado")

        # Verificar senha atual
        if not self._verify_password(senha_atual, usuario.senha_hash):
            raise CredenciaisInvalidasError("Senha atual inválida")

        # Gerar hash da nova senha
        hashed_password = self._hash_password(nova_senha)

        # Atualizar senha
        return self.usuario_repo.update_password(usuario_id, hashed_password)

    def pre_cadastro_motorista(
        self,
        empresa_id: str,
        nome: str,
        cpf: str,
        cnh: str,
        telefone: str,
        email: Optional[str] = None
    ) -> Tuple[Usuario, str]:
        """
        Faz pré-cadastro de motorista pela empresa.
        Retorna: (usuario, senha_temporaria)
        """
        # Verificar se CPF já existe
        existing_user = self.usuario_repo.get_by_cpf_cnpj(cpf)
        if existing_user:
            raise EmailEmUsoError(f"CPF {cpf} já está em uso")

        # Senha temporária padrão
        senha_temporaria = "Senha@123"

        # Criar hash da senha temporária
        hashed_password = self._hash_password(senha_temporaria)

        # Criar usuário com primeiro_acesso=True
        usuario = Usuario(
            id=self._generate_uuid(),
            email=email or f"motorista_{cpf}@temp.vanescolar.com",
            cpf_cnpj=cpf,
            senha_hash=hashed_password,
            ativo=True,
            tipo_usuario=TipoUsuario.MOTORISTA,
            primeiro_acesso=True,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        self.usuario_repo.create(usuario)

        # Criar perfil
        perfil = Perfil(
            id=self._generate_uuid(),
            usuario_id=usuario.id,
            empresa_id=empresa_id,
            motorista_id=self._generate_uuid(),  # ID do motorista (será criado no domínio)
            created_at=datetime.utcnow()
        )
        self.perfil_repo.create(perfil)

        return (usuario, senha_temporaria)

    def pre_cadastro_responsavel(
        self,
        empresa_id: str,
        nome: str,
        cpf: str,
        telefone: str,
        email: Optional[str] = None
    ) -> Tuple[Usuario, str]:
        """
        Faz pré-cadastro de responsável pela empresa.
        Retorna: (usuario, senha_temporaria)
        """
        # Verificar se CPF já existe
        existing_user = self.usuario_repo.get_by_cpf_cnpj(cpf)
        if existing_user:
            raise EmailEmUsoError(f"CPF {cpf} já está em uso")

        # Senha temporária padrão
        senha_temporaria = "Senha@123"

        # Criar hash da senha temporária
        hashed_password = self._hash_password(senha_temporaria)

        # Criar usuário com primeiro_acesso=True
        usuario = Usuario(
            id=self._generate_uuid(),
            email=email or f"responsavel_{cpf}@temp.vanescolar.com",
            cpf_cnpj=cpf,
            senha_hash=hashed_password,
            ativo=True,
            tipo_usuario=TipoUsuario.RESPONSAVEL,
            primeiro_acesso=True,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        self.usuario_repo.create(usuario)

        # Criar perfil
        perfil = Perfil(
            id=self._generate_uuid(),
            usuario_id=usuario.id,
            empresa_id=empresa_id,
            responsavel_id=self._generate_uuid(),  # ID do responsável (será criado no domínio)
            created_at=datetime.utcnow()
        )
        self.perfil_repo.create(perfil)

        return (usuario, senha_temporaria)
