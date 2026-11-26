from pathlib import Path
from benchmark.benchmark import executar_comparacao

from componentes.busca_binaria import busca_binaria
from componentes.busca_binaria_por_produto import busca_binaria_por_produto
from componentes.busca_linear import busca_linear
from componentes.busca_linear_produto import busca_linear_por_produto
from componentes.carregador_csv import carregar_vendas_csv
from componentes.busca_tabelaHash import construir_indice_produto, buscar_por_produto


vendas = carregar_vendas_csv(Path(__file__).resolve().parents[1] / "data" / "vendas.csv")

vendas_ordenadas = sorted(
    vendas,
    key=lambda venda: venda.id_venda
)

vendas_ordenadas_produto = sorted(
    vendas,
    key=lambda venda: venda.produto.lower()
)

indice_produto = construir_indice_produto(vendas)


while True:
    print("\n--- Sistema de Busca de Vendas ---")
    print("1. Busca Linear por ID")
    print("2. Busca Binária por ID")
    print("3. Busca Linear por Produto")
    print("4. Busca Binária por Produto")
    print("5. Busca por Tabela Hash")
    print("6. Executar comparação de desempenho")
    print("0. Sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 0:
        break

    elif opcao == 1:
        id_venda = int(
            input("Digite o ID da venda que deseja buscar: ")
        )

        venda = busca_linear(vendas, id_venda)

        if venda:
            print(f"Venda encontrada: {venda}")
        else:
            print(
                f"Venda com ID {id_venda} não foi encontrada."
            )

    elif opcao == 2:
        id_venda = int(
            input("Digite o ID da venda que deseja buscar: ")
        )

        venda = busca_binaria(
            vendas_ordenadas,
            id_venda
        )

        if venda:
            print(f"Venda encontrada: {venda}")
        else:
            print(
                f"Venda com ID {id_venda} não foi encontrada."
            )

    elif opcao == 3:
        produto = input(
            "Digite o nome do produto que deseja buscar: "
        )

        vendas_produto = busca_linear_por_produto(
            vendas,
            produto
        )

        if vendas_produto:
            print(
                f"Vendas encontradas para o produto "
                f"'{produto}':"
            )

            for venda in vendas_produto:
                print(venda)
        else:
            print(
                f"Nenhuma venda encontrada para o produto "
                f"'{produto}'."
            )

    elif opcao == 4:
        produto = input(
            "Digite o nome do produto que deseja buscar: "
        )

        vendas_produto = busca_binaria_por_produto(
            vendas_ordenadas_produto,
            produto
        )

        if vendas_produto:
            print(
                f"Vendas encontradas para o produto "
                f"'{produto}':"
            )

            for venda in vendas_produto:
                print(venda)
        else:
            print(
                f"Nenhuma venda encontrada para o produto "
                f"'{produto}'."
            )

    elif opcao == 5:
        produto = input(
            "Digite o nome do produto que deseja buscar: "
        )

        vendas_produto = buscar_por_produto(
            indice_produto,
            produto
        )

        if vendas_produto:
            print(
                f"Vendas encontradas para o produto "
                f"'{produto}':"
            )

            for venda in vendas_produto:
                print(venda)
        else:
            print(
                f"Nenhuma venda encontrada para o produto "
                f"'{produto}'."
            )

    elif opcao == 6:
        executar_comparacao(
            vendas,
            vendas_ordenadas,
            vendas_ordenadas_produto,
            indice_produto
        )

    else:
        print(
            "Opção inválida. Por favor, escolha uma opção válida."
        )