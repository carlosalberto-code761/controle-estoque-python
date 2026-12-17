
from produtos.repositorio import (
    cadastrar_produto as cadastrar_no_banco,
    listar_produtos as listar_do_banco,
    atualizar_produto as atualizar_no_banco,
    excluir_produto as excluir_do_banco
)


def cadastrar_produto(nome, preco, quantidade):

    return cadastrar_no_banco(nome, preco, quantidade)


def listar_produtos():

    return listar_do_banco()


def atualizar_produto(id_produto, nome, preco, quantidade):

    return atualizar_no_banco(
        id_produto,
        nome,
        preco,
        quantidade
    )


def excluir_produto(id_produto):

    return excluir_do_banco(id_produto)

