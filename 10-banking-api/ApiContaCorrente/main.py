import sys
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from ContaCorrente.database import criar_tabelas
from routers.conta_corrente import router as conta_corrente_router
from routers.cobranca_bancaria import router as cobranca_bancaria_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    criar_tabelas()
    yield


app = FastAPI(
    title="API Conta Corrente - Simulação Sandbox Sicoob",
    description=(
        "Backend que simula endpoints de conta corrente "
        "com persistência em SQLite."
    ),
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(conta_corrente_router)
app.include_router(cobranca_bancaria_router)


@app.get("/", tags=["Health"])
@app.get("/health", tags=["Health"])
def health():
    return {
        "status": "ok",
        "servico": "ApiContaCorrente",
    }