# Programa que calcula a velocidade de um projétil em m/s

# Leitura dos dados de entrada
DISTANCIA = float(input("Digite a distância em quilômetros (km): "))
TEMPO = float(input("Digite o tempo em minutos (min): "))

# Cálculo da velocidade usando a fórmula fornecida
# VELOCIDADE = (DISTÂNCIA * 1000) / (TEMPO * 60)
VELOCIDADE = (DISTANCIA * 1000) / (TEMPO * 60)

# Apresentação do resultado
print("\n" + "="*50)
print("CÁLCULO DA VELOCIDADE DO PROJÉTIL")
print("="*50)
print(f"Distância: {DISTANCIA} km")
print(f"Tempo: {TEMPO} min")
print("-"*50)
print(f"Velocidade: {VELOCIDADE:.2f} m/s")
print("="*50)
