import hashlib
import os
from pathlib import Path

nome = input("Digite o nome de usuario: ")
senha = input("Digite a senha: ")
confirmacao = input("Confirme a senha: ")

if senha != confirmacao:
    print("As senhas nao coincidem.")
else:
    salt = os.urandom(16)
    senha_hash = hashlib.sha256(salt + senha.encode()).hexdigest()

    arquivo = Path("usuarios.txt")
    with arquivo.open("a", encoding="utf-8") as f:
        f.write(f"{nome}:{salt.hex()}:{senha_hash}\n")

    print("Usuario cadastrado com sucesso.")