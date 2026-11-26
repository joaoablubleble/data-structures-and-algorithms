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

class Navegador:
    def __init__(self):
        self.historico_voltar = Pilha()
        self.historico_avancar = Pilha()
        self.pagina_atual = None
        
    def visitar(self, url):
        if self.pagina_atual is not None:
            self.historico_voltar.empilhar(self.pagina_atual)
        self.pagina_atual = url
        self.historico_avancar = Pilha()
        print(f"Visitando: {url}")
        
    def voltar(self):
        if not self.historico_voltar.esta_vazia():
            self.historico_avancar.empilhar(self.pagina_atual)
            self.pagina_atual = self.historico_voltar.desempilhar()
            print(f"Voltando para: {self.pagina_atual}")
            
    def avancar(self):
        if not self.historico_avancar.esta_vazia():
            self.historico_voltar.empilhar(self.pagina_atual)
            self.pagina_atual = self.historico_avancar.desempilhar()
            print(f"Avançando para: {self.pagina_atual}")

if __name__ == '__main__':
    print("QUESTÃO 6 - Histórico de Navegação")
    nav = Navegador()
    nav.visitar("google.com")
    nav.visitar("youtube.com")
    nav.visitar("github.com")
    nav.voltar()
    nav.voltar()
    nav.avancar()
