# Programa que calcula o quadrado da divisão entre dois números

# Leitura dos valores
A = int(input("Digite o valor de A (inteiro): "))
B = int(input("Digite o valor de B (inteiro): "))

# Validação para evitar divisão por zero
if B == 0:
    print("\nErro: Não é possível dividir por zero!")
else:
    # Cálculo do quadrado da divisão
    # (A / B)²
    RESULTADO = (A / B) ** 2
    
    # Apresentação do resultado
    print("\n" + "="*50)
    print("QUADRADO DA DIVISÃO")
    print("="*50)
    print(f"A = {A}")
    print(f"B = {B}")
    print("-"*50)
    print(f"Divisão (A ÷ B) = {A / B:.6f}")
    print(f"Quadrado da divisão (A ÷ B)² = {RESULTADO:.6f}")
    print("="*50)
