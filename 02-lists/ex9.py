def encontrar_faltante(numeros):
    n = len(numeros)
    soma_esperada = n * (n + 1) // 2
    soma_real = 0
    for x in numeros:
        soma_real += x
    return soma_esperada - soma_real


print(encontrar_faltante([3, 0, 1])) 
print(encontrar_faltante([0, 1, 2, 4, 5])) 
