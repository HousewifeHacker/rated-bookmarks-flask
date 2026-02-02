import os

class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "postgresql://postgres:postgres@db:5432/bookmarks"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False


class UnitTestConfig(Config):
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    TESTING = True


class IntegrationTestConfig(Config):
    TESTING = True