"""Calcula a média de uma lista de notas e diz se o aluno foi aprovado.

Regra: média maior ou igual a 7 aprova; entre 5 e 7 vai para recuperação.
Conceitos: funções (def/return), listas, sum(), len() e type hints.
"""


def calcular_media(notas: list[float]) -> float:
    """Devolve a média das notas. Lista vazia devolve 0 para não dividir por zero."""
    if not notas:
        return 0.0
    return sum(notas) / len(notas)


def situacao(media: float) -> str:
    """Traduz a média em situação: Aprovado, Recuperação ou Reprovado."""
    if media >= 7:
        return "Aprovado"
    elif media >= 5:
        return "Recuperação"
    else:
        return "Reprovado"


print("=" * 40)
print(" MÉDIA DE NOTAS")
print("=" * 40)

notas = []
while True:
    entrada = input("Digite uma nota de 0 a 10 (ou Enter para terminar): ")

    if entrada == "":
        break

    try:
        nota = float(entrada.replace(",", "."))
    except ValueError:
        print("Digite apenas números, por exemplo 7.5")
        continue

    if 0 <= nota <= 10:
        notas.append(nota)
    else:
        print("A nota precisa estar entre 0 e 10.")

media = calcular_media(notas)
print(f"Notas digitadas: {notas}")
print(f"Média: {media:.1f} -> {situacao(media)}")
