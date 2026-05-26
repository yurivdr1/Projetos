# Programa que converte pés para metros

# Constante de conversão
PE_PARA_METRO = 0.3048

# Leitura do valor em pés
PIES = float(input("Digite o valor em pés: "))

# Conversão para metros
METROS = PIES * PE_PARA_METRO

# Apresentação do resultado
print("\n" + "="*50)
print("CONVERSÃO DE PÉS PARA METROS")
print("="*50)
print(f"Valor em pés: {PIES}")
print(f"Fator de conversão: 1 pé = {PE_PARA_METRO} metro")
print("-"*50)
print(f"{PIES} pé(s) = {METROS:.4f} metro(s)")
print(f"{PIES} pé(s) = {METROS * 100:.2f} centímetro(s)")
print("="*50)
