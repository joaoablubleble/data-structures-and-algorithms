class Fila:
    def __init__(self):
        self.itens = []
    
    def enfileirar(self, item):
        self.itens.append(item)
        
    def desenfileirar(self):
        if not self.esta_vazia():
            return self.itens.pop(0)
        return None
        
    def primeiro(self):
        if not self.esta_vazia():
            return self.itens[0]
        return None
        
    def esta_vazia(self):
        return len(self.itens) == 0
        
    def tamanho(self):
        return len(self.itens)

if __name__ == '__main__':
    print("QUESTÃO 1 - Criar classe Fila")
    fila = Fila()
    print("Enfileirando: Ana, Bruno, Carlos")
    fila.enfileirar('Ana')
    fila.enfileirar('Bruno')
    fila.enfileirar('Carlos')
    print(f"Fila: {fila.itens}")
    print(f"Primeiro da fila: {fila.primeiro()}")
    print(f"Desenfileirando: {fila.desenfileirar()}")
    print(f"Fila após desenfileirar: {fila.itens}")
    print(f"Está vazia? {fila.esta_vazia()}")
    print(f"Tamanho: {fila.tamanho()}")
