from sqlmodel import create_engine, SQLModel, Session
import os
from dotenv import load_dotenv

# Cargar variables de entorno desde .env
load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")

if not all([DB_USER, DB_HOST, DB_PORT, DB_NAME]):
    raise ValueError("⚠️ Variables de entorno de la base de datos incompletas")

# Conexión a MySQL (usa pymysql)
url_connection = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
engine = create_engine(url_connection, echo=True)  # echo=True muestra las consultas en consola

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_db():
    with Session(engine) as session:
        yield session
