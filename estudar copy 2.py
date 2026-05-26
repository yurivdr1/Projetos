marca = []
modelo = []
ano = []
preco = []
 
def menu():
    while True:
        print("\n--- SISTEMA DE GESTÃO: AGÊNCIA DE CARROS ---")
        print("1- Cadastrar Veículo")
        print("2- Exibir Veículos")
        print("3- Excluir Veículo")
        print("4- Sair")
       
        opcao = input("\nEscolha uma opção: ")
 
        if opcao == "1":
            # CADASTRO de veículo
            marca.append(input("Marca: "))
            modelo.append(input("Modelo: "))
            ano.append(int(input("Ano de Fabricação: ")))
            preco.append(float(input("Preço: R$ ")))
            print("\n Veículo cadastrado com sucesso!")
 
        elif opcao == "2":
            # EXIBIÇÃO dos veículos
            print("\n--- LISTA DE VEÍCULOS ---")
            if not modelo:
                print("O estoque está vazio.")
            else:
                for i in range(len(modelo)):
                    print(f"{i+1}. {marca[i]} {modelo[i]} | Ano: {ano[i]} | Preço: R$ {preco[i]:.2f}")
            print("-" * 30)
 
        elif opcao == "3":
            # EXCLUSÃO de veículo
            busca = input("Digite o nome do MODELO que deseja excluir: ")
           
            if busca in modelo:
                indice = modelo.index(busca)
               
                # Remove de todas as listas
                marca.pop(indice)
                modelo.pop(indice)
                ano.pop(indice)
                preco.pop(indice)
               
                print(f"\n Veículo '{busca}' removido com sucesso!")
            else:
                print(f"\n Erro: O veículo '{busca}' não foi encontrado.")
 
        elif opcao == "4":
            print("Encerrando o sistema... Até logo!")
            break 
       
        else:
            print(" Opção inválida! Tente novamente.")
 

menu()