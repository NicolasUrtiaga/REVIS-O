'''Faça um programa que pergunte o salário do funcionário e imprima o valor do aumento de 15% sobre o salário atual.'''

# Solicita o salário atual do funcionário
salario = float(input("Digite o salário atual do funcionário: R$ "))

# Calcula o valor do aumento de 15%
aumento = salario * 0.15

# Exibe o valor do aumento
print(f"O aumento de 15% sobre o salário é de R$ {aumento:.2f}")
