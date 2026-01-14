import os

def menu():
    print("Menu:\n1 - Inserir carro\n2 - Exibir todos os carros\n3 - Exibir os carros mais velhos\n4 - Gravar dados em um arquivo\n5 - Ler dados de um arquivo\n6 - FIM")

def inserir_carros(dicionario_carros):
    placa = input("Digite a placa do carro: ")
    if placa in dicionario_carros:
        print("O carro já foi registrado!")
    else:
        marca = input("Digite a marca: ")
        modelo = input("Digite o modelo do carro: ")
        ano_carro = int(input("Digite o ano do carro: "))
        kilometragem = int(input("Digite a kilometragem rodada: "))
        dicionario_carros[placa] = [marca, modelo, [ano_carro, kilometragem]]
        return dicionario_carros

def exibir_todos(dicionario_carros):
    if len(dicionario_carros):
        soma = 0
        for chave,valor in dicionario_carros.items():
            print(f"PLACA: {chave}")
            print(f"MARCA: {valor[0]}")
            print(f"MODELO: {valor[1]}")
            print(f"ANO DO CARRO: {valor[2][0]}")
            print(f"KILOMETRAGEM: : {valor[2][1]}")
            soma += valor[2][1]
            print()
        print(f"Soma de todos os valores: {soma}")
        print()
    else:
        print("Não há carros registrados!")   

def exibir_velho(dicionario_carros):
    if len(dicionario_carros):
        validador = True
        mais_velho = []
        for chave, valor in dicionario_carros.items():
            if validador:
                menor_ano = valor[2][0]
                validador = False
            elif valor[2][0] < menor_ano:
                menor_ano = valor[2][0]
        
        for chave, valor in dicionario_carros.items():
            if valor[2][0] == menor_ano:
                mais_velho.append(chave)

        for i in mais_velho:
            print("INFORMAÇÕES DO(S) CARRO(S) MAIS VELHO(S):")
            print(f"PLACA: {i}")
            print(f"MARCA: {dicionario_carros[i][0]}")
            print(f"MODELO: {dicionario_carros[i][1]}")
            print(f"ANO DO CARRO: {dicionario_carros[i][2][0]}")
            print(f"KILOMETRAGEM: : {dicionario_carros[i][2][1]}")
            print()
    else:
        print("Não há carros registrados!")            

def gravar_arquivo(dicionario_carros):
    ref_arq = open("registro_carros.txt", "w")
    if len(dicionario_carros):
        for chave in dicionario_carros:
            dados = dicionario_carros[chave]
            linha = chave + '*' + dados[0] + '*' + dados[1] + '*' + str(dados[2][0]) + '*' + str(dados[2][1]) + '*' + '\n'
            ref_arq.write(linha)
    ref_arq.close()
    print("O arquivo foi registrado com sucesso!")


def ler_arquivo(dicionario_carros):
    ref_arq = open("registro_carros.txt" , "r")
    for linha in ref_arq:
        linha = linha[:-2]
        dados = linha.split('*')
        placa = dados[0]
        marca = dados[1]
        modelo = dados[2]
        modelo = dados[3]
        kilometragem = dados[4]
        dicionario_carros[placa] = [marca, modelo, [int(modelo), int(kilometragem)]]
    ref_arq.close()
    print("O arquivo foi lido com sucesso!")

def existe_arquivo(nome_arquivo):
    if os.path.exists(nome_arquivo):
        return True
    else:
        return False

dicionario_carros = {}

opcao = ''
while opcao != '6':
    menu()
    opcao = input("Digite a opção escolhida: ")
    if opcao == '1':
        inserir_carros(dicionario_carros)
    elif opcao == '2':
        exibir_todos(dicionario_carros)
    elif opcao == '3':
        exibir_velho(dicionario_carros)
    elif opcao == '4':
        gravar_arquivo(dicionario_carros)
    elif opcao == '5':
        if existe_arquivo('registro_carros.txt'):
            ler_arquivo(dicionario_carros)
        else:
            print("Não existe nenhum arquivo registrado!")
    else:
        print("A opção é inválida!")

print("ENCERRANDO O PROGRAMA!")
