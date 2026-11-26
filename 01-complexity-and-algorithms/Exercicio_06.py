def permutacoes(lista): 
    if len(lista) == 0: 
        return [] 
    if len(lista) == 1: 
        return [lista] 
     
    resultado = [] 
    for i in range(len(lista)): 
        elemento = lista[i] 
        restante = lista[:i] + lista[i+1:] 
        for p in permutacoes(restante): 
            resultado.append([elemento] + p) 
     
    print("Permutações:") 
    for perm in resultado: 
        print(perm) 
    return resultado 
 
# Exemplo de uso 
 
permutacoes([1, 2, 3])