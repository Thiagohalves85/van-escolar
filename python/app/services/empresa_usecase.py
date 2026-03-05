"""Services de empresa."""
from datetime import datetime
from typing import List, Optional

from app.models.domain_models import Empresa, Van, VinculoVanCrianca
from app.models.notificacao_models import Notificacao
from app.models.enums import TipoNotificacao, CanalNotificacao
from app.repositories.domain_repositories import (
    EmpresaRepository,
    VanRepository,
    VinculoVanCriancaRepository
)
from app.repositories.notificacao_repository import NotificacaoRepository


class EmpresaUseCase:
    """Caso de uso de Empresa."""
    
    def __init__(
        self,
        empresa_repo: EmpresaRepository,
        van_repo: VanRepository,
        vinculo_van_cria_repo: VinculoVanCriancaRepository,
        notificacao_repo: NotificacaoRepository
    ):
        self.empresa_repo = empresa_repo
        self.van_repo = van_repo
        self.vinculo_van_cria_repo = vinculo_van_cria_repo
        self.notificacao_repo = notificacao_repo
    
    def _generate_uuid(self) -> str:
        """Gera UUID."""
        import uuid
        return str(uuid.uuid4())
    
    def cadastrar_van(
        self,
        empresa_id: str,
        placa: str,
        modelo: str,
        cor: str,
        capacidade: int
    ) -> Van:
        """Cadastra uma nova van."""
        van = Van(
            id=self._generate_uuid(),
            placa=placa,
            modelo=modelo,
            cor=cor,
            capacidade=capacidade,
            empresa_id=empresa_id,
            ativa=True,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        return self.van_repo.create(van)
    
    def vincular_motorista_a_van(
        self,
        empresa_id: str,
        van_id: str,
        motorista_id: str
    ) -> bool:
        """Vincula motorista à van."""
        return self.van_repo.update_motorista(van_id, motorista_id)
    
    def vincular_crianca_a_van(
        self,
        empresa_id: str,
        van_id: str,
        crianca_id: str
    ) -> VinculoVanCrianca:
        """Vincula criança à van."""
        vinculo = VinculoVanCrianca(
            id=self._generate_uuid(),
            van_id=van_id,
            crianca_id=crianca_id,
            ativa=True,
            created_at=datetime.utcnow()
        )
        return self.vinculo_van_cria_repo.create(vinculo)
    
    def enviar_notificacao_geral(
        self,
        empresa_id: str,
        mensagem: str,
        responsavel_id: Optional[str] = None,
        motorista_id: Optional[str] = None
    ) -> Notificacao:
        """Envia notificação geral."""
        notificacao = Notificacao(
            id=self._generate_uuid(),
            tipo=TipoNotificacao.MENSAGEM,
            mensagem=mensagem,
            empresa_id=empresa_id,
            responsavel_id=responsavel_id,
            motorista_id=motorista_id,
            lida=False,
            canal=CanalNotificacao.APP,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        return self.notificacao_repo.create(notificacao)
    
    def listar_vans(self, empresa_id: str) -> List[Van]:
        """Lista vans da empresa."""
        return self.van_repo.get_by_empresa(empresa_id)
