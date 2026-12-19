from fastapi import FastAPI

from api.rotas import router as produtos_router


app = FastAPI(
    title="Controle de Estoque API",
    description="API para gerenciamento de produtos do estoque",
    version="1.0.0"
)


@app.get("/")
def inicio():
    return {
        "sucesso": True,
        "mensagem": "API de Controle de Estoque funcionando!"
    }


app.include_router(produtos_router)