def remover_duplicatas(lista):
    resultado = []
    for elemento in lista:
        if elemento not in resultado:
            resultado.append(elemento)
    return resultado


print(remover_duplicatas([1, 2, 3, 2, 4, 1, 5, 3]))
