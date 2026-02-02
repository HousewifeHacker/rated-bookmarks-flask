import pytest

from app import create_app
from app.extensions import db
from app.config import UnitTestConfig

@pytest.fixture(scope="function")
def app():
    app = create_app(UnitTestConfig)

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def session(app):
    return db.session