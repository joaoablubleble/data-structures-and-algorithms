class FilaCircular:
    def __init__(self, capacidade):
        self.capacidade = capacidade
        self.itens = [None] * capacidade
        self.inicio = 0
        self.fim = 0
        self.tamanho = 0
        
    def enfileirar(self, item):
        if self.tamanho == self.capacidade:
            raise Exception("Fila cheia")
        self.itens[self.fim] = item
        self.fim = (self.fim + 1) % self.capacidade
        self.tamanho += 1
        
    def desenfileirar(self):
        if self.tamanho == 0:
            raise Exception("Fila vazia")
        item = self.itens[self.inicio]
        self.itens[self.inicio] = None
        self.inicio = (self.inicio + 1) % self.capacidade
        self.tamanho -= 1
        return item

if __name__ == '__main__':
    print("QUESTÃO 5 - Fila Circular")
    print("Criando fila circular com capacidade 4")
    fila = FilaCircular(4)
    for i in range(4):
        try:
            fila.enfileirar(i)
            print(f"Enfileirado: {i}")
        except Exception as e:
            print(f"Erro ao enfileirar: {e}")
            
    try:
        fila.enfileirar(4)
        print("Enfileirado: 4")
    except Exception as e:
        print(f"Erro ao enfileirar: {e}")
        
    print("\nDesenfileirando:")
    for _ in range(4):
        try:
            print(f"Desenfileirado: {fila.desenfileirar()}")
        except Exception as e:
            print(f"Erro ao desenfileirar: {e}")
