class Estacionamento:
    def __init__(self, capacidade=3):
        self.capacidade = capacidade
        self.carros = []

    def entrar(self, placa):
        if len(self.carros) >= self.capacidade:
            print(f"Estacionamento cheio! Carro {placa} não pode entrar")
            return False
        self.carros.append(placa)
        print(f"Carro {placa} entrou no estacionamento")
        return True

    def sair(self):
        if self.carros:
            placa = self.carros.pop(0)
            print(f"Carro {placa} saiu do estacionamento")
            return placa
        return None

if __name__ == '__main__':
    print("QUESTÃO 9 - Estacionamento")
    print("--- Simulação do Estacionamento ---")
    estacionamento = Estacionamento(3)
    estacionamento.entrar("ABC-1234")
    estacionamento.entrar("DEF-5678")
    estacionamento.entrar("GHI-9012")
    estacionamento.entrar("JKL-3456")
    estacionamento.sair()
    estacionamento.entrar("JKL-3456")
