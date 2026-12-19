
from database.banco.conexao import criar_sessao
from produtos.modelo import Produto


def cadastrar_produto(nome, preco, quantidade):

    sessao = None

    try:
        sessao = criar_sessao()

        produto_existente = sessao.query(Produto).filter(
            Produto.nome == nome
        ).first()

        if produto_existente:
            return {
                "sucesso": False,
                "mensagem": "Este produto já está cadastrado.",
                "dados": None
            }

        novo_produto = Produto(
            nome=nome,
            preco=preco,
            quantidade=quantidade
        )

        sessao.add(novo_produto)
        sessao.commit()
        sessao.refresh(novo_produto)

        return {
            "sucesso": True,
            "mensagem": "Produto cadastrado com sucesso.",
            "dados": {
                "id": novo_produto.id,
                "nome": novo_produto.nome,
                "preco": float(novo_produto.preco),
                "quantidade": novo_produto.quantidade
            }
        }

    except Exception as erro:
        if sessao:
            sessao.rollback()

        return {
            "sucesso": False,
            "mensagem": f"Erro ao cadastrar produto: {erro}",
            "dados": None
        }

    finally:
        if sessao:
            sessao.close()


def listar_produtos():

    sessao = None

    try:
        sessao = criar_sessao()

        produtos = sessao.query(Produto).order_by(Produto.id).all()

        lista_produtos = []

        for produto in produtos:
            lista_produtos.append({
                "id": produto.id,
                "nome": produto.nome,
                "preco": float(produto.preco),
                "quantidade": produto.quantidade
            })

        return {
            "sucesso": True,
            "mensagem": "Produtos consultados com sucesso.",
            "dados": lista_produtos
        }

    except Exception as erro:
        return {
            "sucesso": False,
            "mensagem": f"Erro ao listar produtos: {erro}",
            "dados": None
        }

    finally:
        if sessao:
            sessao.close()


def atualizar_produto(id_produto, nome, preco, quantidade):

    sessao = None

    try:
        sessao = criar_sessao()

        produto = sessao.query(Produto).filter(
            Produto.id == id_produto
        ).first()

        if not produto:
            return {
                "sucesso": False,
                "mensagem": "Produto não encontrado.",
                "dados": None
            }

        outro_produto = sessao.query(Produto).filter(
            Produto.nome == nome,
            Produto.id != id_produto
        ).first()

        if outro_produto:
            return {
                "sucesso": False,
                "mensagem": "Já existe outro produto com esse nome.",
                "dados": None
            }

        produto.nome = nome
        produto.preco = preco
        produto.quantidade = quantidade

        sessao.commit()
        sessao.refresh(produto)

        return {
            "sucesso": True,
            "mensagem": "Produto atualizado com sucesso.",
            "dados": {
                "id": produto.id,
                "nome": produto.nome,
                "preco": float(produto.preco),
                "quantidade": produto.quantidade
            }
        }

    except Exception as erro:
        if sessao:
            sessao.rollback()

        return {
            "sucesso": False,
            "mensagem": f"Erro ao atualizar produto: {erro}",
            "dados": None
        }

    finally:
        if sessao:
            sessao.close()


def excluir_produto(id_produto):

    sessao = None

    try:
        sessao = criar_sessao()

        produto = sessao.query(Produto).filter(
            Produto.id == id_produto
        ).first()

        if not produto:
            return {
                "sucesso": False,
                "mensagem": "Produto não encontrado.",
                "dados": None
            }

        dados_produto = {
            "id": produto.id,
            "nome": produto.nome
        }

        sessao.delete(produto)
        sessao.commit()

        return {
            "sucesso": True,
            "mensagem": "Produto excluído com sucesso.",
            "dados": dados_produto
        }

    except Exception as erro:
        if sessao:
            sessao.rollback()

        return {
            "sucesso": False,
            "mensagem": f"Erro ao excluir produto: {erro}",
            "dados": None
        }

    finally:
        if sessao:
            sessao.close()


