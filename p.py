def reajustar_salario(salario_atual, percentual_reajuste):
    return salario_atual * (1 + percentual_reajuste / 100)
def main():
    salario_atual = float(input("Digite o salário atual do funcionário: R$ "))
    percentual_reajuste = float(input("Digite o percentual de reajuste (em %): "))
    novo_salario = reajustar_salario(salario_atual, percentual_reajuste)
    print(f"O novo salário após o reajuste é: R$ {novo_salario:.2f}")
if __name__ == "__main__":    main()