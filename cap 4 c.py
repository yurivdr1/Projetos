# Programa que calcula a média escolar e determina situação do aluno

# Leitura das quatro notas bimestrais
N1 = float(input("Digite a nota do 1º bimestre: "))
N2 = float(input("Digite a nota do 2º bimestre: "))
N3 = float(input("Digite a nota do 3º bimestre: "))
N4 = float(input("Digite a nota do 4º bimestre: "))

# Cálculo da média aritmética
MD = (N1 + N2 + N3 + N4) / 4

# Apresentação dos resultados
print("\n" + "="*50)
print("RESULTADO ESCOLAR")
print("="*50)
print(f"Nota 1º bimestre: {N1}")
print(f"Nota 2º bimestre: {N2}")
print(f"Nota 3º bimestre: {N3}")
print(f"Nota 4º bimestre: {N4}")
print("-"*50)

# Verificação da situação do aluno
if MD >= 5:
    print("Situação: APROVADO")
else:
    print("Situação: REPROVADO")

print(f"Média obtida: {MD:.2f}")
print("="*50)
