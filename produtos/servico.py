def cadastrar_produto(produtos, nome, preco, quantidade):
    def listar_produtos(produtos):

    for produto in produtos:
        print("Nome:", produto["nome"])
        print("Preço:", produto["preco"])
        print("Quantidade:", produto["quantidade"])
        print("----------------------")

    produto = {
        "nome": nome,
        "preco": preco,
        "quantidade": quantidade
    }

    produtos.append(produto)

    return produto