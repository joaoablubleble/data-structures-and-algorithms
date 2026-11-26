from pathlib import Path
      
nome = input("Digite o nome de usuario: ")
senha = input("Digite a senha: ")
confirmacao = input("Confirme a senha: ")

if senha != confirmacao:
    print("As senhas nao coincidem.")
else:
    arquivo = Path("usuarios.txt")
    with arquivo.open("a", encoding="utf-8") as f:
        f.write(f"{nome}:{senha}\n")

    print("Usuario cadastrado com sucesso.")
