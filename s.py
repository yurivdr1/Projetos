# Programa que calcula as quatro operações aritméticas básicas

# Leitura dos valores numéricos reais
A = float(input("Digite o valor de A: "))
B = float(input("Digite o valor de B: "))

# Cálculo das operações aritméticas
soma = A + B
subtracao = A - B
multiplicacao = A * B
divisao = A / B if B != 0 else "Indefinida (divisão por zero)"

# Apresentação dos resultados
print("\n" + "="*40)
print("RESULTADOS DAS OPERAÇÕES ARITMÉTICAS")
print("="*40)
print(f"A = {A}")
print(f"B = {B}")
print("-"*40)
print(f"Adição:       {A} + {B} = {soma}")
print(f"Subtração:    {A} - {B} = {subtracao}")
print(f"Multiplicação: {A} × {B} = {multiplicacao}")
print(f"Divisão:      {A} ÷ {B} = {divisao}")
print("="*40)
if divisao == "Indefinida (divisão por zero)":
    print("\nAviso: A divisão por zero não é permitida.")
