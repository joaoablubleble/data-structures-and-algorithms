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

def expressao_valida(expressao):
    pilha = Pilha()
    mapeamento = {')': '(', ']': '[', '}': '{'}
    
    for char in expressao:
        if char in mapeamento.values():
            pilha.empilhar(char)
        elif char in mapeamento.keys():
            if pilha.esta_vazia() or pilha.desempilhar() != mapeamento[char]:
                return False
                
    return pilha.esta_vazia()

if __name__ == '__main__':
    print("QUESTÃO 5 - Validador de Expressões")
    testes = ['([[]])', '([)]', '{[()]}', '((())', '(){}[]']
    for t in testes:
        print(f"Expressão '{t}' é válida? {expressao_valida(t)}")
