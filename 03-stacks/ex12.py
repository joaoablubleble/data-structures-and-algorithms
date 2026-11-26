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
        
    def tamanho(self):
        return len(self.itens)

def profundidade_maxima(expressao):
    pilha = Pilha()
    max_prof = 0
    for char in expressao:
        if char == '(':
            pilha.empilhar(char)
            if pilha.tamanho() > max_prof:
                max_prof = pilha.tamanho()
        elif char == ')':
            if not pilha.esta_vazia():
                pilha.desempilhar()
    return max_prof

if __name__ == '__main__':
    print("QUESTÃO 12 - Profundidade Máxima de Parênteses")
    testes = ['((()))', '(()())', '((()))', '()()', '((()()))']
    for t in testes:
        print(f"Expressão '{t}' tem profundidade máxima: {profundidade_maxima(t)}")
