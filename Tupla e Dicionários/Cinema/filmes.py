def menu_filmes(dicionario_filmes):
    opcao = 0
    while opcao != '6':
        print()
        print("1. Adicionar Filme")
        print("2. Alterar Filme")
        print("3. Excluir Filme")
        print("4. Mostra um Filme")
        print("5. Mostra todos os Filmes")
        print("6. Sair")
        
        opcao = input("Digite a opção escolhida: ")
        if opcao == '1':
            adicionar_filme(dicionario_filmes)
        elif opcao == '2':
            alterar_filme(dicionario_filmes)
        elif opcao == '3':
            excluir_filme(dicionario_filmes)
        elif opcao == '4':
            mostrar_filme(dicionario_filmes)
        # elif opcao == '5':
        #     mostrar_todos_filmes(dicionario_filmes)

    print("Você saiu do Menu de Salas \nRetornando ao Menu Principal")
    print()
    return

def adicionar_filme(dicionario):
    nome_filme = input("Digite o nome do filme: ")
    ano_lancamento = input("Digite o ano de lançamento do filme: ")

    tupla = (nome_filme, ano_lancamento)

    if tupla in dicionario:
        print("O filme já está listado, retornando ao menu!")

    else:
        lista = []
        custo_producao = input("Digite o custo de produção do filme: ")
        diretor_filme = input("Digite o nome do diretor do filme: ")
        
        i = 0
        quantidade_atores = int(input("Digite a quantidade de atores que serão listados: "))
        for i in range(quantidade_atores):
            atores_filme = input(f"Digite o nome do ator {i+1}: ")
            if atores_filme == '':
                print("O nome do ator não foi registrado")
            else:
                print("O nome do ator foi registrado")
                lista.append(atores_filme)

        dicionario[tupla] = [custo_producao, diretor_filme, lista]
        
        return dicionario

def alterar_filme(dicionario):
    filme = input("Digite o filme que deseja alterar: ")

    for chave, valor in dicionario.items():
        if chave[0].lower() == filme.lower():
            escolha_opcao = int(input("Qual valor deseja alterar?\n1. Nome do filme\n2. Ano de lançamento\n3. Custo de produção\n4. Diretor\n5. Atores\nDigite sua opção: "))
        
        else:
            print("O filme não está listado, retornando ao menu!")
            return 0

    posicao = 0
    if escolha_opcao == 1:
                novo_valor = input("Digite o nome do filme: ")
                dicionario[chave[0]] = novo_valor
    elif escolha_opcao == 2:
                novo_valor = input("Digite o ano de lançamento: ")
                dicionario[chave[1]] = novo_valor
    elif escolha_opcao == 3:
                novo_valor = input("Digite o custo de produção: ")
                dicionario[chave][0] = novo_valor
    elif escolha_opcao == 4:
                novo_valor = input("Digite o diretor: ")
                dicionario[chave][1] = novo_valor
    elif escolha_opcao == 5:
        for i in dicionario[chave][2]:
            posicao += 1
            print(f"Ator {j}: {i}")
        while valor != 0:
            valor = int(input("Digite a posição que o ator está: "))

            if valor != 0:
                novo_valor = input("Digite o novo nome: ")
                dicionario[chave][2][valor-1] = novo_valor
                return dicionario

            else:
                print("Saindo!")
                return dicionario

def excluir_filme(dicionario):
    filme = input("Digite o filme que deseja excluir: ")

    for chave, valor in dicionario.items():
        if chave[0].lower() == filme.lower():
            remover = chave
        else:
            print("O filme não existe, retornando ao menu!")

    dicionario.pop(remover)
    print("O filme foi excluído!")

    print(dicionario)
    return dicionario

def mostrar_filme(dicionario):
    filme = input("Digite o nome da filme: ")

    posicao = 0
    for chave, valor in dicionario.items():
        if chave[0].lower() == filme.lower():
                print(f"Nome do filme: {chave[0]} ")
                print(f"Ano de lançamento: {chave[1]}")
                print(f"Custo de produção: {valor[0]}")
                print(f"Diretor do filme: {valor[1]}")
                
                for i in valor[2]:
                    posicao += 1
                    print(f"Ator {j}: {i}")

    else:
        print("O código não existe, retornando ao menu!")

# def mostrar_todos_filmes(dicionario):
#    a