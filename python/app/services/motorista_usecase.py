"""Services de motorista."""
from datetime import datetime
from typing import List

from app.models.domain_models import Crianca
from app.models.notificacao_models import Notificacao
from app.models.enums import TipoNotificacao, CanalNotificacao
from app.repositories.domain_repositories import MotoristaRepository, CriancaRepository
from app.repositories.notificacao_repository import NotificacaoRepository


class MotoristaUseCase:
    """Caso de uso de Motorista."""
    
    def __init__(
        self,
        motorista_repo: MotoristaRepository,
        crianca_repo: CriancaRepository,
        notificacao_repo: NotificacaoRepository
    ):
        self.motorista_repo = motorista_repo
        self.crianca_repo = crianca_repo
        self.notificacao_repo = notificacao_repo
    
    def _generate_uuid(self) -> str:
        """Gera UUID."""
        import uuid
        return str(uuid.uuid4())
    
    def listar_criancas_da_van(
        self,
        motorista_id: str,
        van_id: str
    ) -> List[Crianca]:
        """Lista crianças da van."""
        return self.crianca_repo.get_by_van(van_id)
    
    def notificar_busca(
        self,
        motorista_id: str,
        crianca_id: str,
        responsavel_id: str
    ) -> Notificacao:
        """Notifica que van está indo buscar a criança."""
        notificacao = Notificacao(
            id=self._generate_uuid(),
            tipo=TipoNotificacao.BUSCA,
            mensagem="A van está a caminho para buscar a criança.",
            crianca_id=crianca_id,
            responsavel_id=responsavel_id,
            motorista_id=motorista_id,
            lida=False,
            canal=CanalNotificacao.PUSH,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        return self.notificacao_repo.create(notificacao)
    
    def notificar_entrega(
        self,
        motorista_id: str,
        crianca_id: str,
        responsavel_id: str
    ) -> Notificacao:
        """Notifica que criança foi entregue."""
        notificacao = Notificacao(
            id=self._generate_uuid(),
            tipo=TipoNotificacao.ENTREGA,
            mensagem="A criança foi entregue no destino.",
            crianca_id=crianca_id,
            responsavel_id=responsavel_id,
            motorista_id=motorista_id,
            lida=False,
            canal=CanalNotificacao.PUSH,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        return self.notificacao_repo.create(notificacao)
    
    def informar_imprevisto(
        self,
        motorista_id: str,
        responsavel_id: str,
        mensagem: str
    ) -> Notificacao:
        """Informa imprevisto de rota."""
        notificacao = Notificacao(
            id=self._generate_uuid(),
            tipo=TipoNotificacao.IMPREVISTO,
            mensagem=f"Imprevisto de rota: {mensagem}",
            responsavel_id=responsavel_id,
            motorista_id=motorista_id,
            lida=False,
            canal=CanalNotificacao.PUSH,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        return self.notificacao_repo.create(notificacao)
