class FilaComLimite:
    def __init__(self, limite):
        self.limite = limite
        self.itens = []

    def enfileirar(self, item):
        if len(self.itens) >= self.limite:
            print(f" - Fila cheia! Ignorando: {item}")
            return False
        self.itens.append(item)
        print(f" - Enfileirado: {item}")
        return True

if __name__ == '__main__':
    print("QUESTÃO 14 - Fila com Tamanho Máximo")
    print("Fila com capacidade máxima de 4 elementos")
    fila = FilaComLimite(4)
    for i in range(7):
        fila.enfileirar(i)
        
    print(f"\nFila final: {fila.itens}")
