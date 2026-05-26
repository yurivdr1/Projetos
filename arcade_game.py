produtos = []
quantidades = []
locais = []
 
# Definimos o limite minimo
LIMITE_MINIMO = 5
 
def adicionar_produto(nome, qtd, local):
    produtos.append(nome)
    quantidades.append(qtd)
    locais.append(local)
 
def verificar_sistema():
    print("--- Verificação de Estoque Baixo ---")
    estoque_baixo = False
   
    for i in range(len(produtos)):
        if quantidades[i] <= LIMITE_MINIMO:
            print(f"ALERTA: O item '{produtos[i]}' está com apenas {quantidades[i]} unidades.")
            print(f"Local de retirada: {locais[i]}")
            print("-" * 20)
            estoque_baixo = True
           
    if not estoque_baixo:
        print("Todos os itens estão com estoque adequado.")
 
# Adicionando os itens
adicionar_produto("Papel A4", 12, "Prateleira 1")
adicionar_produto("Caneta", 3, "Gaveta A")
adicionar_produto("Mouse", 2, "Armário 3")
 
verificar_sistema()