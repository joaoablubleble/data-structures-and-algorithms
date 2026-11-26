class FilaPares:
    def __init__(self):
        self.itens = []
        self.rejeitados = []

    def adicionar(self, numero):
        if numero % 2 == 0:
            self.itens.append(numero)
            print(f" - Aceito: {numero}")
        else:
            self.rejeitados.append(numero)
            print(f" - Rejeitado (ímpar): {numero}")

if __name__ == '__main__':
    print("QUESTÃO 17 - Fila de Números Pares")
    fila = FilaPares()
    for i in range(1, 11):
        fila.adicionar(i)
        
    print(f"Fila de pares: {fila.itens}")
    print(f"Rejeitados: {fila.rejeitados}")
