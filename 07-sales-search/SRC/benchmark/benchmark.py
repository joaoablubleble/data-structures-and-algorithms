"""Comparação de desempenho entre todas as buscas disponíveis no menu."""

from time import perf_counter_ns

from componentes.busca_binaria import busca_binaria
from componentes.busca_binaria_por_produto import busca_binaria_por_produto
from componentes.busca_linear import busca_linear
from componentes.busca_linear_produto import busca_linear_por_produto
from componentes.busca_tabelaHash import buscar_por_produto


BUSCAS = {
    1: ("Busca linear por ID", busca_linear, "id"),
    2: ("Busca binária por ID", busca_binaria, "id"),
    3: ("Busca linear por produto", busca_linear_por_produto, "produto"),
    4: ("Busca binária por produto", busca_binaria_por_produto, "produto"),
    5: ("Busca por produto (Tabela Hash)", buscar_por_produto, "produto"),
}


def _medir_busca(funcao_busca, *argumentos):
    inicio = perf_counter_ns()

    resultado = funcao_busca(*argumentos)

    duracao_ns = perf_counter_ns() - inicio

    return resultado, duracao_ns


def _obter_argumentos(
    opcao,
    vendas,
    vendas_ordenadas,
    vendas_ordenadas_produto,
    indice_produto,
    id_venda,
    produto,
):
    if opcao == 1:
        return vendas, id_venda

    if opcao == 2:
        return vendas_ordenadas, id_venda

    if opcao == 3:
        return vendas, produto

    if opcao == 4:
        return vendas_ordenadas_produto, produto

    return indice_produto, produto


def comparar_buscas(
    opcoes,
    vendas,
    vendas_ordenadas,
    vendas_ordenadas_produto,
    indice_produto,
    id_venda=None,
    produto=None,
):
    """Executa opções do menu e devolve resultados e tempos."""

    resultados = []

    for opcao in opcoes:
        nome, funcao_busca, criterio = BUSCAS[opcao]

        argumentos = _obter_argumentos(
            opcao,
            vendas,
            vendas_ordenadas,
            vendas_ordenadas_produto,
            indice_produto,
            id_venda,
            produto,
        )

        resultado, duracao_ns = _medir_busca(
            funcao_busca,
            *argumentos,
        )

        resultados.append(
            (nome, resultado, duracao_ns, criterio)
        )

    return resultados


def executar_comparacao(
    vendas,
    vendas_ordenadas,
    vendas_ordenadas_produto,
    indice_produto,
):
    """Permite comparar quaisquer duas opções de busca entre 1 e 5."""

    print("\n--- Comparação de buscas ---")

    for codigo, (nome, _, _) in BUSCAS.items():
        print(f"{codigo}. {nome}")

    try:
        opcoes = input(
            "Informe as duas opções separadas por espaço (ex.: 1 2): "
        ).split()

        if len(opcoes) != 2:
            raise ValueError

        primeira, segunda = (
            int(opcao)
            for opcao in opcoes
        )

        if (
            primeira == segunda
            or primeira not in BUSCAS
            or segunda not in BUSCAS
        ):
            raise ValueError

        criterios = {
            BUSCAS[opcao][2]
            for opcao in (primeira, segunda)
        }

        id_venda = (
            int(
                input(
                    "Digite o ID da venda que deseja pesquisar: "
                )
            )
            if "id" in criterios
            else None
        )

        produto = (
            input(
                "Digite o produto que deseja pesquisar: "
            )
            if "produto" in criterios
            else None
        )

        if produto is not None and not produto.strip():
            raise ValueError

    except ValueError:
        print(
            "Opções inválidas. Escolha duas opções diferentes "
            "entre 1 e 5 e informe os dados solicitados."
        )

        return

    resultados = comparar_buscas(
        (primeira, segunda),
        vendas,
        vendas_ordenadas,
        vendas_ordenadas_produto,
        indice_produto,
        id_venda,
        produto,
    )

    print("\n--- Resultado da comparação ---")

    if id_venda is not None:
        print(f"ID pesquisado: {id_venda}")

    if produto is not None:
        print(f"Produto pesquisado: {produto}")

    for nome, resultado, duracao_ns, criterio in resultados:
        if criterio == "id":
            resumo = (
                "venda encontrada"
                if resultado
                else "venda não encontrada"
            )
        else:
            resumo = (
                f"{len(resultado)} venda(s) encontrada(s)"
            )

        print(
            f"{nome}: "
            f"{duracao_ns / 1_000:.3f} µs — "
            f"{resumo}"
        )

    criterios_resultados = {
        resultado[3]
        for resultado in resultados
    }

    if len(criterios_resultados) == 1:
        if resultados[0][1] != resultados[1][1]:
            print(
                "Atenção: as buscas retornaram resultados diferentes."
            )

        nome_mais_rapido, _, _, _ = min(
            resultados,
            key=lambda item: item[2],
        )

        print(
            f"Mais rápida nesta execução: {nome_mais_rapido}."
        )

    else:
        print(
            "Observação: buscas por ID e por produto usam "
            "critérios diferentes; os tempos não são diretamente "
            "comparáveis."
        )