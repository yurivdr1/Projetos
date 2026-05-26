from datetime import datetime

def calcular_idade(ano_nascimento):
    ano_atual = datetime.now().year
    idade = ano_atual - ano_nascimento
    return idade

def determinar_fila(idade):
    if idade < 60:
        return "Fila Normal"
    elif 60 <= idade < 80:
        return "Fila Especial"
    else:  # idade >= 80
        return "Fila 80+"

def main():
    print("=" * 50)
    print("   SISTEMA DE FILA DE ATENDIMENTO   ")
    print("=" * 50)
    
    while True:
        print("\n--- Nova Pessoa ---")
        
        # Solicita o nome
        nome = input("Digite o nome da pessoa: ").strip()
        
        # Validação do ano de nascimento
        while True:
            try:
                ano_nascimento = int(input("Digite o ano de nascimento (ex: 1985): "))
                if ano_nascimento > datetime.now().year:
                    print("❌ Ano de nascimento não pode ser no futuro!")
                    continue
                if ano_nascimento < 1900:
                    print("❌ Ano de nascimento inválido!")
                    continue
                break
            except ValueError:
                print("❌ Por favor, digite apenas números para o ano!")
        
        # Calcula a idade
        idade = calcular_idade(ano_nascimento)
        
        # Determina a fila
        fila = determinar_fila(idade)
        
        # Exibe o resultado
        print("\n" + "-" * 40)
        print(f"✅ {nome}")
        print(f"   Idade: {idade} anos")
        print(f"   Fila: {fila}")
        print("-" * 40)
        
        # Pergunta se deseja continuar
        continuar = input("\nDeseja cadastrar outra pessoa? (s/n): ").strip().lower()
        if continuar != 's':
            print("\n👋 Programa encerrado. Obrigado!")
            break

# Executa o programa
if __name__ == "__main__":
    main()