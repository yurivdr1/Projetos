def calcular_numero_quadrado(numero):
    return numero ** 2

def main():
    A = int(input("Digite o primeiro valor (A): "))
    B = int(input("Digite o segundo valor (B): "))
    
    diferenca = A - B
    resultado = calcular_numero_quadrado(diferenca)
    
    print(f"O quadrado da diferença de {A} e {B} é: {resultado}")

if __name__ == "__main__":
    main()