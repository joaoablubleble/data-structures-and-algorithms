class Pilha:
    def __init__(self):
        self.itens = []
        
    def empilhar(self, item):
        self.itens.append(item)
        
    def desempilhar(self):
        if not self.esta_vazia():
            return self.itens.pop()
        return None
        
    def esta_vazia(self):
        return len(self.itens) == 0

def inverter_lista(lista):
    pilha = Pilha()
    for item in lista:
        pilha.empilhar(item)
        
    lista_invertida = []
    while not pilha.esta_vazia():
        lista_invertida.append(pilha.desempilhar())
        
    return lista_invertida

if __name__ == '__main__':
    print("QUESTÃO 2 - Inverter lista")
    original = [1, 2, 3, 4, 5]
    invertida = inverter_lista(original)
    print(f"Lista original: {original}")
    print(f"Lista invertida: {invertida}")
