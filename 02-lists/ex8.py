def percorrer_espiral(matriz):
    resultado = []

    while matriz:
        resultado += matriz.pop(0)

        for linha in matriz:
            if linha:
                resultado.append(linha.pop())

        if matriz:
            resultado += matriz.pop()[::-1]

        for linha in reversed(matriz):
            if linha:
                resultado.append(linha.pop(0))

    return resultado


matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print(percorrer_espiral(matriz))  # deve retornar [1, 2, 3, 6, 9, 8, 7, 4, 5]
