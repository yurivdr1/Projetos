def calcular_conversao(valor_real, cotacao):
    """Converte valor em real para dólar usando a cotação fornecida"""
    return valor_real / cotacao

def main():
    print("=== Conversor de Real para Dólar ===\n")
    
    # Solicita a cotação do dólar
    cotacao = float(input("Digite a cotação do dólar (US$ 1 = R$ ?): "))
    
    # Solicita a quantidade de reais
    quantidade_real = float(input("Digite a quantidade de reais disponível (R$): "))
    
    # Calcula a conversão
    valor_dolar = calcular_conversao(quantidade_real, cotacao)
    
    # Apresenta o resultado
    print(f"\n--- Resultado da Conversão ---")
    print(f"Cotação: US$ 1 = R$ {cotacao:.2f}")
    print(f"Valor em real: R$ {quantidade_real:.2f}")
    print(f"Valor em dólar: US$ {valor_dolar:.2f}")

if __name__ == "__main__":
    main()
