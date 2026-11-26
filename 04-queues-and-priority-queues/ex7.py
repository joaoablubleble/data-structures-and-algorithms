class Fila:
    def __init__(self):
        self.itens = []
        
    def enfileirar(self, item):
        self.itens.append(item)
        
    def desenfileirar(self):
        if not self.esta_vazia():
            return self.itens.pop(0)
        return None
        
    def esta_vazia(self):
        return len(self.itens) == 0

if __name__ == '__main__':
    print("QUESTÃO 7 - Fila de Impressão")
    fila = Fila()
    documentos = ["relatorio.pdf", "contrato.docx", "planilha.xlsx", "apresentacao.pptx"]
    
    print("Enviando documentos para impressão:")
    for doc in documentos:
        print(f" - {doc}")
        fila.enfileirar(doc)
        
    print("\nImprimindo documentos:")
    while not fila.esta_vazia():
        doc = fila.desenfileirar()
        print(f" - Imprimindo: {doc}")
