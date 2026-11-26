def contar_ocorrencias(lista, valor):
    contagem = 0
    for elemento in lista:
        if elemento == valor:
            contagem += 1
    return contagem


print(contar_ocorrencias([1, 2, 3, 2, 4, 2, 5], 2))  # deve retornar 3
