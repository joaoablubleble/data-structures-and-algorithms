def busca_linear_por_produto(vendas, produto):
    produto_normalizado = produto.strip().lower()
    return [venda for venda in vendas if venda.produto.lower() == produto_normalizado]
