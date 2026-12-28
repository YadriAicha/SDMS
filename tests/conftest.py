
import os
from app.modules.utilisateurs.model import Utilisateur
from app.core.security import hash_password

# Configurer SQLite avant les imports de l'application
os.environ["TEST_DATABASE_URL"] = "sqlite:///./test.db"

import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.core.database import Base, get_db

# Base de données SQLite en mémoire
SQLALCHEMY_DATABASE_URL = "sqlite://"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture
def client():

    Base.metadata.create_all(bind=engine)

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()

    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def admin_token(client):
    # Créer un gestionnaire dans la base de test
    db = TestingSessionLocal()

    admin = Utilisateur(
        email="admin@test.com",
        password_hash=hash_password("Admin123"),
        role="GESTIONNAIRE"
    )

    db.add(admin)
    db.commit()
    db.close()

    # Se connecter pour récupérer le token JWT
    response = client.post(
        "/auth/login",
        data={
            "username": "admin@test.com",
            "password": "Admin123"
        }
    )

    assert response.status_code == 200

    return response.json()["access_token"]