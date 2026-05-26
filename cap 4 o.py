# Programa que multiplica um número por 2 e apresenta se > 30

# Leitura do valor
N = int(input("Digite um número inteiro: "))

# Cálculo da multiplicação
RESULTADO = N * 2

# Apresentação dos resultados
print("\n" + "="*50)
print("MULTIPLICAÇÃO POR 2")
print("="*50)
print(f"Número informado: {N}")
print(f"Resultado (N × 2): {RESULTADO}")
print("-"*50)

# Verificação se resultado é > 30
if RESULTADO > 30:
    print(f"O resultado é maior que 30: {RESULTADO}")
else:
    print(f"O resultado é menor ou igual a 30 (não será apresentado)")

print("="*50)
