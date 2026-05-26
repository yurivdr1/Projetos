# Programa de controle de aprovação com possibilidade de exame

# Leitura das quatro notas bimestrais
N1 = float(input("Digite a nota do 1º bimestre: "))
N2 = float(input("Digite a nota do 2º bimestre: "))
N3 = float(input("Digite a nota do 3º bimestre: "))
N4 = float(input("Digite a nota do 4º bimestre: "))

# Cálculo da primeira média
MD1 = (N1 + N2 + N3 + N4) / 4

# Apresentação dos resultados
print("\n" + "="*50)
print("RESULTADO ESCOLAR")
print("="*50)
print(f"Nota 1º bimestre: {N1}")
print(f"Nota 2º bimestre: {N2}")
print(f"Nota 3º bimestre: {N3}")
print(f"Nota 4º bimestre: {N4}")
print("-"*50)
print(f"Primeira média: {MD1:.2f}")
print("-"*50)

# Verificação da situação do aluno
if MD1 >= 7:
    print("Situação: APROVADO")
    print(f"Média final: {MD1:.2f}")
else:
    # Solicita nota de exame
    NE = float(input("Nota insuficiente. Digite a nota do exame: "))
    
    # Calcula segunda média
    MD2 = (MD1 + NE) / 2
    
    print("-"*50)
    print(f"Nota do exame: {NE}")
    print(f"Segunda média (MD1 + NE)/2: {MD2:.2f}")
    print("-"*50)
    
    # Verifica situação após exame
    if MD2 >= 5:
        print("Situação: APROVADO EM EXAME")
    else:
        print("Situação: REPROVADO")
    
    print(f"Média final: {MD2:.2f}")

print("="*50)
