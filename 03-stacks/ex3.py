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

def eh_palindromo(palavra):
    pilha = Pilha()
    for char in palavra:
        pilha.empilhar(char)
        
    palavra_invertida = ""
    while not pilha.esta_vazia():
        palavra_invertida += pilha.desempilhar()
        
    return palavra == palavra_invertida

if __name__ == '__main__':
    print("QUESTÃO 3 - Palíndromo")
    testes = ['arara', 'python', 'radar', 'programacao']
    for t in testes:
        print(f"'{t}' é palíndromo? {eh_palindromo(t)}")
