def calcular_quadrado(numero):
    return numero ** 2
def main():
    A = int(input("Digite o primeiro valor (A): "))
    B = int(input("Digite o segundo valor (B): "))
    C = int(input("Digite o terceiro valor (C): "))
    
    # Calcula a soma dos três valores
    soma = A + B + C
    
    # Calcula o quadrado da soma
    resultado = calcular_quadrado(soma)
    
    # Apresenta o resultado
    print(f"\nA soma dos três valores: {A} + {B} + {C} = {soma}")
    print(f"O quadrado da soma: {soma}² = {resultado}")

if __name__ == "__main__":
    main()
   