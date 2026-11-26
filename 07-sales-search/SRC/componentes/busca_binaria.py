def busca_binaria(vendas_ordenadas, id_venda):
    inicio = 0
    fim = len(vendas_ordenadas) - 1

    while inicio <= fim:
        meio = (inicio + fim) // 2
        venda_meio = vendas_ordenadas[meio]

        if venda_meio.id_venda == id_venda:
            return venda_meio
        elif venda_meio.id_venda < id_venda:
            inicio = meio + 1
        else:
            fim = meio - 1

    return None
