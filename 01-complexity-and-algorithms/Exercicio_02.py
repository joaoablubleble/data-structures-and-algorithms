def busca_binaria(lista, alvo): 
    esquerda, direita = 0, len(lista) - 1 
    while esquerda <= direita: 
        meio = (esquerda + direita) // 2 
        if lista[meio] == alvo: 
            print(f"Elemento {alvo} encontrado na posição {meio}") 
            return True 
        elif lista[meio] < alvo: 
            esquerda = meio + 1 
        else: 
            direita = meio - 1 
    print(f"Elemento {alvo} não encontrado") 
    return False 
 
busca_binaria([1, 2, 3, 4, 5], 3)