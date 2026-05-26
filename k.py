def calcular_conversao(valor_dolar, cotacao):
    """Converte valor em dólar para real usando a cotação fornecida"""
    return valor_dolar * cotacao

def main():
    print("=== Conversor de Dólar para Real ===\n")
    
    # Solicita a cotação do dólar
    cotacao = float(input("Digite a cotação do dólar (US$ 1 = R$ ?): "))
    
    # Solicita a quantidade de dólares
    quantidade_dolar = float(input("Digite a quantidade de dólares disponível (US$): "))
    
    # Calcula a conversão
    valor_real = calcular_conversao(quantidade_dolar, cotacao)
    
    # Apresenta o resultado
    print(f"\n--- Resultado da Conversão ---")
    print(f"Cotação: US$ 1 = R$ {cotacao:.2f}")
    print(f"Valor em dólar: US$ {quantidade_dolar:.2f}")
    print(f"Valor em real: R$ {valor_real:.2f}")

if __name__ == "__main__":
    main()