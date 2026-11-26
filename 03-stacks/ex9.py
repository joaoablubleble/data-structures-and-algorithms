class PilhaCheiaException(Exception):
    pass

class Pilha:
    def __init__(self, capacidade):
        self.itens = []
        self.capacidade = capacidade
        
    def empilhar(self, item):
        if len(self.itens) >= self.capacidade:
            raise PilhaCheiaException("Pilha cheia")
        self.itens.append(item)
        
    def desempilhar(self):
        if not self.esta_vazia():
            return self.itens.pop()
        return None
        
    def esta_vazia(self):
        return len(self.itens) == 0

if __name__ == '__main__':
    print("QUESTÃO 9 - Pilha com Capacidade Máxima")
    pilha = Pilha(3)
    try:
        for i in range(4):
            pilha.empilhar(i)
            print(f"Empilhado: {i}")
    except PilhaCheiaException as e:
        print(f"Erro: {e}")
