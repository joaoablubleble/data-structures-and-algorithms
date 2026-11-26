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

def obter_maior_elemento(fila):
    if fila.esta_vazia():
        return None
    maior = None
    tamanho = len(fila.itens)
    for _ in range(tamanho):
        item = fila.desenfileirar()
        if maior is None or item > maior:
            maior = item
        fila.enfileirar(item)
    return maior

if __name__ == '__main__':
    print("QUESTÃO 12 - Maior Elemento")
    fila = Fila()
    for x in [5, 12, 8, 3, 9, 15, 1]:
        fila.enfileirar(x)
        
    print(f"Fila original: {fila.itens}")
    maior = obter_maior_elemento(fila)
    print(f"Maior elemento: {maior}")
    print(f"Fila após consulta (inalterada): {fila.itens}")
