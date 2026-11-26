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

def simular_atendimento():
    print("QUESTÃO 3 - Fila de Banco")
    fila = Fila()
    
    clientes = ["João", "Maria", "Pedro", "Ana"]
    for cliente in clientes:
        print(f"Cliente {cliente} entrou na fila")
        fila.enfileirar(cliente)
        
    print("\n--- Iniciando atendimento ---")
    while not fila.esta_vazia():
        atendido = fila.desenfileirar()
        print(f"Atendendo: {atendido}")

if __name__ == '__main__':
    simular_atendimento()
