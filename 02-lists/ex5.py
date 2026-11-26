def inverter_lista(lista):
    invertida = []
    for i in range(len(lista) - 1, -1, -1):
        invertida.append(lista[i])
    return invertida


print(inverter_lista([1, 2, 3, 4, 5]))  # deve retornar [5, 4, 3, 2, 1]
