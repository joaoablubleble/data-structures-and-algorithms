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

def lista_para_fifo(lista):
    fila = Fila()
    for item in lista:
        fila.enfileirar(item)
    
    resultado = []
    while not fila.esta_vazia():
        resultado.append(fila.desenfileirar())
    return resultado

if __name__ == '__main__':
    print("QUESTÃO 6 - Lista para FIFO")
    lista = [10, 20, 30, 40, 50]
    print(f"Lista original: {lista}")
    print(f"Ordem FIFO: {lista_para_fifo(lista)}")
