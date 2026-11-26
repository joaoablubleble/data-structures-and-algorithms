def busca_binaria_por_produto(vendas_ordenadas_produto, produto):
    produto_normalizado = produto.strip().lower()
    inicio = 0
    fim = len(vendas_ordenadas_produto)

    while inicio < fim:
        meio = (inicio + fim) // 2
        if vendas_ordenadas_produto[meio].produto.lower() < produto_normalizado:
            inicio = meio + 1
        else:
            fim = meio

    primeiro_indice = inicio
    fim = len(vendas_ordenadas_produto)

    while inicio < fim:
        meio = (inicio + fim) // 2
        if vendas_ordenadas_produto[meio].produto.lower() <= produto_normalizado:
            inicio = meio + 1
        else:
            fim = meio

    return vendas_ordenadas_produto[primeiro_indice:inicio]
