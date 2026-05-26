def main():
    print("Olá, seja bem-vindo a Calculadora")
    print("Aqui você pode organizar suas operações.")
    print("Vamos começar!")
if __name__ == "__main__":    main()

Num1 =  float(input("Digite o primeiro número: "))
operacao = input("Digite a operação (+, -, *, /): ")
Num2 = float(input("Digite o segundo número: "))
if operacao == "+":
    resultado = Num1 + Num2
elif operacao == "-":
    resultado = Num1 - Num2
elif operacao == "*":
    resultado = Num1 * Num2
elif operacao == "/":
    if Num2 != 0:
        resultado = Num1 / Num2
    else:
        print("Erro: Divisão por zero não é permitida.")
        resultado = None
else:
    print("Operação inválida.")
    resultado = None
if resultado is not None:
    print(f"O resultado de {Num1} {operacao} {Num2} é: {resultado}")