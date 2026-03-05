"""Teste direto do auth_usecase."""
import sys
sys.path.insert(0, 'C:/Users/Usuario/Documents/projetos/go/van-escolar/python')

from app.config.settings import get_settings
from app.database.connection import SessionLocal
from app.repositories.auth_repositories import UsuarioRepository, PerfilRepository, RefreshTokenRepository
from app.services.auth_usecase import AuthUseCase
from app.models.enums import TipoUsuario
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

settings = get_settings()
print(f"Settings: driver={settings.db_driver}, dsn={settings.db_dsn}")

db = SessionLocal()
try:
    usuario_repo = UsuarioRepository(db)
    perfil_repo = PerfilRepository(db)
    refresh_token_repo = RefreshTokenRepository(db)
    auth_use_case = AuthUseCase(usuario_repo, perfil_repo, refresh_token_repo, settings)
    
    print("Criando usuário de teste...")
    usuario = auth_use_case.register(
        email="direct_test@email.com",
        senha="senha123",
        tipo_usuario=TipoUsuario.RESPONSAVEL
    )
    print(f"Usuário criado: {usuario.id}")
except Exception as e:
    import traceback
    print(f"Erro: {e}")
    traceback.print_exc()
finally:
    db.close()
