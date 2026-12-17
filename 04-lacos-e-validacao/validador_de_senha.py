"""Pede uma senha até ela cumprir as regras de segurança.

Regras: mínimo de 8 caracteres, pelo menos 1 número e 1 letra maiúscula.
Conceitos: while True, for, métodos de string (isdigit, isupper) e any().
"""

print("=" * 40)
print("  VALIDADOR DE SENHA")
print("=" * 40)

while True:
    senha = input("Digite sua senha (mín. 8 caracteres, 1 número e 1 letra maiúscula): ")

    if len(senha) < 8:
        print("A senha precisa ter no mínimo 8 caracteres.")
    elif not any(caractere.isdigit() for caractere in senha):
        print("É necessário pelo menos 1 número.")
    elif not any(caractere.isupper() for caractere in senha):
        print("É necessário pelo menos 1 letra maiúscula.")
    else:
        print("Senha cadastrada com sucesso!")
        break
