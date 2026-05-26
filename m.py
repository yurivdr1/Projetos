def calcular_quadrado(numero):
    return numero ** 2
def main():
    A = int(input("Digite o primeiro valor (A): "))
    B = int(input("Digite o segundo valor (B): "))
    C = int(input("Digite o terceiro valor (C): "))
    resultado = calcular_quadrado(A) + calcular_quadrado(B) + calcular_quadrado(C)
    print(f"A soma dos quadrados de {A}, {B} e {C} é: {resultado}")
if __name__ == "__main__":    main()