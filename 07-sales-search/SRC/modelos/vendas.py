from dataclasses import dataclass


@dataclass
class Venda:
    id_venda: int
    produto: str
    categoria: str
    preco_unitario: float
    quantidade: int
    data_venda: str
    id_cliente: int
    regiao: str

    @property
    def valor_total(self) -> float:
        return self.preco_unitario * self.quantidade
