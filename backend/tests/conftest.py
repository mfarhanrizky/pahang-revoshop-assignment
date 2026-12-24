import os
import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

TEST_DB_NAME = os.getenv("TEST_DB_NAME", "revoshop_test_db")
if TEST_DB_NAME == "revoshop_db":
    raise RuntimeError("Jangan pakai revoshop_db untuk pytest!")

os.environ["DB_NAME"] = TEST_DB_NAME
os.environ.setdefault("JWT_SECRET_KEY", "test-secret-key-for-pytest-minimum-32-bytes")
os.environ["FLASK_DEBUG"] = "False"

import pytest
from werkzeug.security import generate_password_hash
from flask_jwt_extended import create_access_token

from app import app as flask_app
from extensions import db
from models import User


@pytest.fixture
def app():
    flask_app.config["TESTING"] = True

    with flask_app.app_context():
        assert db.engine.url.database == TEST_DB_NAME
        db.create_all()
        yield flask_app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


def _make_auth_headers(name, email, role):
    user = User(
        name=name,
        email=email,
        password_hash=generate_password_hash("password123"),
        role=role,
    )
    db.session.add(user)
    db.session.commit()

    token = create_access_token(
        identity=str(user.id),
        additional_claims={"role": user.role},
    )
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def admin_headers(app):
    return _make_auth_headers("Admin Test", "admin@test.com", "admin")


@pytest.fixture
def customer_headers(app):
    return _make_auth_headers("Customer Test", "customer@test.com", "customer")