# Printa o menu.
def menu():
    print()
    print("1. Adicionar contato: ")
    print("2. Exibir contato: ")
    print("3. Excluir contato: ")
    print("4. Alterar contato: ")
    print("5. Sair ")

# Printa menu da escolha do que alterar no contato.
def menu_alterar():
    print("1. Deseja trocar o nome do contato")
    print("2. Deseja adicionar especialidade")
    print("3. Deseja alterar a data de nascimento")
    print("4. Deseja excluir especialidade")
    print("5. Deseja voltar ao menu principal")

# Adiciona contato ao dicionário.
def adicionar_contato(dicionario):
    lista = []
    tupla = []
    email = input("Digite o email do contato: ")

    nome = input("Digite o nome do contato: ")
    lista.append(nome)

    nascimento = input("Digite a data de nascimento no formato dd/mm/aaaa: ")
    lista.append(nascimento)

    quantas_especialidades = 0
    quantas_especialidades = int(input("Digite quantas especialidades a serem digitadas: "))
    for i in range(quantas_especialidades):
        especialidade = input(f"Digite a especialidades {i+1}: ")
        tupla.append(especialidade)
    lista.append(tuple(tupla))
    dicionario[email] = lista
    return dicionario

# Exibe o contato escolhido.
def exibir_contato (dicionario):
    email = input("Digite o email do contato: ")
    if email in dicionario:
        for chave, valor in dicionario.items():
            print(f"Email: {chave} \nInformações: {valor}")
    else:
        print("O contato não existe!")
        return dicionario

# Exclui contato escolhido.
def excluir_contato(dicionario):
    email = input("Digite o email do contato: ")
    if email in dicionario:
        dicionario.pop(email)
        print(f"O contato {email} foi excluído com sucesso!")
        return dicionario
    else:
        print("O contato não existe!")
        return dicionario

# Altera o contato escolhido.
def alterar_contato(dicionario, menu1):
    email = input("Digite o email do contato: ")
    if email in dicionario:
        opcao = 0
        while opcao != '5':
            print(menu1)
            opcao = input("Escolha uma opção: ")
            if opcao == '1':
                novo_nome = input("Digite o novo nome do contato: ")
                dicionario[email][0] = novo_nome
                print()
                print(f"O nome do contato foi alterado!")
                print(dicionario[email])
            if opcao == '2':
                lista = list(dicionario[email][2])
                nova_especialidade = input("Digite uma a nova especialidade: ")
                lista.append(nova_especialidade)
                dicionario[email][2] = tuple(lista)
                print()
                print("A nova especialidade foi implementada!")
                print(dicionario[email])
            if opcao == '3':
                nova_data = input("Digite a nova data de nascimento no formato dd/mm/aaaa: ")
                dicionario[email][1] = nova_data
                print()
                print("A data de nascimento do contato foi alterada!")
                print(dicionario[email])
            if opcao == '4':
                lista = list(dicionario[email][2])
                print (lista)
                excluir_especialidade = int(input("Digite em qual posição está o contato: "))
                del lista[excluir_especialidade]
                print()
                print("A especialidade foi excluida com sucesso!")
                print(dicionario[email])
        print("Retornando ao menu principal!")
        return dicionario
    else:
        print("O contato não existe! \n Retornando ao menu principal!")
        return dicionario


# Main
dicionario = {}
opcao = 0
while opcao != '5':
    menu()
    opcao = input("Escolha uma opção: ")
    if opcao == '1':
        print()
        print(adicionar_contato(dicionario))
        print("O contato foi adicionado!")
    elif opcao == '2':
        print(exibir_contato(dicionario))
    elif opcao == '3':
        print(excluir_contato(dicionario))
    elif opcao == '4':
        menu_funcao = menu_alterar
        print(alterar_contato(dicionario, menu_funcao))

print("Fim do programa!")