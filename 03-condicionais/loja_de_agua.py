"""Simula a compra de garrafas de água e calcula o total.

Conceitos: if/elif/else, dicionário de preços e validação de entrada.
(Junta e corrige as versões antigas vende_agua.py e QUANTIDADE_AGUA.PY.)
"""

PRECOS = {
    "1": ("Água mineral natural", 1.50),
    "2": ("Água mineral com gás", 2.50),
}

print("Escolha a água:")
for codigo, (nome, preco) in PRECOS.items():
    print(f"({codigo}) {nome} - R$ {preco:.2f}")

opcao = input("Opção: ").strip()

if opcao not in PRECOS:
    print("Opção inválida. Digite 1 ou 2.")
else:
    nome, preco = PRECOS[opcao]
    quantidade = int(input("Quantas garrafas? "))
    total = preco * quantidade
    print(f"{quantidade} x {nome} = R$ {total:.2f}")
