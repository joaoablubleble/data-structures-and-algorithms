from pathlib import Path

arquivo = Path("usuarios.txt")

if not arquivo.exists():
    print("Nao ha usuarios cadastrados.")
else:
    usuarios = {}

    with arquivo.open("r", encoding="utf-8") as f:
        for linha in f:
            linha = linha.strip()
            if linha:
                partes = linha.split(":")

                if len(partes) == 2:
                    nome, senha = partes
                    usuarios[nome] = senha
                elif len(partes) >= 3:
                    nome = partes[0]
                    usuarios[nome] = ":".join(partes[1:])

    resposta = input("Deseja fazer login? (S/N): ").upper()

    if resposta == "S":
        nome = input("Digite o nome de usuario: ")
        senha = input("Digite a senha: ")

        if nome not in usuarios:
            print("Usuario nao encontrado.")
        elif usuarios[nome] == senha:
            print("Login realizado com sucesso!")
        else:
            print("Senha incorreta.")
    else:
        print("ate logo!")
