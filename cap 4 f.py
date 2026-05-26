# Programa que ordena três valores em ordem crescente

# Leitura dos três valores
A = int(input("Digite o primeiro valor inteiro: "))
B = int(input("Digite o segundo valor inteiro: "))
C = int(input("Digite o terceiro valor inteiro: "))

# Armazenar os valores em uma lista
valores = [A, B, C]

# Ordenar em ordem crescente
valores.sort()

# Apresentação dos resultados
print("\n" + "="*50)
print("ORDENAÇÃO DE TRÊS VALORES")
print("="*50)
print(f"Valores lidos: {A}, {B}, {C}")
print("-"*50)
print(f"Valores em ordem crescente: {valores[0]}, {valores[1]}, {valores[2]}")
print("="*50)
