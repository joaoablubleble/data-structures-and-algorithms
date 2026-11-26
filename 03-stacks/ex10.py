class Pilha:
    def __init__(self):
        self.itens = []
        
    def empilhar(self, item):
        self.itens.append(item)
        
    def desempilhar(self):
        if not self.esta_vazia():
            return self.itens.pop()
        return None
        
    def esta_vazia(self):
        return len(self.itens) == 0

def colchetes_balanceados(s):
    pilha = Pilha()
    for char in s:
        if char == '[':
            pilha.empilhar(char)
        elif char == ']':
            if pilha.esta_vazia():
                return False
            pilha.desempilhar()
    return pilha.esta_vazia()

if __name__ == '__main__':
    print("QUESTÃO 10 - Balanceamento de Colchetes")
    testes = ['[[[]]]', '[[[]]', '[]', '[[', ']]']
    for t in testes:
        print(f"'{t}' está balanceada? {colchetes_balanceados(t)}")
