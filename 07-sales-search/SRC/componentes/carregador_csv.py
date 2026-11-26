import csv
from modelos.vendas import Venda


def carregar_vendas_csv(caminho_arquivo: str) -> list[Venda]:
    vendas = []
    with open(caminho_arquivo, 'r', newline='', encoding='utf-8') as arquivo_csv:
        leitor_csv = csv.DictReader(arquivo_csv)
        for linha in leitor_csv:
            venda = Venda(
                id_venda=int(linha['id_venda']),
                produto=linha['produto'],
                categoria=linha['categoria'],
                preco_unitario=float(linha['preco_unitario']),
                quantidade=int(linha['quantidade']),
                data_venda=linha['data_venda'],
                id_cliente=int(linha['id_cliente']),
                regiao=linha['regiao']
            )
            vendas.append(venda)
    return vendas
