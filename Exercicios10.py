'''Escreva um programa que peça uma palavra ao usuário e imprima essa palavra invertida.'''

# Solicita uma palavra ao usuário
palavra = input("Digite uma palavra: ")

# Inverte a palavra usando slicing
palavra_invertida = palavra[::-1]

# Exibe a palavra invertida
print(f"A palavra invertida é: {palavra_invertida}")
