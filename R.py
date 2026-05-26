# Programa para apuração de votos em eleição sindical

# Leitura dos votos válidos para cada candidato
A = int(input("Digite a quantidade de votos válidos do candidato A: "))
B = int(input("Digite a quantidade de votos válidos do candidato B: "))
C = int(input("Digite a quantidade de votos válidos do candidato C: "))

# Leitura dos votos nulos e em branco
votos_nulos = int(input("Digite a quantidade de votos nulos: "))
votos_em_branco = int(input("Digite a quantidade de votos em branco: "))

# Cálculos
votos_validos = A + B + C
total_eleitores = votos_validos + votos_nulos + votos_em_branco

# Cálculo dos percentuais em relação ao total de eleitores
percentual_validos = (votos_validos / total_eleitores) * 100
percentual_A = (A / total_eleitores) * 100
percentual_B = (B / total_eleitores) * 100
percentual_C = (C / total_eleitores) * 100
percentual_nulos = (votos_nulos / total_eleitores) * 100
percentual_branco = (votos_em_branco / total_eleitores) * 100

# Apresentação dos resultados
print("\n" + "="*60)
print("RESULTADO DA APURAÇÃO DE VOTOS - ELEIÇÃO SINDICAL")
print("="*60)
print(f"\nTotal de eleitores: {total_eleitores}")
print(f"\nVotos válidos: {votos_validos} ({percentual_validos:.2f}%)")
print(f"  - Candidato A: {A} ({percentual_A:.2f}%)")
print(f"  - Candidato B: {B} ({percentual_B:.2f}%)")
print(f"  - Candidato C: {C} ({percentual_C:.2f}%)")
print(f"\nVotos nulos: {votos_nulos} ({percentual_nulos:.2f}%)")
print(f"Votos em branco: {votos_em_branco} ({percentual_branco:.2f}%)")
print("="*60)
