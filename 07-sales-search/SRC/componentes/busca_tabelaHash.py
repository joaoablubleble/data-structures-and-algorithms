def construir_indice_produto(vendas):
    indice = {}

    for venda in vendas:
        produto = venda.produto.strip().lower()

        if produto not in indice:
            indice[produto] = []

        indice[produto].append(venda)

    return indice


def buscar_por_produto(indice, produto):
    produto_normalizado = produto.strip().lower()
    return indice.get(produto_normalizado, [])
