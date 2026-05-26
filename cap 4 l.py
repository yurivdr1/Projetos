# Programa que apresenta um valor se não for maior que 3

# Leitura do valor
N = int(input("Digite um valor numérico inteiro: "))

# Apresentação dos resultados
print("\n" + "="*50)
print("VERIFICAÇÃO DE VALOR")
print("="*50)
print(f"Valor informado: {N}")
print("-"*50)

# Verificação
if N <= 3:
    print(f"Valor apresentado: {N}")
    print("(O valor não é maior que 3)")
else:
    print("O valor é maior que 3")
    print("Por isso não é apresentado.")

print("="*50)
