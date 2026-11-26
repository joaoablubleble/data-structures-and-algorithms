class Pilha:
    def __init__(self):
        self.itens = []
        
    def empilhar(self, item):
        self.itens.append(item)
        
    def desempilhar(self):
        if not self.esta_vazia():
            return self.itens.pop()
        return None
        
    def topo(self):
        if not self.esta_vazia():
            return self.itens[-1]
        return None
        
    def esta_vazia(self):
        return len(self.itens) == 0
        
    def tamanho(self):
        return len(self.itens)

if __name__ == '__main__':
    print("QUESTÃO 1 - Criar classe Pilha")
    p = Pilha()
    p.empilhar(10)
    p.empilhar(20)
    p.empilhar(30)
    print(f"Pilha após empilhar 10, 20, 30: {p.itens}")
    print(f"Topo da pilha: {p.topo()}")
    print(f"Desempilhando: {p.desempilhar()}")
    print(f"Pilha após desempilhar: {p.itens}")
    print(f"Está vazia? {p.esta_vazia()}")
    print(f"Tamanho: {p.tamanho()}")
