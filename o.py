def calcular_produto(a, c):
    """Calcula o produto de dois números"""
    return a * c

def calcular_soma(b, d):
    """Calcula a soma de dois números"""
    return b + d

def main():
    A = int(input("Digite o primeiro valor (A): "))
    B = int(input("Digite o segundo valor (B): "))
    C = int(input("Digite o terceiro valor (C): "))
    D = int(input("Digite o quarto valor (D): "))
    
    # Calcula o produto do primeiro com o terceiro valor
    P = calcular_produto(A, C)
    
    # Calcula a soma do segundo com o quarto valor
    S = calcular_soma(B, D)
    
    # Apresenta os resultados
    print(f"\nProduto do 1º com o 3º valor (P): {A} × {C} = {P}")
    print(f"Soma do 2º com o 4º valor (S): {B} + {D} = {S}")

if __name__ == "__main__":
    main()