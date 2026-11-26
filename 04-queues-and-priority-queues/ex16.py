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

def calcular_media(fila):
    if fila.esta_vazia():
        return 0.0
    soma = 0
    tamanho = len(fila.itens)
    for _ in range(tamanho):
        item = fila.desenfileirar()
        soma += item
        fila.enfileirar(item)
    return soma / tamanho

if __name__ == '__main__':
    print("QUESTÃO 16 - Média dos Elementos")
    fila = Fila()
    for x in [10, 20, 30, 40, 50]:
        fila.enfileirar(x)
        
    print(f"Fila: {fila.itens}")
    media = calcular_media(fila)
    print(f"Média: {media}")
    print(f"Fila após cálculo (inalterada): {fila.itens}")
