class Fila:
    def __init__(self):
        self.itens = []
        
    def enfileirar(self, item):
        self.itens.append(item)

def filtrar_impares(fila):
    fila_impares = Fila()
    for item in fila.itens:
        if item % 2 != 0:
            fila_impares.enfileirar(item)
    return fila_impares

if __name__ == '__main__':
    print("QUESTÃO 18 - Filtrar Ímpares")
    fila = Fila()
    for i in range(1, 11):
        fila.enfileirar(i)
        
    print(f"Fila original: {fila.itens}")
    fila_impares = filtrar_impares(fila)
    print(f"Fila de ímpares: {fila_impares.itens}")
    print(f"Fila original após filtragem: {fila.itens}")
