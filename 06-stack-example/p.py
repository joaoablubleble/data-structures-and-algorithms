def empilhar(pilha, valor):
    pilha.append(valor)



if __name__ == "__main__":
    pilha = []
    empilhar(pilha, 10)
    empilhar(pilha, 20)
    print(pilha)
