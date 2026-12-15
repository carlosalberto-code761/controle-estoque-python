
from database.banco.conexao import conectar


def cadastrar_produto(nome, preco, quantidade):

    conexao = conectar()

    try:
        cursor = conexao.cursor()

        cursor.execute(
            """
            INSERT INTO dbo.produtos (nome, preco, quantidade)
            VALUES (?, ?, ?)
            """,
            (nome, preco, quantidade)
        )

        conexao.commit()

    finally:
        conexao.close()


def listar_produtos():

    conexao = conectar()

    try:
        cursor = conexao.cursor()

        cursor.execute(
            """
            SELECT id, nome, preco, quantidade
            FROM dbo.produtos
            ORDER BY id
            """
        )

        resultados = cursor.fetchall()

        produtos = []

        for linha in resultados:
            produto = {
                "id": linha[0],
                "nome": linha[1],
                "preco": float(linha[2]),
                "quantidade": linha[3]
            }

            produtos.append(produto)

        return produtos

    finally:
        conexao.close()


def atualizar_produto(id_produto, nome, preco, quantidade):

    conexao = conectar()

    try:
        cursor = conexao.cursor()

        cursor.execute(
            """
            UPDATE dbo.produtos
            SET nome = ?, preco = ?, quantidade = ?
            WHERE id = ?
            """,
            (nome, preco, quantidade, id_produto)
        )

        conexao.commit()

        return cursor.rowcount > 0

    finally:
        conexao.close()


def excluir_produto(id_produto):

    conexao = conectar()

    try:
        cursor = conexao.cursor()

        cursor.execute(
            """
            DELETE FROM dbo.produtos
            WHERE id = ?
            """,
            (id_produto,)
        )

        conexao.commit()

        return cursor.rowcount > 0

    finally:
        conexao.close()
