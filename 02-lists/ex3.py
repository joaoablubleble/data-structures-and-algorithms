def calcular_estatisticas(numeros):
    soma = 0
    maior = numeros[0]
    menor = numeros[0]

    for n in numeros:
        soma += n
        if n > maior:
            maior = n
        if n < menor:
            menor = n

    media = soma / len(numeros)

    return soma, media, maior, menor


numeros = [10, 3, 7, 25, 1, 14, 8]
soma, media, maior, menor = calcular_estatisticas(numeros)

print("Soma:", soma)
print("Média:", media)
print("Maior:", maior)
print("Menor:", menor)
