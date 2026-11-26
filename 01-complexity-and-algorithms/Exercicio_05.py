def imprimir_pares(lista): 
    print("Pares possíveis:") 
    for i in range(len(lista)): 
        for j in range(i + 1, len(lista)): 
            print(f"({lista[i]}, {lista[j]})") 
 
# Exemplo de uso 
imprimir_pares([1, 2, 3]) 