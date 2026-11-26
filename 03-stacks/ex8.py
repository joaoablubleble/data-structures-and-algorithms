class Pilha:
    def __init__(self):
        self.itens = []
        
    def empilhar(self, item):
        self.itens.append(item)
        
    def desempilhar(self):
        if not self.esta_vazia():
            return self.itens.pop()
        return None
        
    def topo(self):
        if not self.esta_vazia():
            return self.itens[-1]
        return None
        
    def esta_vazia(self):
        return len(self.itens) == 0

def proximo_maior_elemento(lista):
    n = len(lista)
    resultado = [-1] * n
    pilha = Pilha()
    
    for i in range(n):
        while not pilha.esta_vazia() and lista[i] > lista[pilha.topo()]:
            idx = pilha.desempilhar()
            resultado[idx] = lista[i]
        pilha.empilhar(i)
        
    return resultado

if __name__ == '__main__':
    print("QUESTÃO 8 - Próximo Maior Elemento")
    lista = [4, 5, 2, 10, 8]
    print(f"Lista: {lista}")
    print(f"Próximo maior: {proximo_maior_elemento(lista)}")
