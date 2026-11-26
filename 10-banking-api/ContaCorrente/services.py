from sqlalchemy.orm import Session

from .models import Boleto, ContaCorrente, Transacao


class ContaNaoEncontradaError(Exception):
    pass


class ContaJaCadastradaError(Exception):
    pass


def consultar_saldo(db: Session, numero_conta: int) -> ContaCorrente:
    conta = db.get(ContaCorrente, numero_conta)

    if conta is None:
        raise ContaNaoEncontradaError(
            f"Conta {numero_conta} não encontrada"
        )

    return conta


def cadastrar_conta(
    db: Session,
    numero_conta: int,
    saldo: float,
    saldo_limite: float,
    saldo_bloqueado: float,
) -> ContaCorrente:
    if db.get(ContaCorrente, numero_conta):
        raise ContaJaCadastradaError(
            f"Conta {numero_conta} já cadastrada"
        )

    conta = ContaCorrente(
        numero=numero_conta,
        saldo=saldo,
        saldo_limite=saldo_limite,
        saldo_bloqueado=saldo_bloqueado,
    )

    db.add(conta)
    db.commit()
    db.refresh(conta)

    return conta


def consultar_extrato(
    db: Session,
    numero_conta: int,
    mes: int,
    ano: int,
):
    conta = consultar_saldo(db, numero_conta)

    transacoes = (
        db.query(Transacao)
        .filter(
            Transacao.numero_conta == numero_conta,
            Transacao.mes == mes,
            Transacao.ano == ano,
        )
        .order_by(Transacao.data.asc(), Transacao.id.asc())
        .all()
    )

    return conta, transacoes

class BoletoNaoEncontradoError(Exception):
    pass


def consultar_boleto(
    db: Session,
    numero_cliente: int,
    codigo_modalidade: int,
) -> Boleto:
    boleto = (
        db.query(Boleto)
        .filter(
            Boleto.numeroCliente == numero_cliente,
            Boleto.codigoModalidade == codigo_modalidade,
        )
        .order_by(Boleto.id.asc())
        .first()
    )

    if boleto is None:
        raise BoletoNaoEncontradoError(
            f"Boleto não encontrado para o cliente {numero_cliente} "
            f"e modalidade {codigo_modalidade}"
        )

    return boleto