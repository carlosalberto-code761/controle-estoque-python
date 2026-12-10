
from produtos.servico import cadastrar_produto, listar_produtos

print("=== SISTEMA DE CONTROLE DE ESTOQUE ===")

produtos = []

while True:

    print("\n===== MENU PRINCIPAL =====")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Atualizar produto")
    print("4 - Excluir produto")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    # CADASTRAR PRODUTO
    if opcao == "1":

        print("\n=== CADASTRO DE PRODUTO ===")

        nome = input("Nome do produto: ")
        preco = float(input("Preço do produto: "))
        quantidade = int(input("Quantidade em estoque: "))

        cadastrar_produto(produtos, nome, preco, quantidade)

        print("\nProduto cadastrado com sucesso!")

    # LISTAR PRODUTOS
    elif opcao == "2":

        print("\n=== LISTA DE PRODUTOS ===")

        if len(produtos) == 0:
            print("Nenhum produto cadastrado.")

        else:
            listar_produtos(produtos)

    # ATUALIZAR PRODUTO
    elif opcao == "3":

        print("\n=== ATUALIZAR PRODUTO ===")

        nome_busca = input("Digite o nome do produto: ")

        encontrado = False

        for produto in produtos:

            if produto["nome"] == nome_busca:

                novo_preco = float(input("Digite o novo preço: "))
                nova_quantidade = int(input("Digite a nova quantidade: "))

                produto["preco"] = novo_preco
                produto["quantidade"] = nova_quantidade

                print("\nProduto atualizado com sucesso!")

                encontrado = True
                break

        if encontrado == False:
            print("Produto não encontrado.")

    # EXCLUIR PRODUTO
    elif opcao == "4":

        print("\n=== EXCLUIR PRODUTO ===")

        nome_busca = input("Digite o nome do produto que deseja excluir: ")

        encontrado = False

        for produto in produtos:

            if produto["nome"] == nome_busca:

                produtos.remove(produto)

                print("\nProduto excluído com sucesso!")

                encontrado = True
                break

        if encontrado == False:
            print("Produto não encontrado.")

    # SAIR DO SISTEMA
    elif opcao == "5":

        print("\nEncerrando o sistema...")
        break

    else:
        print("\nOpção inválida! Tente novamente.")
