
from database.banco.conexao import conectar


def cadastrar_produto(nome, preco, quantidade):

    conexao = None

    try:
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute(
            """
            SELECT id
            FROM dbo.produtos
            WHERE nome = ?
            """,
            (nome,)
        )

        produto_existente = cursor.fetchone()

        if produto_existente:
            return {
                "sucesso": False,
                "mensagem": "Este produto já está cadastrado.",
                "dados": None
            }

        cursor.execute(
            """
            INSERT INTO dbo.produtos (nome, preco, quantidade)
            VALUES (?, ?, ?)
            """,
            (nome, preco, quantidade)
        )

        conexao.commit()

        return {
            "sucesso": True,
            "mensagem": "Produto cadastrado com sucesso.",
            "dados": {
                "nome": nome,
                "preco": preco,
                "quantidade": quantidade
            }
        }

    except Exception as erro:
        if conexao:
            conexao.rollback()

        return {
            "sucesso": False,
            "mensagem": f"Erro ao cadastrar produto: {erro}",
            "dados": None
        }

    finally:
        if conexao:
            conexao.close()


def listar_produtos():

    conexao = None

    try:
        conexao = conectar()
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

        return {
            "sucesso": True,
            "mensagem": "Produtos consultados com sucesso.",
            "dados": produtos
        }

    except Exception as erro:
        return {
            "sucesso": False,
            "mensagem": f"Erro ao listar produtos: {erro}",
            "dados": None
        }

    finally:
        if conexao:
            conexao.close()


def atualizar_produto(id_produto, nome, preco, quantidade):

    conexao = None

    try:
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute(
            """
            UPDATE dbo.produtos
            SET nome = ?, preco = ?, quantidade = ?
            WHERE id = ?
            """,
            (nome, preco, quantidade, id_produto)
        )

        if cursor.rowcount == 0:
            return {
                "sucesso": False,
                "mensagem": "Produto não encontrado.",
                "dados": None
            }

        conexao.commit()

        return {
            "sucesso": True,
            "mensagem": "Produto atualizado com sucesso.",
            "dados": {
                "id": id_produto,
                "nome": nome,
                "preco": preco,
                "quantidade": quantidade
            }
        }

    except Exception as erro:
        if conexao:
            conexao.rollback()

        return {
            "sucesso": False,
            "mensagem": f"Erro ao atualizar produto: {erro}",
            "dados": None
        }

    finally:
        if conexao:
            conexao.close()


def excluir_produto(id_produto):

    conexao = None

    try:
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute(
            """
            DELETE FROM dbo.produtos
            WHERE id = ?
            """,
            (id_produto,)
        )

        if cursor.rowcount == 0:
            return {
                "sucesso": False,
                "mensagem": "Produto não encontrado.",
                "dados": None
            }

        conexao.commit()

        return {
            "sucesso": True,
            "mensagem": "Produto excluído com sucesso.",
            "dados": {
                "id": id_produto
            }
        }

    except Exception as erro:
        if conexao:
            conexao.rollback()

        return {
            "sucesso": False,
            "mensagem": f"Erro ao excluir produto: {erro}",
            "dados": None
        }

    finally:
        if conexao:
            conexao.close()

