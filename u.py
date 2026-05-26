# Programa que calcula o volume de uma esfera

# Leitura do raio da esfera
RAIO = float(input("Digite o raio da esfera em unidades: "))

# Cálculo do volume usando a fórmula fornecida
# VOLUME = (4 / 3) * 3.14159 * (RAIO ^ 3)
VOLUME = (4 / 3) * 3.14159 * (RAIO ** 3)

# Apresentação do resultado
print("\n" + "="*50)
print("CÁLCULO DO VOLUME DE UMA ESFERA")
print("="*50)
print(f"Raio: {RAIO} unidades")
print("-"*50)
print(f"Volume: {VOLUME:.4f} unidades³")
print("="*50)
