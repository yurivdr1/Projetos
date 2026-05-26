# Programa que determina se um número é par ou ímpar

# Leitura do valor
N = int(input("Digite um valor numérico inteiro: "))

# Apresentação dos resultados
print("\n" + "="*50)
print("VERIFICAÇÃO - PAR OU ÍMPAR")
print("="*50)
print(f"Valor informado: {N}")
print("-"*50)

# Verificação
if N % 2 == 0:
    print(f"O número {N} é PAR")
else:
    print(f"O número {N} é ÍMPAR")

print("="*50)
