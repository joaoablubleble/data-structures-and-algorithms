import sys
from pathlib import Path
from time import perf_counter_ns

import pandas as pd
import streamlit as st

SRC_DIR = Path(__file__).resolve().parents[1]
PROJETO_DIR = SRC_DIR.parent

if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))


from componentes.busca_binaria import busca_binaria
from componentes.busca_binaria_por_produto import busca_binaria_por_produto
from componentes.busca_linear import busca_linear
from componentes.busca_linear_produto import busca_linear_por_produto
from componentes.busca_tabelaHash import (
    buscar_por_produto,
    construir_indice_produto,
)
from componentes.carregador_csv import carregar_vendas_csv
from benchmark.benchmark import comparar_buscas


@st.cache_data
def carregar_dados():
    vendas = carregar_vendas_csv(
        PROJETO_DIR / "data" / "vendas.csv"
    )

    vendas_ordenadas_id = sorted(
        vendas,
        key=lambda venda: venda.id_venda
    )

    vendas_ordenadas_produto = sorted(
        vendas,
        key=lambda venda: venda.produto.lower()
    )

    indice_produto = construir_indice_produto(vendas)

    return (
        vendas,
        vendas_ordenadas_id,
        vendas_ordenadas_produto,
        indice_produto,
    )


def vendas_para_dataframe(vendas):
    return pd.DataFrame(
        [
            {
                "ID": venda.id_venda,
                "Produto": venda.produto,
                "Categoria": venda.categoria,
                "Preço unitário": venda.preco_unitario,
                "Quantidade": venda.quantidade,
                "Data": venda.data_venda,
                "Cliente": venda.id_cliente,
                "Região": venda.regiao,
                "Valor total": venda.valor_total,
            }
            for venda in vendas
        ]
    )


def medir(funcao, *argumentos):
    inicio = perf_counter_ns()
    resultado = funcao(*argumentos)
    return resultado, perf_counter_ns() - inicio


def executar_busca_por_id(
    opcao,
    id_venda,
    vendas,
    vendas_ordenadas_id
):
    if opcao == "Busca linear por ID":
        return medir(
            busca_linear,
            vendas,
            id_venda
        )

    return medir(
        busca_binaria,
        vendas_ordenadas_id,
        id_venda
    )


def executar_busca_por_produto(
    opcao,
    produto,
    vendas,
    vendas_ordenadas_produto,
    indice_produto
):
    if opcao == "Busca linear por produto":
        return medir(
            busca_linear_por_produto,
            vendas,
            produto
        )

    if opcao == "Busca binária por produto":
        return medir(
            busca_binaria_por_produto,
            vendas_ordenadas_produto,
            produto
        )

    return medir(
        buscar_por_produto,
        indice_produto,
        produto
    )


st.set_page_config(
    page_title="Consultas de vendas",
    page_icon="📈",
    layout="wide"
)

st.title("Consultas e desempenho de vendas")

st.caption(
    "Buscas por ID e por produto usando os componentes do projeto."
)

vendas, vendas_ordenadas_id, vendas_ordenadas_produto, indice_produto = (
    carregar_dados()
)

st.sidebar.metric(
    "Vendas carregadas",
    f"{len(vendas):,}".replace(",", ".")
)


aba_consulta, aba_comparacao = st.tabs(
    ["Consultar", "Comparar desempenho"]
)


with aba_consulta:

    criterio = st.radio(
        "Pesquisar por",
        ["ID", "Produto"],
        horizontal=True
    )

    if criterio == "ID":

        opcao = st.selectbox(
            "Método",
            [
                "Busca linear por ID",
                "Busca binária por ID"
            ]
        )

        id_venda = st.number_input(
            "ID da venda",
            min_value=1,
            step=1,
            format="%d"
        )

        if st.button(
            "Buscar venda",
            type="primary"
        ):

            resultado, duracao_ns = executar_busca_por_id(
                opcao,
                int(id_venda),
                vendas,
                vendas_ordenadas_id
            )

            st.caption(
                f"Tempo de execução: "
                f"{duracao_ns / 1_000:.3f} µs"
            )

            if resultado:

                st.dataframe(
                    vendas_para_dataframe([resultado]),
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.warning(
                    "Venda não encontrada."
                )

    else:

        opcao = st.selectbox(
            "Método",
            [
                "Busca linear por produto",
                "Busca binária por produto",
                "Busca por produto (Tabela Hash)"
            ]
        )

        produto = st.text_input(
            "Nome do produto",
            placeholder="Ex.: Impressora"
        )

        if st.button(
            "Buscar produto",
            type="primary"
        ):

            if not produto.strip():

                st.warning(
                    "Informe o nome de um produto."
                )

            else:

                resultado, duracao_ns = executar_busca_por_produto(
                    opcao,
                    produto,
                    vendas,
                    vendas_ordenadas_produto,
                    indice_produto
                )

                st.caption(
                    f"Tempo de execução: "
                    f"{duracao_ns / 1_000:.3f} µs"
                )

                if resultado:

                    st.success(
                        f"{len(resultado)} venda(s) encontrada(s)."
                    )

                    st.dataframe(
                        vendas_para_dataframe(resultado),
                        use_container_width=True,
                        hide_index=True
                    )

                else:

                    st.warning(
                        "Nenhuma venda encontrada."
                    )


with aba_comparacao:

    criterio = st.radio(
        "Critério para comparar",
        ["ID", "Produto"],
        horizontal=True,
        key="criterio_comparacao"
    )

    if criterio == "ID":

        opcoes = st.multiselect(
            "Selecione dois métodos",
            [
                "Busca linear por ID",
                "Busca binária por ID"
            ],
            default=[
                "Busca linear por ID",
                "Busca binária por ID"
            ]
        )

        parametro = st.number_input(
            "ID para comparação",
            min_value=1,
            step=1,
            format="%d",
            key="id_comparacao"
        )

    else:

        opcoes = st.multiselect(
            "Selecione dois métodos",
            [
                "Busca linear por produto",
                "Busca binária por produto",
                "Busca por produto (Tabela Hash)"
            ],
            default=[
                "Busca linear por produto",
                "Busca binária por produto"
            ]
        )

        parametro = st.text_input(
            "Produto para comparação",
            placeholder="Ex.: Impressora",
            key="produto_comparacao"
        )

    if st.button(
        "Executar comparação",
        type="primary"
    ):

        if len(opcoes) != 2:

            st.warning(
                "Selecione exatamente dois métodos."
            )

        elif criterio == "Produto" and not parametro.strip():

            st.warning(
                "Informe o nome de um produto."
            )

        else:

            codigos = {
                "Busca linear por ID": 1,
                "Busca binária por ID": 2,
                "Busca linear por produto": 3,
                "Busca binária por produto": 4,
                "Busca por produto (Tabela Hash)": 5,
            }

            resultados_benchmark = comparar_buscas(
                [codigos[opcao] for opcao in opcoes],
                vendas,
                vendas_ordenadas_id,
                vendas_ordenadas_produto,
                indice_produto,
                id_venda=(
                    int(parametro)
                    if criterio == "ID"
                    else None
                ),
                produto=(
                    parametro
                    if criterio == "Produto"
                    else None
                )
            )

            resultados = [
                {
                    "Método": nome,
                    "Tempo (µs)": duracao_ns / 1_000,
                    "Resultados": (
                        1
                        if criterio_busca == "id" and resultado
                        else (
                            0
                            if criterio_busca == "id"
                            else len(resultado)
                        )
                    )
                }
                for (
                    nome,
                    resultado,
                    duracao_ns,
                    criterio_busca
                ) in resultados_benchmark
            ]

            tabela = pd.DataFrame(resultados)

            st.dataframe(
                tabela,
                use_container_width=True,
                hide_index=True
            )

            st.bar_chart(
                tabela.set_index("Método")["Tempo (µs)"]
            )