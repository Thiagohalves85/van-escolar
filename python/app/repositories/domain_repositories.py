"""Repositories das entidades de domínio."""
from sqlalchemy.orm import Session
from sqlalchemy import select
from typing import List, Optional

from app.models.domain_models import (
    Responsavel, Crianca, Motorista, Empresa, Van,
    VinculoResponsavelCrianca, VinculoVanCrianca
)


class ResponsavelRepository:
    """Repositório de Responsável."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create(self, responsavel: Responsavel) -> Responsavel:
        """Cria um novo responsável."""
        self.db.add(responsavel)
        self.db.commit()
        self.db.refresh(responsavel)
        return responsavel
    
    def get_by_id(self, id: str) -> Optional[Responsavel]:
        """Busca responsável por ID."""
        stmt = select(Responsavel).where(Responsavel.id == id)
        return self.db.execute(stmt).scalars().first()


class CriancaRepository:
    """Repositório de Criança."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create(self, crianca: Crianca) -> Crianca:
        """Cria uma nova criança."""
        self.db.add(crianca)
        self.db.commit()
        self.db.refresh(crianca)
        return crianca
    
    def get_by_id(self, id: str) -> Optional[Crianca]:
        """Busca criança por ID."""
        stmt = select(Crianca).where(Crianca.id == id)
        return self.db.execute(stmt).scalars().first()
    
    def get_by_responsavel(self, responsavel_id: str) -> List[Crianca]:
        """Busca crianças por responsável."""
        stmt = (
            select(Crianca)
            .join(VinculoResponsavelCrianca, Crianca.id == VinculoResponsavelCrianca.crianca_id)
            .where(VinculoResponsavelCrianca.responsavel_id == responsavel_id)
        )
        return list(self.db.execute(stmt).scalars().all())
    
    def get_by_van(self, van_id: str) -> List[Crianca]:
        """Busca crianças por van."""
        stmt = (
            select(Crianca)
            .join(VinculoVanCrianca, Crianca.id == VinculoVanCrianca.crianca_id)
            .where(VinculoVanCrianca.van_id == van_id, VinculoVanCrianca.ativa == True)
        )
        return list(self.db.execute(stmt).scalars().all())


class VinculoResponsavelCriancaRepository:
    """Repositório de Vínculo Responsável-Criança."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create(self, vinculo: VinculoResponsavelCrianca) -> VinculoResponsavelCrianca:
        """Cria um novo vínculo."""
        self.db.add(vinculo)
        self.db.commit()
        self.db.refresh(vinculo)
        return vinculo


class MotoristaRepository:
    """Repositório de Motorista."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create(self, motorista: Motorista) -> Motorista:
        """Cria um novo motorista."""
        self.db.add(motorista)
        self.db.commit()
        self.db.refresh(motorista)
        return motorista
    
    def get_by_id(self, id: str) -> Optional[Motorista]:
        """Busca motorista por ID."""
        stmt = select(Motorista).where(Motorista.id == id)
        return self.db.execute(stmt).scalars().first()
    
    def get_by_empresa(self, empresa_id: str) -> List[Motorista]:
        """Busca motoristas por empresa."""
        stmt = select(Motorista).where(Motorista.empresa_id == empresa_id)
        return list(self.db.execute(stmt).scalars().all())


class EmpresaRepository:
    """Repositório de Empresa."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create(self, empresa: Empresa) -> Empresa:
        """Cria uma nova empresa."""
        self.db.add(empresa)
        self.db.commit()
        self.db.refresh(empresa)
        return empresa
    
    def get_by_id(self, id: str) -> Optional[Empresa]:
        """Busca empresa por ID."""
        stmt = select(Empresa).where(Empresa.id == id)
        return self.db.execute(stmt).scalars().first()


class VanRepository:
    """Repositório de Van."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create(self, van: Van) -> Van:
        """Cria uma nova van."""
        self.db.add(van)
        self.db.commit()
        self.db.refresh(van)
        return van
    
    def get_by_id(self, id: str) -> Optional[Van]:
        """Busca van por ID."""
        stmt = select(Van).where(Van.id == id)
        return self.db.execute(stmt).scalars().first()
    
    def update_motorista(self, van_id: str, motorista_id: str) -> bool:
        """Atualiza o motorista da van."""
        van = self.get_by_id(van_id)
        if van:
            van.motorista_id = motorista_id
            self.db.commit()
            self.db.refresh(van)
            return True
        return False
    
    def get_by_empresa(self, empresa_id: str) -> List[Van]:
        """Busca vans por empresa."""
        stmt = select(Van).where(Van.empresa_id == empresa_id)
        return list(self.db.execute(stmt).scalars().all())


class VinculoVanCriancaRepository:
    """Repositório de Vínculo Van-Criança."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create(self, vinculo: VinculoVanCrianca) -> VinculoVanCrianca:
        """Cria um novo vínculo."""
        self.db.add(vinculo)
        self.db.commit()
        self.db.refresh(vinculo)
        return vinculo
    
    def delete(self, van_id: str, crianca_id: str) -> bool:
        """Remove um vínculo."""
        stmt = select(VinculoVanCrianca).where(
            VinculoVanCrianca.van_id == van_id,
            VinculoVanCrianca.crianca_id == crianca_id
        )
        vinculo = self.db.execute(stmt).scalars().first()
        if vinculo:
            self.db.delete(vinculo)
            self.db.commit()
            return True
        return False
