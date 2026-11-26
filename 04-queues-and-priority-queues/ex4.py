class Fila:
    def __init__(self):
        self.itens = []
    
    def enfileirar(self, item):
        self.itens.append(item)
        
    def desenfileirar(self):
        if not self.esta_vazia():
            return self.itens.pop(0)
        return None
        
    def esta_vazia(self):
        return len(self.itens) == 0

def inverter_fila(fila):
    pilha = []
    while not fila.esta_vazia():
        pilha.append(fila.desenfileirar())
    while pilha:
        fila.enfileirar(pilha.pop())

if __name__ == '__main__':
    print("QUESTÃO 4 - Inverter Fila")
    fila = Fila()
    for i in range(1, 6):
        fila.enfileirar(i)
    
    print(f"Fila original: {fila.itens}")
    inverter_fila(fila)
    print(f"Fila invertida: {fila.itens}")
