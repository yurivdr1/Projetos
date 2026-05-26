# Programa para calcular a área de uma circunferência

# Constante PI
PI = 3.14159265

# Leitura do valor do raio
R = float(input("Digite o valor do raio da circunferência (R): "))

# Cálculo da área da circunferência
A = PI * (R ** 2)

# Apresentação do resultado
print(f"\nRaio da circunferência: {R}")
print(f"Área da circunferência: {A:.2f}")
