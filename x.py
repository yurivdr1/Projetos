# Programa que calcula a raiz de base qualquer com índice qualquer

# Leitura dos valores
BASE = float(input("Digite o valor da base (número do qual se quer a raiz): "))
INDICE = float(input("Digite o índice da raiz: "))

# Validação para evitar raiz de número negativo com índice par
if BASE < 0 and INDICE % 2 == 0:
    print("\nErro: Não é possível calcular raiz de número negativo com índice par!")
else:
    # Cálculo da raiz
    # Raiz de índice n de um número x = x^(1/n)
    RAIZ = BASE ** (1 / INDICE)
    
    # Apresentação do resultado
    print("\n" + "="*50)
    print("CÁLCULO DE RAIZ")
    print("="*50)
    print(f"Base (número): {BASE}")
    print(f"Índice da raiz: {INDICE}")
    print("-"*50)
    print(f"Raiz de índice {INDICE} de {BASE} = {RAIZ:.6f}")
    print("="*50)
