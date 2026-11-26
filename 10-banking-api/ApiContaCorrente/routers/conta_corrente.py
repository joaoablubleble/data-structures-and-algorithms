import sys
from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from ContaCorrente.database import get_db
from ContaCorrente.services import (
    ContaJaCadastradaError,
    ContaNaoEncontradaError,
    cadastrar_conta,
    consultar_extrato,
    consultar_saldo,
)
from schemas import (
    ContaCreate,
    ContaResponse,
    ExtratoResponse,
    MensagemResponse,
    SaldoResponse,
    TransacaoResponse,
)

router = APIRouter(tags=["Conta Corrente"])


def _saldo_payload(conta) -> dict:
    return {
        "saldo": conta.saldo,
        "saldoBloqueado": conta.saldo_bloqueado,
        "saldoLimite": conta.saldo_limite,
    }


@router.get(
    "/conta-corrente/v4/saldo",
    response_model=SaldoResponse,
)
def get_saldo(
    numeroContaCorrente: int = Query(...),
    db: Session = Depends(get_db),
):
    try:
        conta = consultar_saldo(db, numeroContaCorrente)
    except ContaNaoEncontradaError:
        raise HTTPException(
            status_code=404,
            detail="Conta corrente não encontrada",
        )

    return SaldoResponse(**_saldo_payload(conta))


@router.get(
    "/conta-corrente/v4/extrato/{mes}/{ano}",
    response_model=ExtratoResponse,
)
def get_extrato(
    mes: int,
    ano: int,
    numeroContaCorrente: int = Query(...),
    db: Session = Depends(get_db),
):
    if mes < 1 or mes > 12:
        raise HTTPException(
            status_code=422,
            detail="Mês inválido",
        )

    try:
        conta, transacoes = consultar_extrato(
            db,
            numeroContaCorrente,
            mes,
            ano,
        )
    except ContaNaoEncontradaError:
        raise HTTPException(
            status_code=404,
            detail="Conta corrente não encontrada",
        )

    return ExtratoResponse(
        saldoAtual=conta.saldo,
        saldoBloqueado=conta.saldo_bloqueado,
        saldoLimite=conta.saldo_limite,
        transacoes=[
            TransacaoResponse(
                data=t.data,
                valor=t.valor,
                descricao=t.descricao,
            )
            for t in transacoes
        ],
    )


@router.post(
    "/conta-corrente/v4/contas",
    response_model=MensagemResponse,
    status_code=201,
)
def post_conta(
    dados: ContaCreate,
    db: Session = Depends(get_db),
):
    try:
        cadastrar_conta(
            db,
            dados.numeroContaCorrente,
            dados.saldo,
            dados.saldoLimite,
            dados.saldoBloqueado,
        )
    except ContaJaCadastradaError:
        raise HTTPException(
            status_code=409,
            detail="Conta já cadastrada",
        )

    return MensagemResponse(
        mensagem="Conta cadastrada com sucesso"
    )


@router.get(
    "/conta-corrente/v4/contas/{numeroContaCorrente}",
    response_model=ContaResponse,
)
def get_conta(
    numeroContaCorrente: int,
    db: Session = Depends(get_db),
):
    try:
        conta = consultar_saldo(db, numeroContaCorrente)
    except ContaNaoEncontradaError:
        raise HTTPException(
            status_code=404,
            detail="Conta corrente não encontrada",
        )

    return ContaResponse(
        numeroContaCorrente=conta.numero,
        **_saldo_payload(conta),
    )