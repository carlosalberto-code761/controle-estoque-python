
def cadastrar_produto(produtos, nome, preco, quantidade):

    produto = {
        "nome": nome,
        "preco": preco,
        "quantidade": quantidade
    }

    produtos.append(produto)

    return produto


def listar_produtos(produtos):

    for produto in produtos:
        print("Nome:", produto["nome"])
        print("Preço:", produto["preco"])
        print("Quantidade:", produto["quantidade"])
        print("----------------------")


def atualizar_produto(produtos, nome_busca, novo_preco, nova_quantidade):

    for produto in produtos:

        if produto["nome"] == nome_busca:

            produto["preco"] = novo_preco
            produto["quantidade"] = nova_quantidade

            return True

    return False


def excluir_produto(produtos, nome_busca):

    for produto in produtos:

        if produto["nome"] == nome_busca:

            produtos.remove(produto)

            return True

    return False
