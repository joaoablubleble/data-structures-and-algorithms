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

def dec_para_hex(numero):
    if numero == 0:
        return "0"
        
    pilha = Pilha()
    hex_chars = "0123456789ABCDEF"
    
    while numero > 0:
        resto = numero % 16
        pilha.empilhar(resto)
        numero //= 16
        
    resultado = ""
    while not pilha.esta_vazia():
        resultado += hex_chars[pilha.desempilhar()]
        
    return resultado

if __name__ == '__main__':
    print("QUESTÃO 4 - Decimal para Hexadecimal")
    valores = [0, 10, 15, 16, 255, 4096]
    for v in valores:
        print(f"Decimal {v} = Hexadecimal {dec_para_hex(v)}")
