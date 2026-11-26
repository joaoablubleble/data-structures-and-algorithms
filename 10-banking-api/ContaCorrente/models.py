from sqlalchemy import Boolean, Float, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base


class ContaCorrente(Base):
    __tablename__ = "contas_correntes"

    numero: Mapped[int] = mapped_column(Integer, primary_key=True)
    saldo: Mapped[float] = mapped_column(Float, default=0.0)
    saldo_limite: Mapped[float] = mapped_column(Float, default=0.0)
    saldo_bloqueado: Mapped[float] = mapped_column(Float, default=0.0)

    transacoes: Mapped[list["Transacao"]] = relationship(
        back_populates="conta",
        cascade="all, delete-orphan",
    )


class Transacao(Base):
    __tablename__ = "transacoes"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )
    numero_conta: Mapped[int] = mapped_column(
        ForeignKey("contas_correntes.numero"),
        index=True,
    )
    data: Mapped[str] = mapped_column(String(10))
    valor: Mapped[float] = mapped_column(Float)
    descricao: Mapped[str] = mapped_column(String(255))
    mes: Mapped[int] = mapped_column(Integer, index=True)
    ano: Mapped[int] = mapped_column(Integer, index=True)

    conta: Mapped[ContaCorrente] = relationship(
        back_populates="transacoes"
    )


class Boleto(Base):
    __tablename__ = "boletos"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )
    numeroCliente: Mapped[int] = mapped_column(Integer, index=True)
    codigoModalidade: Mapped[int] = mapped_column(Integer, index=True)
    numeroContaCorrente: Mapped[int] = mapped_column(Integer)
    codigoEspecieDocumento: Mapped[int] = mapped_column(Integer)
    dataEmissao: Mapped[str] = mapped_column(String(10))
    nossoNumero: Mapped[int] = mapped_column(Integer)
    seuNumero: Mapped[str] = mapped_column(String(50))
    codigoBarras: Mapped[str] = mapped_column(String(100))
    linhaDigitavel: Mapped[str] = mapped_column(String(100))
    valor: Mapped[float] = mapped_column(Float)
    dataVencimento: Mapped[str] = mapped_column(String(10))
    dataLimitePagamento: Mapped[str] = mapped_column(String(10))
    valorAbatimento: Mapped[float] = mapped_column(Float)
    tipoDesconto: Mapped[int] = mapped_column(Integer)
    dataPrimeiroDesconto: Mapped[str | None] = mapped_column(
        String(10),
        nullable=True,
    )
    valorPrimeiroDesconto: Mapped[float] = mapped_column(Float)
    tipoMulta: Mapped[int] = mapped_column(Integer)
    dataMulta: Mapped[str | None] = mapped_column(
        String(10),
        nullable=True,
    )
    valorMulta: Mapped[float] = mapped_column(Float)
    tipoJurosMora: Mapped[int] = mapped_column(Integer)
    dataJurosMora: Mapped[str | None] = mapped_column(
        String(10),
        nullable=True,
    )
    valorJurosMora: Mapped[float] = mapped_column(Float)
    numeroParcela: Mapped[int] = mapped_column(Integer)
    aceite: Mapped[bool] = mapped_column(Boolean)
    numeroDiasProtesto: Mapped[int] = mapped_column(Integer)