from pydantic import BaseModel, ConfigDict, Field


class SaldoResponse(BaseModel):
    saldo: float
    saldoBloqueado: float
    saldoLimite: float


class ContaCreate(BaseModel):
    numeroContaCorrente: int = Field(..., ge=1)
    saldo: float = 0.0
    saldoLimite: float = 0.0
    saldoBloqueado: float = 0.0


class ContaResponse(SaldoResponse):
    numeroContaCorrente: int


class TransacaoResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    data: str
    valor: float
    descricao: str


class ExtratoResponse(BaseModel):
    saldoAtual: float
    saldoBloqueado: float
    saldoLimite: float
    transacoes: list[TransacaoResponse]


class MensagemResponse(BaseModel):
    mensagem: str

class BoletoResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    numeroCliente: int
    codigoModalidade: int
    numeroContaCorrente: int
    codigoEspecieDocumento: int
    dataEmissao: str
    nossoNumero: int
    seuNumero: str
    codigoBarras: str
    linhaDigitavel: str
    valor: float
    dataVencimento: str
    dataLimitePagamento: str
    valorAbatimento: float
    tipoDesconto: int
    dataPrimeiroDesconto: str | None = None
    valorPrimeiroDesconto: float
    tipoMulta: int
    dataMulta: str | None = None
    valorMulta: float
    tipoJurosMora: int
    dataJurosMora: str | None = None
    valorJurosMora: float
    numeroParcela: int
    aceite: bool
    numeroDiasProtesto: int


class BoletoConsultaResponse(BaseModel):
    resultado: BoletoResponse