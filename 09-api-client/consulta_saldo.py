import os
import requests


CLIENT_ID = os.environ["SICOOB_CLIENT_ID"]
TOKEN = os.environ["SICOOB_TOKEN"]
URL_CONTA_CORRENTE = "https://sandbox.sicoob.com.br/sicoob/sandbox/conta-corrente/v4/"

URL_COBRANCA_BANCARIA = "https://sandbox.sicoob.com.br/sicoob/sandbox/cobranca-bancaria/v3/"

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json",
    "client_id": CLIENT_ID,
    "Accept": "application/json",
    "User-Agent": "MinhaIntegracao/1.0",
}


def consultar_saldo():
    resposta_saldo = requests.get(
        f"{URL_CONTA_CORRENTE}saldo",
        headers=headers,
        params={"numeroContaCorrente": 123456},
        timeout=15,
    )

    status = resposta_saldo.status_code
    print("Status:", status)
    resposta_saldo.raise_for_status()

    dados_saldo = resposta_saldo.json()

    print("Saldo:", dados_saldo["saldo"])
    print("Limite:", dados_saldo["saldoLimite"])
    print("Bloqueado:", dados_saldo["saldoBloqueado"])


def consultar_extrato(mes, ano):
    resposta_extrato = requests.get(
        f"{URL_CONTA_CORRENTE}extrato/{mes}/{ano}",
        headers=headers,
        params={"numeroContaCorrente": 123456},
        timeout=15,
    )

    status = resposta_extrato.status_code
    print("Status:", status)
    resposta_extrato.raise_for_status()

    dados_extrato = resposta_extrato.json()

    print(f"\n==== Extrato do mês {mes} de {ano} ====================\n")
    print("Saldo:", dados_extrato["saldoAtual"])
    print("Limite:", dados_extrato["saldoLimite"])
    print("Bloqueado:", dados_extrato["saldoBloqueado"])

    transacoes = dados_extrato.get("transacoes", [])
    if not transacoes:
        print("Nenhuma transação encontrada para o período.")
    else:
        print("\n===== Transações ====================\n")
        for transacao in transacoes:
            print(f"Data: {transacao['data']}, Valor: {transacao['valor']}, Descrição: {transacao['descricao']}")


def consultar_boletos(numeroCliente, codigoModalidade):
    resposta_consulta_boletos = requests.get(
        f"{URL_COBRANCA_BANCARIA}boletos",
        headers=headers,
        params={"numeroCliente": numeroCliente, "codigoModalidade": codigoModalidade},
        timeout=15,
    )

    status = resposta_consulta_boletos.status_code
    print("Status:", status)
    resposta_consulta_boletos.raise_for_status()

    dados_boletos = resposta_consulta_boletos.json()
    boletos = dados_boletos.get("resultado")

    if not boletos:
        print("Nenhum boleto encontrado para o cliente e modalidade fornecidos.")
    else:
        print("\n==== Boletos encontrados ====================\n")
        print("Numero Cliente:", boletos.get("numeroCliente"))
        print("Codigo Modalidade:", boletos.get("codigoModalidade"))
        print("Numero Conta Corrente:", boletos.get("numeroContaCorrente"))
        print("Codigo Especie Documento:", boletos.get("codigoEspecieDocumento"))
        print("Data Emissao:", boletos.get("dataEmissao"))
        print("Nosso Numero:", boletos.get("nossoNumero"))
        print("Seu Numero:", boletos.get("seuNumero"))
        print("Codigo Barras:", boletos.get("codigoBarras"))
        print("Linha Digitavel:", boletos.get("linhaDigitavel"))

        print("===Valores e datas principais:===")
        print("Valor:", boletos.get("valor"))
        print("Data Vencimento:", boletos.get("dataVencimento"))
        print("Data Limite Pagamento:", boletos.get("dataLimitePagamento"))

        print("===Abatimento e Descontos:===")
        print("Valor Abatimento:", boletos.get("valorAbatimento"))
        print("Tipo Desconto:", boletos.get("tipoDesconto"))
        print("Data Primeiro Desconto:", boletos.get("dataPrimeiroDesconto"))
        print("Valor Primeiro Desconto:", boletos.get("valorPrimeiroDesconto"))

        print("===Multa e Juros:===")
        print("Tipo Multa:", boletos.get("tipoMulta"))
        print("Data Multa:", boletos.get("dataMulta"))
        print("Valor Multa:", boletos.get("valorMulta"))
        print("Tipo Juros Mora:", boletos.get("tipoJurosMora"))
        print("Data Juros Mora:", boletos.get("dataJurosMora"))
        print("Valor Juros Mora:", boletos.get("valorJurosMora"))

        print("===Parcelas e Configurações Finais:===")
        print("Numero Parcela:", boletos.get("numeroParcela"))
        print("Aceite:", boletos.get("aceite"))
        print("Numero Dias Negativacao:", boletos.get("numeroDiasNegativacao"))
        print("Numero Dias Protesto:", boletos.get("numeroDiasProtesto"))
        print("Quantidade Dias Float:", boletos.get("quantidadeDiasFloat"))


if __name__ == "__main__":
    consultar_saldo()
    consultar_extrato(6, 2024)
    consultar_boletos("25546454", "1")
