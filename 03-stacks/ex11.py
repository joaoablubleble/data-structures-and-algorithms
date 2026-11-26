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

def inverter_palavras(frase):
    palavras = frase.split()
    pilha = Pilha()
    for p in palavras:
        pilha.empilhar(p)
        
    resultado = []
    while not pilha.esta_vazia():
        resultado.append(pilha.desempilhar())
        
    return " ".join(resultado)

if __name__ == '__main__':
    print("QUESTÃO 11 - Inverter Palavras da Frase")
    frase = 'Python é uma linguagem poderosa'
    print(f"Frase original: '{frase}'")
    print(f"Frase invertida: '{inverter_palavras(frase)}'")
