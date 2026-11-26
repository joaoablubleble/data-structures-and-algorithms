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

def intercalar_filas(f1, f2):
    f_nova = Fila()
    itens_f1 = list(f1.itens)
    itens_f2 = list(f2.itens)
    while itens_f1 or itens_f2:
        if itens_f1:
            f_nova.enfileirar(itens_f1.pop(0))
        if itens_f2:
            f_nova.enfileirar(itens_f2.pop(0))
    return f_nova

if __name__ == '__main__':
    print("QUESTÃO 10 - Intercalar Filas")
    f1 = Fila()
    f2 = Fila()
    for x in [1, 3, 5, 7]:
        f1.enfileirar(x)
    for x in [2, 4, 6, 8]:
        f2.enfileirar(x)
        
    print(f"Fila 1: {f1.itens}")
    print(f"Fila 2: {f2.itens}")
    f_intercalada = intercalar_filas(f1, f2)
    print(f"Fila intercalada: {f_intercalada.itens}")
