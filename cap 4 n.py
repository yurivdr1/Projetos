# Programa que soma três valores e apresenta apenas se for >= 100

# Leitura dos três valores
A = int(input("Digite o primeiro valor inteiro: "))
B = int(input("Digite o segundo valor inteiro: "))
C = int(input("Digite o terceiro valor inteiro: "))

# Cálculo da soma
SOMA = A + B + C

# Apresentação dos resultados
print("\n" + "="*50)
print("SOMA COM CONDIÇÃO")
print("="*50)
print(f"Primeiro valor (A): {A}")
print(f"Segundo valor (B): {B}")
print(f"Terceiro valor (C): {C}")
print("-"*50)
print(f"Soma: {SOMA}")
print("-"*50)

# Verificação se soma é >= 100
if SOMA >= 100:
    print(f"A soma é maior ou igual a 100: {SOMA}")
else:
    print(f"A soma é menor que 100 (não será apresentada)")

print("="*50)
