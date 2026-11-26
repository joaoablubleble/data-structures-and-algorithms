class FilaAtendimento:
    def __init__(self):
        self.fila_normal = []
        self.fila_prioritaria = []

    def adicionar(self, nome, idade):
        if idade >= 60:
            self.fila_prioritaria.append((nome, idade))
            print(f" - {nome} ({idade} anos) -> Fila prioritária")
        else:
            self.fila_normal.append((nome, idade))
            print(f" - {nome} ({idade} anos) -> Fila normal")

if __name__ == '__main__':
    print("QUESTÃO 13 - Fila com Prioridade por Idade")
    print("Organizando fila de atendimento:")
    
    atendimento = FilaAtendimento()
    atendimento.adicionar("Ana", 35)
    atendimento.adicionar("Carlos", 65)
    atendimento.adicionar("Maria", 70)
    atendimento.adicionar("João", 45)
    atendimento.adicionar("Pedro", 62)
    
    print("\nAtendendo prioritários primeiro:")
    for nome, idade in atendimento.fila_prioritaria:
        print(f" - Atendendo: {nome} ({idade} anos)")
        
    print("\nAtendendo fila normal:")
    for nome, idade in atendimento.fila_normal:
        print(f" - Atendendo: {nome} ({idade} anos)")
