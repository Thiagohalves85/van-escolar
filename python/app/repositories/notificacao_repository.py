"""Repositório de notificações."""
from sqlalchemy.orm import Session
from sqlalchemy import select, or_
from typing import List, Optional

from app.models.notificacao_models import Notificacao


class NotificacaoRepository:
    """Repositório de Notificações."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create(self, notificacao: Notificacao) -> Notificacao:
        """Cria uma nova notificação."""
        self.db.add(notificacao)
        self.db.commit()
        self.db.refresh(notificacao)
        return notificacao
    
    def get_by_usuario(self, usuario_id: str, limit: int = 50, offset: int = 0) -> List[Notificacao]:
        """Busca notificações por usuário."""
        stmt = (
            select(Notificacao)
            .where(
                or_(
                    Notificacao.responsavel_id == usuario_id,
                    Notificacao.motorista_id == usuario_id,
                    Notificacao.empresa_id == usuario_id
                )
            )
            .order_by(Notificacao.created_at.desc())
            .offset(offset)
            .limit(limit)
        )
        return list(self.db.execute(stmt).scalars().all())
    
    def mark_as_read(self, id: str) -> bool:
        """Marca notificação como lida."""
        notificacao = self.get_by_id(id)
        if notificacao:
            notificacao.lida = True
            self.db.commit()
            return True
        return False
    
    def get_by_id(self, id: str) -> Optional[Notificacao]:
        """Busca notificação por ID."""
        stmt = select(Notificacao).where(Notificacao.id == id)
        return self.db.execute(stmt).scalars().first()
