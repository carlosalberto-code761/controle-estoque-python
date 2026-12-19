from decimal import Decimal

from pydantic import BaseModel, Field


class ProdutoCriacao(BaseModel):
    nome: str = Field(min_length=1, max_length=100)
    preco: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    quantidade: int = Field(ge=0)


class ProdutoAtualizacao(BaseModel):
    nome: str = Field(min_length=1, max_length=100)
    preco: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    quantidade: int = Field(ge=0)