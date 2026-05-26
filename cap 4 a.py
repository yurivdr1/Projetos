def diferenca_valores(A, B):
    return A - B
def main():
    A = int(input("Digite o primeiro valor (A): "))
    B = int(input("Digite o segundo valor (B): "))
    resultado = diferenca_valores(A, B)
    print(f"A diferença entre {A} e {B} é: {resultado}")
if __name__ == "__main__":
    main()