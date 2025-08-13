'''Solicite que o usuário igite uma palavra e imprima quantas letras ela tem.'''

# Solicita uma palavra ao usuário
palavra = input("Digite uma palavra: ")

# Calcula o número de letras (desconsiderando espaços)
quantidade_letras = len(palavra.replace(" ", ""))

# Exibe o resultado
print(f"A palavra '{palavra}' tem {quantidade_letras} letras.")
