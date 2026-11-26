class Fila:
    def __init__(self):
        self.itens = []
        
    def enfileirar(self, item):
        self.itens.append(item)

def esta_ordenada(fila):
    if not fila.itens:
        return True
    for i in range(len(fila.itens) - 1):
        if fila.itens[i] > fila.itens[i+1]:
            return False
    return True

if __name__ == '__main__':
    print("QUESTÃO 11 - Verificar Fila Ordenada")
    f1 = Fila()
    for x in [1, 2, 3, 4, 5]:
        f1.enfileirar(x)
        
    f2 = Fila()
    for x in [3, 1, 4, 2, 5]:
        f2.enfileirar(x)
        
    print(f"Fila {f1.itens} está ordenada? {esta_ordenada(f1)}")
    print(f"Fila {f2.itens} está ordenada? {esta_ordenada(f2)}")
