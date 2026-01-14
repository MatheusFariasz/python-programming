def mostrar_menu():
    print("1. Adicionar contato\n2. Exibir contato\n3. Excluir Contato\n4. Alterar Contato\n5. Sair")
#######################################################################################################################################

def novo_contato(dc):
    print("\n Novo Contato \n")
    

#######################################################################################################################################

dicionario = {}
opcao = 0
while opcao != 5:
    mostrar_menu()
    opcao = int(input("Escolha uma opção: "))
    if opcao == 1:
        novo_contato(dicionario)
        print(dicionario)
