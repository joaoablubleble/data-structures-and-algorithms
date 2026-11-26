def busca_linear(vendas, id_venda):
    for venda in vendas:
        if venda.id_venda == id_venda:
            return venda
    return None
