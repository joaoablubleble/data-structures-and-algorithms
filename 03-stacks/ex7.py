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

def remover_duplicados_consecutivos(s):
    pilha = Pilha()
    for char in s:
        if not pilha.esta_vazia() and pilha.topo() == char:
            pilha.desempilhar()
        else:
            pilha.empilhar(char)
            
    elementos = []
    while not pilha.esta_vazia():
        elementos.append(pilha.desempilhar())
        
    return "".join(reversed(elementos))

if __name__ == '__main__':
    print("QUESTÃO 7 - Remover Duplicados Consecutivos")
    testes = ['aabbcc', 'abba', 'mississippi', 'aabbaa']
    for t in testes:
        print(f"'{t}' -> '{remover_duplicados_consecutivos(t)}'")
