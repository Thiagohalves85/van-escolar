"""Enums do domínio."""
from enum import Enum


class TipoUsuario(str, Enum):
    """Tipos de usuários suportados."""
    EMPRESA = "EMPRESA"
    MOTORISTA = "MOTORISTA"
    RESPONSAVEL = "RESPONSAVEL"


class TipoNotificacao(str, Enum):
    """Tipos de notificação."""
    BUSCA = "BUSCA"
    ENTREGA = "ENTREGA"
    IMPREVISTO = "IMPREVISTO"
    CANCELAMENTO_DIA = "CANCELAMENTO_DIA"
    MENSAGEM = "MENSAGEM"


class CanalNotificacao(str, Enum):
    """Canais de notificação."""
    APP = "APP"
    EMAIL = "EMAIL"
    PUSH = "PUSH"


class TipoVinculo(str, Enum):
    """Tipos de vínculo."""
    PRINCIPAL = "PRINCIPAL"
    SECUNDARIO = "SECUNDARIO"
