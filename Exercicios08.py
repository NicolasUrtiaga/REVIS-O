'''Crie um programa que leia três números e imprima o maior entre eles.'''

# Solicita os três números ao usuário
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
num3 = float(input("Digite o terceiro número: "))

# Determina o maior número
maior = num1

if num2 > maior:
    maior = num2

if num3 > maior:
    maior = num3

# Exibe o maior número
print(f"O maior número é {maior}.")
