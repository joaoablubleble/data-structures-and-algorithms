class Fila:
    def __init__(self):
        self.itens = []
        
    def enfileirar(self, item):
        self.itens.append(item)

def concatenar_filas(f1, f2):
    f_nova = Fila()
    for x in f1.itens:
        f_nova.enfileirar(x)
    for x in f2.itens:
        f_nova.enfileirar(x)
    return f_nova

if __name__ == '__main__':
    print("QUESTÃO 15 - Concatenar Filas")
    f1 = Fila()
    f2 = Fila()
    for x in [1, 2, 3]:
        f1.enfileirar(x)
    for x in [4, 5, 6]:
        f2.enfileirar(x)
        
    print(f"Fila 1: {f1.itens}")
    print(f"Fila 2: {f2.itens}")
    f_concatenada = concatenar_filas(f1, f2)
    print(f"Fila concatenada: {f_concatenada.itens}")
    print(f"Fila 1 após concatenação: {f1.itens}")
    print(f"Fila 2 após concatenação: {f2.itens}")
