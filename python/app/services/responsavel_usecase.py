"""Services de responsável."""
from datetime import datetime
from typing import List, Optional

from app.models.domain_models import Responsavel, Crianca, VinculoResponsavelCrianca
from app.models.notificacao_models import Notificacao
from app.models.enums import TipoVinculo, TipoNotificacao, CanalNotificacao
from app.repositories.domain_repositories import (
    ResponsavelRepository,
    CriancaRepository,
    VinculoResponsavelCriancaRepository
)
from app.repositories.notificacao_repository import NotificacaoRepository


class ResponsavelUseCase:
    """Caso de uso de Responsável."""
    
    def __init__(
        self,
        responsavel_repo: ResponsavelRepository,
        crianca_repo: CriancaRepository,
        vinculo_resp_cria_repo: VinculoResponsavelCriancaRepository,
        notificacao_repo: NotificacaoRepository
    ):
        self.responsavel_repo = responsavel_repo
        self.crianca_repo = crianca_repo
        self.vinculo_resp_cria_repo = vinculo_resp_cria_repo
        self.notificacao_repo = notificacao_repo
    
    def _generate_uuid(self) -> str:
        """Gera UUID."""
        import uuid
        return str(uuid.uuid4())
    
    def cadastrar_responsavel(
        self,
        nome: str,
        cpf: str,
        telefone: str,
        email: str
    ) -> Responsavel:
        """Cadastra um novo responsável."""
        responsavel = Responsavel(
            id=self._generate_uuid(),
            nome=nome,
            cpf=cpf,
            telefone=telefone,
            email=email,
            ativo=True,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        return self.responsavel_repo.create(responsavel)
    
    def cadastrar_crianca(
        self,
        responsavel_id: str,
        nome: str,
        data_nascimento: datetime,
        escola: Optional[str],
        serie: Optional[str]
    ) -> Crianca:
        """Cadastra uma nova criança."""
        crianca = Crianca(
            id=self._generate_uuid(),
            nome=nome,
            data_nascimento=data_nascimento,
            escola=escola,
            serie=serie,
            responsavel_principal_id=responsavel_id,
            ativa=True,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        self.crianca_repo.create(crianca)
        
        # Criar vínculo
        vinculo = VinculoResponsavelCrianca(
            id=self._generate_uuid(),
            responsavel_id=responsavel_id,
            crianca_id=crianca.id,
            tipo_vinculo=TipoVinculo.PRINCIPAL,
            created_at=datetime.utcnow()
        )
        self.vinculo_resp_cria_repo.create(vinculo)
        
        return crianca
    
    def listar_criancas(self, responsavel_id: str) -> List[Crianca]:
        """Lista crianças de um responsável."""
        return self.crianca_repo.get_by_responsavel(responsavel_id)
    
    def cancelar_transporte_dia(
        self,
        responsavel_id: str,
        crianca_id: str,
        motorista_id: str,
        data: str
    ) -> Notificacao:
        """Cancela transporte para um dia específico."""
        notificacao = Notificacao(
            id=self._generate_uuid(),
            tipo=TipoNotificacao.CANCELAMENTO_DIA,
            mensagem=f"O responsável cancelou o transporte da criança para a data: {data}",
            crianca_id=crianca_id,
            responsavel_id=responsavel_id,
            motorista_id=motorista_id,
            lida=False,
            canal=CanalNotificacao.APP,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        return self.notificacao_repo.create(notificacao)
