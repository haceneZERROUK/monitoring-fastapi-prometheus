"""Modèles de données SQLModel"""
from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime


class ItemBase(SQLModel):
    """Modèle de base pour un Item"""
    nom: str = Field(max_length=100)
    prix: float = Field(gt=0)


class Item(ItemBase, table=True):
    """Modèle de table pour la base de données"""
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.now)


class ItemCreate(ItemBase):
    """Schéma pour créer un item"""
    pass


class ItemUpdate(SQLModel):
    """Schéma pour mettre à jour un item"""
    nom: Optional[str] = None
    prix: Optional[float] = None


class ItemResponse(ItemBase):
    """Schéma de réponse"""
    id: int
    created_at: datetime
