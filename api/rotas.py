
from fastapi import APIRouter
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse

from api.schemas import ProdutoCriacao, ProdutoAtualizacao
from produtos.servico import (
    cadastrar_produto,
    listar_produtos,
    atualizar_produto,
    excluir_produto
)


router = APIRouter(
    prefix="/produtos",
    tags=["Produtos"]
)


def responder(resultado):
    status_code = 200

    mensagem = resultado.get("mensagem", "").lower()

    if "não encontrado" in mensagem:
        status_code = 404

    elif "já está cadastrado" in mensagem or "já existe outro produto" in mensagem:
        status_code = 409

    return JSONResponse(
        status_code=status_code,
        content=jsonable_encoder(resultado)
    )


@router.get("/")
def consultar_produtos():
    return responder(listar_produtos())


@router.post("/")
def cadastrar(novo_produto: ProdutoCriacao):
    resultado = cadastrar_produto(
        novo_produto.nome,
        novo_produto.preco,
        novo_produto.quantidade
    )

    return responder(resultado)


@router.put("/{id_produto}")
def atualizar(id_produto: int, produto: ProdutoAtualizacao):
    resultado = atualizar_produto(
        id_produto,
        produto.nome,
        produto.preco,
        produto.quantidade
    )

    return responder(resultado)


@router.delete("/{id_produto}")
def excluir(id_produto: int):
    resultado = excluir_produto(id_produto)

    return responder(resultado)

