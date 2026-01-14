def menu():
    print()
    print("1. Deseja incluir novo contato")
    print("2. Deseja incluir novo número")
    print("3. Deseja excluir número")
    print("4. Deseja excluir contato")
    print("5. Deseja visualizar os telefones")
    print("6. Deseja encerrar o programa")

def incluirNovoNome(dicionario):
    nome = input("Digite o nome: ")
    numero = input("Digite o número de telefone: ")
    dicionario[nome] = numero
    return dicionario

def incluirTelefone(dicionario):
    procurar = input("Digite o nome do contato: ")
    if procurar in dicionario:
        novo_numero = input(f"Digite outro número ao contato {procurar}: ")
        dicionario[procurar] += novo_numero
        return (dicionario)
    else:
        print("Este nome não foi encontrado, deseja acrescenta-lo aos contatos?")
        adicionar_dnv = input("SIM 1 | NÃO 2: ")
        if adicionar_dnv == '1':
            incluirNovoNome(dicionario)
        else:
            return ()






dicionario = {}
opcao = 0
while opcao != '6':
    menu()
    opcao = input("Escolha uma opção: ")
    if opcao == '1':
        print("Sua agenda telefônica ficou: \n",incluirNovoNome(dicionario))
    if opcao == '2':
        print("Sua agenda telefônica ficou: \n", incluirTelefone(dicionario))
