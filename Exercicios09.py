'''Faça um programa que leia uma lista de 5 números inteiros digitados pelo usuário e calcule a soma desses números.'''

# Inicializa uma lista vazia
numeros = []

# Loop para ler 5 números inteiros
for i in range(5):
    num = int(input(f"Digite o {i+1}º número inteiro: "))
    numeros.append(num)

# Calcula a soma dos números na lista
soma = sum(numeros)

# Exibe o resultado
print(f"A soma dos números digitados é: {soma}")
