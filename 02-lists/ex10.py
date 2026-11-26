fila_alta = []       # idosos, gestantes, lactantes
fila_corrente = []   # correntistas
fila_normal = []     # clientes normais
ausentes = []
historico = []

contador_corrente = 0
contador_total = 0


def adicionar_cliente(nome, tipo):
    cliente = {'nome': nome, 'tipo': tipo}
    if tipo == 'alta':
        fila_alta.append(cliente)
    elif tipo == 'correntista':
        fila_corrente.append(cliente)
    else:
        fila_normal.append(cliente)


def chamar_proximo():
    global contador_corrente, contador_total

    chamado = None

    if contador_corrente >= 3 and fila_alta:
        chamado = fila_alta.pop(0)
        contador_corrente = 0
    elif contador_total > 0 and contador_total % 5 == 0 and fila_normal:
        chamado = fila_normal.pop(0)
    elif fila_alta:
        chamado = fila_alta.pop(0)
    elif fila_corrente:
        chamado = fila_corrente.pop(0)
        contador_corrente += 1
    elif fila_normal:
        chamado = fila_normal.pop(0)

    if chamado:
        historico.append(chamado)
        contador_total += 1

        if contador_total % 10 == 0 and ausentes:
            print("  [reinserindo ausentes]", [a['nome'] for a in ausentes])
            for a in ausentes:
                adicionar_cliente(a['nome'], a['tipo'])
            ausentes.clear()

    return chamado


def marcar_ausente(nome):
    for c in historico:
        if c['nome'] == nome:
            ausentes.append(c)
            print(f"  {nome} nao compareceu, sera chamado novamente")
            return


adicionar_cliente('Dona Maria', 'alta')
adicionar_cliente('Carlos', 'correntista')
adicionar_cliente('Ana', 'correntista')
adicionar_cliente('Pedro', 'correntista')
adicionar_cliente('Joao', 'normal')
adicionar_cliente('Luisa', 'normal')
adicionar_cliente('Seu Antonio', 'alta')
adicionar_cliente('Beatriz', 'correntista')
adicionar_cliente('Rafael', 'normal')
adicionar_cliente('Claudia', 'correntista')
adicionar_cliente('Marcos', 'normal')
adicionar_cliente('Fernanda', 'alta')

print("=== atendimento ===\n")
for i in range(12):
    cliente = chamar_proximo()
    if cliente:
        print(f"chamada {i+1}: {cliente['nome']} ({cliente['tipo']})")
        if i == 2:
            marcar_ausente(cliente['nome'])
    else:
        print(f"chamada {i+1}: nenhum cliente na fila")
