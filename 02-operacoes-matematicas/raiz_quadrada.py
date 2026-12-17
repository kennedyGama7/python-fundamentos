"""Calcula a raiz quadrada de um número.

Conceitos: operador de potência (** 0.5) e arredondamento.
"""

print("=" * 30)
print("  CALCULADORA DE RAIZ QUADRADA")
print("=" * 30)

numero = float(input("Digite um número para saber a raiz quadrada: "))

if numero < 0:
    print("Não existe raiz quadrada real de número negativo.")
else:
    resultado = numero ** 0.5
    print(f"A raiz quadrada de {numero:g} é {resultado:.2f}")
