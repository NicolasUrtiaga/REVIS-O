'''Escreva um programa que peça um número ao usuário e informe se ele é par ou ímpar.'''

# Solicita um número ao usuário
numero = int(input("Digite um número: "))

# Verifica se o número é par ou ímpar
if numero % 2 == 0:
    print(f"O número {numero} é par.")
else:
    print(f"O número {numero} é ímpar.")
