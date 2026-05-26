# Programa que identifica o maior e o menor valor entre cinco números

# Leitura dos cinco valores
A = int(input("Digite o primeiro valor inteiro: "))
B = int(input("Digite o segundo valor inteiro: "))
C = int(input("Digite o terceiro valor inteiro: "))
D = int(input("Digite o quarto valor inteiro: "))
E = int(input("Digite o quinto valor inteiro: "))

# Armazenar os valores em uma lista
valores = [A, B, C, D, E]

# Encontrar o maior e o menor
maior = max(valores)
menor = min(valores)

# Apresentação dos resultados
print("\n" + "="*50)
print("MAIOR E MENOR VALOR")
print("="*50)
print(f"Valores lidos: {A}, {B}, {C}, {D}, {E}")
print("-"*50)
print(f"Maior valor: {maior}")
print(f"Menor valor: {menor}")
print("="*50)
