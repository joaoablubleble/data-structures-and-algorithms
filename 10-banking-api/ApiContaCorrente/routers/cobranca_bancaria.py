from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from ContaCorrente.database import get_db
from ContaCorrente.services import (
    BoletoNaoEncontradoError,
    consultar_boleto,
)
from schemas import BoletoConsultaResponse

router = APIRouter(tags=["Cobrança Bancária"])


@router.get(
    "/cobranca-bancaria/v3/boletos",
    response_model=BoletoConsultaResponse,
)
def get_boleto(
    numeroCliente: int = Query(...),
    codigoModalidade: int = Query(...),
    db: Session = Depends(get_db),
):
    try:
        boleto = consultar_boleto(
            db,
            numeroCliente,
            codigoModalidade,
        )
    except BoletoNaoEncontradoError:
        raise HTTPException(
            status_code=404,
            detail="Boleto não encontrado",
        )

    return BoletoConsultaResponse(resultado=boleto)