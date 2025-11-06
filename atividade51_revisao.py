# Leia um inteiro e informe:
# se é par ou ímpar;
# se é positivo, negativo ou zero;
# se é múltiplo de 5.
# Ex.: -10 → “Par, Negativo, Múltiplo de 5”.
numero = int(input("Digite um número: "))
if numero % 2 == 0:
    situacao = "Par"
else:
    situacao = "Ímpar"
if numero < 0:
    sinal = "Negativo"
elif numero > 0:
    sinal = "Positivo"
else:
    sinal = "Zero"
if numero % 5 == 0:
    multiplo = "Múltiplo de 5"
else:
    multiplo = "Não é múltiplo de 5"
print(f"{numero}, {situacao}, {sinal}, {multiplo}")  