# Programa que lê um valor inteiro e apresenta como positivo

# Leitura do valor
N = int(input("Digite um valor numérico inteiro (positivo ou negativo): "))

# Conversão para positivo
if N < 0:
    N = N * -1

# Apresentação do resultado
print("\n" + "="*50)
print("CONVERSÃO PARA VALOR POSITIVO")
print("="*50)
print(f"Valor lido e convertido para positivo: {N}")
print("="*50)
