# Programa que resolve equações de segundo grau usando a fórmula de Bhaskara

import math

# Leitura dos coeficientes
A = float(input("Digite o coeficiente A: "))
B = float(input("Digite o coeficiente B: "))
C = float(input("Digite o coeficiente C: "))

# Apresentação da equação
print("\n" + "="*60)
print("SOLUÇÃO DE EQUAÇÃO DE SEGUNDO GRAU")
print("="*60)
print(f"Equação: {A}x² + {B}x + {C} = 0")
print("-"*60)

# Validação: verificar se é equação de segundo grau completa
if A == 0:
    print("Erro: O coeficiente A não pode ser zero!")
    print("Isso não é uma equação de segundo grau.")
else:
    # Cálculo do delta
    DELTA = (B ** 2) - (4 * A * C)
    
    print(f"Coeficiente A: {A}")
    print(f"Coeficiente B: {B}")
    print(f"Coeficiente C: {C}")
    print(f"Delta (Δ): {DELTA:.2f}")
    print("-"*60)
    
    # Verificação das condições do delta
    if DELTA < 0:
        print("Delta é NEGATIVO (Δ < 0)")
        print("NÃO HÁ SOLUÇÃO REAL")
        print("A equação não possui raízes reais.")
    elif DELTA == 0:
        print("Delta é ZERO (Δ = 0)")
        print("HÁ UMA SOLUÇÃO REAL")
        X = -B / (2 * A)
        print(f"Solução única: X = {X:.6f}")
    else:  # DELTA > 0
        print("Delta é POSITIVO (Δ > 0)")
        print("HÁ DUAS SOLUÇÕES REAIS DIFERENTES")
        
        # Cálculo das duas raízes
        RAIZ_DELTA = math.sqrt(DELTA)
        X1 = (-B + RAIZ_DELTA) / (2 * A)
        X2 = (-B - RAIZ_DELTA) / (2 * A)
        
        print(f"Primeira solução:  X1 = {X1:.6f}")
        print(f"Segunda solução:   X2 = {X2:.6f}")

print("="*60)
