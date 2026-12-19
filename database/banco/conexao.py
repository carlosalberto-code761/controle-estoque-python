from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker


url = URL.create(
    "mssql+pyodbc",
    query={
        "odbc_connect": (
            "DRIVER={ODBC Driver 18 for SQL Server};"
            "SERVER=.\\SQLEXPRESS;"
            "DATABASE=controle_estoque;"
            "Trusted_Connection=yes;"
            "TrustServerCertificate=yes;"
        )
    }
)

engine = create_engine(url)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)


def conectar():

    conexao = engine.raw_connection()

    return conexao


def criar_sessao():

    sessao = SessionLocal()

    return sessao
