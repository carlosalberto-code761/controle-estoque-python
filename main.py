
from produtos.servico import (
    cadastrar_produto,
    listar_produtos,
    atualizar_produto,
    excluir_produto
)

print("=== SISTEMA DE CONTROLE DE ESTOQUE ===")

while True:

    print("\n===== MENU PRINCIPAL =====")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Atualizar produto")
    print("4 - Excluir produto")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":

        print("\n=== CADASTRAR PRODUTO ===")

        nome = input("Nome do produto: ")
        preco = float(input("Preço do produto: "))
        quantidade = int(input("Quantidade: "))

        resposta = cadastrar_produto(nome, preco, quantidade)

        print("\n" + resposta["mensagem"])

    elif opcao == "2":

        print("\n=== LISTA DE PRODUTOS ===")

        resposta = listar_produtos()

        print("\n" + resposta["mensagem"])

        if resposta["sucesso"]:

            produtos = resposta["dados"]

            if not produtos:
                print("Nenhum produto cadastrado.")

            else:
                for produto in produtos:
                    print("----------------------")
                    print("ID:", produto["id"])
                    print("Nome:", produto["nome"])
                    print("Preço:", produto["preco"])
                    print("Quantidade:", produto["quantidade"])

    elif opcao == "3":

        print("\n=== ATUALIZAR PRODUTO ===")

        id_produto = int(input("Digite o ID do produto: "))
        nome = input("Novo nome: ")
        preco = float(input("Novo preço: "))
        quantidade = int(input("Nova quantidade: "))

        resposta = atualizar_produto(
            id_produto,
            nome,
            preco,
            quantidade
        )

        print("\n" + resposta["mensagem"])

    elif opcao == "4":

        print("\n=== EXCLUIR PRODUTO ===")

        id_produto = int(input("Digite o ID do produto: "))

        confirmacao = input(
            "Tem certeza que deseja excluir este produto? (S/N): "
        )

        if confirmacao.upper() == "S":

            resposta = excluir_produto(id_produto)

            print("\n" + resposta["mensagem"])

        else:
            print("\nExclusão cancelada.")

    elif opcao == "5":

        print("\nEncerrando o sistema...")
        break

    else:
        print("\nOpção inválida. Tente novamente.")



