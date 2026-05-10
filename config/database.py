from sqlalchemy import create_engine

DB_USER = "admin"
DB_PASSWORD = "admin123"
DB_HOST = "postgres"
DB_PORT = "5432"
DB_NAME = "dw_ceara_transparente"

engine = create_engine(
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)