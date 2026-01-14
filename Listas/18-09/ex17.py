contato = []
numero = [1, 2, 3, 4, 5]
agenda = [contato, numero]
verificacao1 = True

while True:
    print("1- Incluir contato e telefone")
    print("2- Alterar um telefone de um contato")
    print("3- Excluir um telefone de um contato")
    print("4- Consultar os telefones de um contato")
    print("5- Listar todos os contatos e seus respecƟvos telefones")
    print("6 – FIM")
    opcao = int(input("Digite a opção desejada: "))

    if opcao == 1:
        nome = input("Digite o nome do contato: ")
        contato.append(nome)
        num = input("Digite o número para este contato: ")
        numero.append(num)
        while verificacao1 == True:
            print("1- Deseja adicionar mais números?")
            print("2- Encerrar programa") 
            opcao1 = int(input("Digite a opção desejada: "))
            if opcao1 == 2 or opcao1 > 2 or opcao1 < 1:
                print("Adicionar números ENCERRADO.")
                print()
                verificacao1 = False
            if opcao1 == 1:
                num = input("Digite o número para este contato: ")
                numero.append(num)
                print()

    if opcao == 2:
        i = 1
        print("Qual contato você deseja alterar: ")
        for i in range (len(numero)):
            print(f"Número {i}° {numero[i]}")
