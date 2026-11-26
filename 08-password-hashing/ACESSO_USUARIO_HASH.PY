import hashlib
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

                if len(partes) == 3:
                    nome, salt_hex, senha_hash = partes
                    usuarios[nome] = [salt_hex, senha_hash]
                elif len(partes) == 2:
                    nome, senha = partes
                    usuarios[nome] = [None, senha]

    resposta = input("Deseja fazer login? (S/N): ").upper()

    if resposta == "S":
        nome = input("Digite o nome de usuario: ")
        senha = input("Digite a senha: ")

        if nome not in usuarios:
            print("Usuario nao encontrado.")
        else:
            salt_hex, senha_armazenada = usuarios[nome]

            if salt_hex is None:
                if senha == senha_armazenada:
                    print("Login realizado com sucesso!")
                else:
                    print("Senha incorreta.")
            else:
                salt = bytes.fromhex(salt_hex)
                senha_cripto = hashlib.sha256(salt + senha.encode()).hexdigest()

                if senha_cripto == senha_armazenada:
                    print("Login realizado com sucesso!")
                else:
                    print("Senha incorreta.")
    else:
        print("ate logo!")
