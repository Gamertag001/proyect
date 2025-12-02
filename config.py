import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "hola123")


class DevelopmentConfig(Config):
    DEBUG = True
    PG_HOST = os.environ.get("PGHOST", "localhost")
    PG_USER = os.environ.get("PGUSER", "postgres")
    PG_PASSWORD = os.environ.get("PGPASSWORD", "erickgarc24")
    PG_DB = os.environ.get("PGDATABASE", "proyecto_donaciones")
    PG_PORT = int(os.environ.get("PGPORT", "5432"))


class ProductionConfig(Config):
    DEBUG = False
    PG_HOST = os.environ.get("PGHOST", "localhost")
    PG_USER = os.environ.get("PGUSER", "postgres")
    PG_PASSWORD = os.environ.get("PGPASSWORD", "erickgarc24")
    PG_DB = os.environ.get("PGDATABASE", "proyecto_donaciones")
    PG_PORT = int(os.environ.get("PGPORT", "5432"))


config = {
    "development": DevelopmentConfig,
    "production": ProductionConfig
}
