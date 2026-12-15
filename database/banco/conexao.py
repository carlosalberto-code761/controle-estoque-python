
import pyodbc


def conectar():

    conexao = pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=.\\SQLEXPRESS;"
        "DATABASE=controle_estoque;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

    return conexao
