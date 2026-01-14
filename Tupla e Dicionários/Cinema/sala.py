# Chave = Código
# Valores = Nome, Capacidade, Tipo da Exibição, Acessível

def menu_sala(dicionario_sala):
    opcao = 0
    while opcao != '6':
        print()
        print("1. Adicionar Sala")
        print("2. Alterar Sala")
        print("3. Excluir Sala")
        print("4. Mostra uma sala")
        print("5. Mostra todas as salas")
        print("6. Sair")
        
        opcao = input("Digite a opção escolhida: ")
        if opcao == '1':
            adicionar_sala(dicionario_sala)
        elif opcao == '2':
            alterar_sala(dicionario_sala)
        elif opcao == '3':
            excluir_sala(dicionario_sala)
        elif opcao == '4':
             mostrar_sala(dicionario_sala)
        elif opcao == '5':
            mostrar_todas_sala(dicionario_sala)

    print("Você saiu do Menu de Salas \nRetornando ao Menu Principal")
    print()
    return 0

def adicionar_sala(dicionario):
    codigo = input("Digite o código da sala: ")
    
    if codigo in dicionario:
        print("O código já existe, retornando ao menu!")

    else:
        nome_sala = input("Nome da sala: ")
        capacidade_sala = int(input("Digite a capacidade: "))
        tipo_exibicao = input("Digite o tipo da exibição: ")
        acessibilidade_sala = int(input("(SIM/NÃO)\n1. A sala tem recursos. \n2. A sala não tem recursos. \nDigite a opção: "))
        
        dicionario[codigo] = (nome_sala,capacidade_sala, tipo_exibicao, acessibilidade_sala)
        
        return dicionario

def alterar_sala(dicionario):
    codigo = input("Digite o código da sala que deseja alterar: ")
    
    if codigo in dicionario:
        tupla = dicionario[codigo]
        escolha_opcao = int(input("Qual valor deseja alterar?\n1. Código da sala\n2. Nome da sala\n3. Capacidade da sala\n4. Tipo de exibição\n5. Acessibilidade\nDigite sua opção: "))
        novo_valor = input("Digite o novo valor: ")

        if escolha_opcao == 1:
            dicionario.pop(codigo)
            dicionario[novo_valor] = tupla
            return dicionario
        elif escolha_opcao == 2:
            nova_tupla = (novo_valor, tupla[1], tupla[2], tupla[3])
        elif escolha_opcao == 3:
            nova_tupla = (tupla[0], novo_valor, tupla[2], tupla[3])
        elif escolha_opcao == 4:
            nova_tupla = (tupla[0], tupla[1], novo_valor, tupla[3])
        elif escolha_opcao == 5:
            nova_tupla = (tupla[0], tupla[1], tupla[2], novo_valor)
        else:
            print("Opção inválida, retornando ao menu!")
        
        dicionario[codigo] = nova_tupla

        return dicionario
    else:
        print("Este código não existe, retornando ao menu!")

def excluir_sala(dicionario):
    codigo = input("Digite o código da sala: ")
    
    if codigo in dicionario:
        dicionario.pop(codigo)
        print("A sala foi excluída!")

        return dicionario
    else:
        print("O código não existe, retornando ao menu!")
    
def mostrar_sala(dicionario):
    codigo = input("Digite o código da sala: ")
    if codigo in dicionario:
        for chave, valor in dicionario.items():
            if chave == codigo:
                print(f"Código: {chave} ")
                print(f"Nome da sala: {valor[0]}")
                print(f"Capacidade: {valor[1]}")
                print(f"Tipo de exebição: {valor[2]}")
                print(f"Recursos: {valor[3]}")
    else:
        print("O código não existe, retornando ao menu!")

def mostrar_todas_sala(dicionario):
    i = 0
    if len(dicionario) > 0:
        for chave, valor in dicionario.items():
            print(f"SALA {i+1}")
            print(f"Código: {chave}")
            print(f"Nome da sala: {valor[0]}")
            print(f"Capacidade: {valor[1]}")
            print(f"Tipo de exebição: {valor[2]}")
            print(f"Recursos: {valor[3]}")
            print()
    else:
        print("O código não existe, retornando ao menu!")