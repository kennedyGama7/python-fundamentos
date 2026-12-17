"""Lê dia, mês e ano e mostra a data no formato dd/mm/aaaa.

Conceitos: conversão com int() e formatação com zeros à esquerda (:02d).
"""

print("=" * 30)
print("  FORMATANDO DATAS")
print("=" * 30)

dia = int(input("Dia: "))
mes = int(input("Mês: "))
ano = int(input("Ano: "))

# :02d completa com zero à esquerda -> 5 vira 05
print(f"Data formatada: {dia:02d}/{mes:02d}/{ano}")
