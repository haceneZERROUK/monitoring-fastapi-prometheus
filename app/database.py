"""Configuration de la base de données"""
from sqlmodel import create_engine, Session
import os

# URL de connexion PostgreSQL
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@db:5432/items_db"
)

# Créer le moteur de base de données
engine = create_engine(DATABASE_URL, echo=True)


def get_session():
    """Dépendance pour obtenir une session de base de données"""
    with Session(engine) as session:
        yield session
