# Programa que filtra valores divisíveis por 2 e 3

# Leitura dos quatro valores
A = int(input("Digite o primeiro valor inteiro: "))
B = int(input("Digite o segundo valor inteiro: "))
C = int(input("Digite o terceiro valor inteiro: "))
D = int(input("Digite o quarto valor inteiro: "))

# Armazenar os valores em uma lista
valores = [A, B, C, D]

# Apresentação dos resultados
print("\n" + "="*50)
print("VALORES DIVISÍVEIS POR 2 E 3")
print("="*50)
print(f"Valores lidos: {A}, {B}, {C}, {D}")
print("-"*50)

# Filtrar e exibir valores divisíveis por 2 e 3
print("Valores divisíveis por 2 E por 3:")
divisíveis = []
for valor in valores:
    if valor % 2 == 0 and valor % 3 == 0:
        divisíveis.append(valor)
        print(f"  → {valor}")

# Se nenhum valor for divisível
if len(divisíveis) == 0:
    print("  Nenhum valor é divisível por 2 e 3 simultaneamente.")

print("="*50)
