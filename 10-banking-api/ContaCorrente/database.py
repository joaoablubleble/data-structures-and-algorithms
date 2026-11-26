from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DB_PATH = Path(__file__).resolve().parent / "banco.db"

engine = create_engine(
    f"sqlite:///{DB_PATH}",
    connect_args={"check_same_thread": False},
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def criar_tabelas():
    from .models import Boleto, ContaCorrente, Transacao

    Base.metadata.create_all(engine)

    with SessionLocal() as db:
        if db.query(ContaCorrente).count() == 0:
            db.add_all([
                ContaCorrente(
                    numero=1234,
                    saldo=1500.50,
                    saldo_limite=500.0,
                    saldo_bloqueado=0.0,
                ),
                ContaCorrente(
                    numero=123456,
                    saldo=10000.00,
                    saldo_limite=2000.0,
                    saldo_bloqueado=250.75,
                ),
                ContaCorrente(
                    numero=654321,
                    saldo=0.0,
                    saldo_limite=0.0,
                    saldo_bloqueado=0.0,
                ),
            ])

            db.add_all([
                Transacao(
                    numero_conta=123456,
                    data="2024-06-05",
                    valor=2500.00,
                    descricao="Crédito salário",
                    mes=6,
                    ano=2024,
                ),
                Transacao(
                    numero_conta=123456,
                    data="2024-06-12",
                    valor=-150.75,
                    descricao="Pagamento boleto",
                    mes=6,
                    ano=2024,
                ),
                Transacao(
                    numero_conta=123456,
                    data="2024-06-20",
                    valor=-89.90,
                    descricao="Compra débito",
                    mes=6,
                    ano=2024,
                ),
            ])

            db.commit()
        if db.query(Boleto).count() == 0:
            db.add(
                Boleto(
                    numeroCliente=25546454,
                    codigoModalidade=1,
                    numeroContaCorrente=123456,
                    codigoEspecieDocumento=2,
                    dataEmissao="2024-06-01",
                    nossoNumero=2588658,
                    seuNumero="1234567",
                    codigoBarras="7569100000000015075012340012586580000012355",
                    linhaDigitavel="756910123400125886580000012355610000000015075",
                    valor=150.75,
                    dataVencimento="2024-06-12",
                    dataLimitePagamento="2024-06-30",
                    valorAbatimento=0.0,
                    tipoDesconto=1,
                    dataPrimeiroDesconto="2024-06-10",
                    valorPrimeiroDesconto=5.0,
                    tipoMulta=2,
                    dataMulta="2024-06-13",
                    valorMulta=2.0,
                    tipoJurosMora=2,
                    dataJurosMora="2024-06-13",
                    valorJurosMora=1.0,
                    numeroParcela=1,
                    aceite=True,
                    numeroDiasProtesto=5,
                )
            )
            db.commit()
