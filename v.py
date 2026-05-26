# Programa que calcula a potência de um número

# Leitura dos valores
BASE = int(input("Digite o valor da base (inteiro): "))
EXPOENTE = int(input("Digite o valor do expoente (inteiro): "))

# Cálculo da potência
RESULTADO = BASE ** EXPOENTE

# Apresentação do resultado
print("\n" + "="*50)
print("CÁLCULO DE POTÊNCIA")
print("="*50)
print(f"Base: {BASE}")
print(f"Expoente: {EXPOENTE}")
print("-"*50)
print(f"{BASE} elevado a {EXPOENTE} = {RESULTADO}")
print("="*50)
