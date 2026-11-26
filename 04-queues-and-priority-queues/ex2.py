class FilaDuasPilhas:
    def __init__(self):
        self.pilha_entrada = []
        self.pilha_saida = []

    def enfileirar(self, item):
        self.pilha_entrada.append(item)

    def desenfileirar(self):
        if not self.pilha_saida:
            while self.pilha_entrada:
                self.pilha_saida.append(self.pilha_entrada.pop())
        if self.pilha_saida:
            return self.pilha_saida.pop()
        return None

if __name__ == '__main__':
    print("QUESTÃO 2 - Fila com Duas Pilhas")
    fila = FilaDuasPilhas()
    print("Enfileirando: 1, 2, 3")
    fila.enfileirar(1)
    fila.enfileirar(2)
    fila.enfileirar(3)
    print(f"Desenfileirando: {fila.desenfileirar()}")
    print(f"Desenfileirando: {fila.desenfileirar()}")
    print("Enfileirando: 4")
    fila.enfileirar(4)
    print(f"Desenfileirando: {fila.desenfileirar()}")
    print(f"Desenfileirando: {fila.desenfileirar()}")
