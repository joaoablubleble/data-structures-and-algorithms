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

def remover_e_exibir(fila):
    print("Removendo elementos da fila na ordem original:")
    while not fila.esta_vazia():
        print(f" - {fila.desenfileirar()}")

if __name__ == '__main__':
    print("QUESTÃO 8 - Remover e Exibir em Ordem")
    fila = Fila()
    for i in range(1, 6):
        fila.enfileirar(i)
        
    print(f"Fila original: {fila.itens}")
    remover_e_exibir(fila)
