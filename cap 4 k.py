# Programa que verifica se um valor está na faixa de 1 a 9

# Leitura do valor
N = int(input("Digite um valor numérico inteiro: "))

# Apresentação dos resultados
print("\n" + "="*50)
print("VALIDAÇÃO DE FAIXA")
print("="*50)
print(f"Valor informado: {N}")
print("Faixa permitida: 1 a 9")
print("-"*50)

# Verificação
if N >= 1 and N <= 9:
    print("O valor está na faixa permitida")
else:
    print("O valor está fora da faixa permitida")

print("="*50)
