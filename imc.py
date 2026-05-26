def calcular_imc(peso, altura):
    """Calcula o IMC: peso / (altura²)"""
    return peso / (altura ** 2)

def obter_classificacao(imc):
    """Retorna a classificação do IMC usando if/else"""
    if imc < 18.5:
        return "Abaixo do peso"
    elif imc < 25.0:
        return "Peso normal"
    elif imc < 30.0:
        return "Excesso de peso"
    elif imc < 35.0:
        return "Obesidade I"
    elif imc < 40.0:
        return "Obesidade II"
    else:
        return "Obesidade III (Mórbida)"

def main():
    print("=" * 55)
    print("       CALCULADORA DE ÍNDICE DE MASSA CORPORAL (IMC)")
    print("=" * 55)
    
    # Entrada do nome
    nome = input("\nDigite seu nome: ").strip()
    
    # Entrada do peso
    while True:
        try:
            peso = float(input("Digite seu peso (em kg): "))
            if peso <= 0:
                print("❌ O peso deve ser maior que zero!")
                continue
            break
        except ValueError:
            print("❌ Por favor, digite um número válido para o peso!")
    
    # Entrada da altura
    while True:
        try:
            altura = float(input("Digite sua altura (em metros, ex: 1.75): "))
            if altura <= 0:
                print("❌ A altura deve ser maior que zero!")
                continue
            break
        except ValueError:
            print("❌ Por favor, digite um número válido para a altura!")
    
    # Cálculo do IMC
    imc = peso / (altura ** 2)
    
    # Classificação
    classificacao = obter_classificacao(imc)
    
    # Exibição do resultado
    print("\n" + "=" * 55)
    print(f"Nome: {nome}")
    print(f"IMC : {imc:.2f}")
    print(f"Condição: {classificacao}")
    print("=" * 55)

# Executa o programa
if __name__ == "__main__":
    main()