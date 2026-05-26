# Programa que apresenta saudação personalizada de acordo com o sexo

# Leitura do nome e sexo
NOME = input("Digite o nome da pessoa: ")
SEXO = input("Digite o sexo da pessoa (M/F): ").upper()

# Apresentação dos resultados
print("\n" + "="*50)
print("SAUDAÇÃO PERSONALIZADA")
print("="*50)

# Verificação do sexo e apresentação da mensagem
if SEXO == "M":
    print(f"Ilmo. Sr. {NOME}")
elif SEXO == "F":
    print(f"Ilma. Sra. {NOME}")
else:
    print("Sexo informado inválido")

print("="*50)
