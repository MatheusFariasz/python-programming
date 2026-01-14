import os
def menu():
    print()
    print("1. Cadastrar novo aluno")
    print("2. Calcular a média de todos estudantes")
    print("3. Estudantes abaixo da média")
    print("4. Menor e Maior média")
    print("5. Carregar dados")
    print("6. Sair")

def cadastrar_aluno(dicionario):
    nome = input("Digite o nome do aluno: ")

    if nome in dicionario:
        print("Esse aluno já foi cadastrado, retornando ao menu!")

    else:
        lista = []
        prontuario = input("Digite o prontuário do aluno: ")
        for i in range(4):
            nota = float(input(f"Digite a nota {i+1} de {4-i}: ")) 
            lista.append(nota)

        dicionario[nome] = (prontuario, lista)

        return dicionario

def calcular_media(dicionario):
    if len(dicionario):
        media = 0
        soma = 0
        for chave, valor in dicionario.items():
            soma = valor[1][0] + valor[1][1] + valor[1][2] + valor[1][3]
            media = soma/4
            print(f"O aluno {chave}, teve a média de: {media}")
    else:
        print("Não há nenhum aluno registrado!")

def abaixo_media(dicionario):
    if len(dicionario):
        media = 0
        soma = 0
        for chave, valor in dicionario.items():
            soma = valor[1][0] + valor[1][1] + valor[1][2] + valor[1][3]
            media = soma/4
            if media < 6:
                print(f"O aluno {chave}, ficou abaixo da média com: {media}")

    else:
        print("Não há nenhum aluno registrado!")

def maior_menor(dicionario):
    if len(dicionario):
        media = 0
        soma = 0
        maior_media = 0
        nome_maior = ''
        validador1 = True
        for chave, valor in dicionario.items():
            soma = valor[1][0] + valor[1][1] + valor[1][2] + valor[1][3]
            media = soma/4
            if validador1:
                maior_media = media
                validador1 = False
            if media > maior_media:
                maior_media = media
                nome_maior = chave

        lista_maiores = []
        for chave, valor in dicionario.items():
            if valor == maior_media:
                lista_maiores.append(valor)
        
        print(f"O aluno {nome_maior}, teve a maior média: {maior_media}")

        media = 0
        soma = 0
        menor_media = 0
        nome_menor = ''
        validador2 = True
        for chave, valor in dicionario.items():
            soma = valor[1][0] + valor[1][1] + valor[1][2] + valor[1][3]
            media = soma/4
            if validador2:
                menor_media = media
                validador2 = False
            if media < menor_media:
                menor_media = media
                nome_menor = chave
        print(f"O aluno {nome_menor}, teve a menor média: {menor_media}")

    else:
        print("Não há nenhum aluno registrado!")

def ler_arquivo(dicionario):
    ref_arq = open('Turma_ALG.txt' , 'r')
    for linha in ref_arq:
        linha = linha[:-2]
        dados = linha.split('*')
        nome = dados[0]
        prontuario = dados[1]
        nota1 = dados[2]
        nota2 = dados[3]
        nota3 = dados[4]
        nota4 = dados[5]

        dicionario[nome] = (prontuario, [float(nota1), float(nota2), float(nota3), float(nota4)])
    print("Os dados foram carregados com sucesso!")

def existe_arquivo(nome_arquivo):
    if os.path.exists(nome_arquivo):
        return True
    else:
        return False

dicionario = {}
opcao = 0
while opcao != '6':
    menu()
    opcao = input("Escolha uma opção: ")
    if opcao == '1':
        cadastrar_aluno(dicionario)
    if opcao == '2':
        calcular_media(dicionario)
    if opcao == '3':
        abaixo_media(dicionario)
    if opcao == '4':
        maior_menor(dicionario)
    if opcao == '5':
        if existe_arquivo("Turma_ALG.txt"):
            ler_arquivo(dicionario)
        else:
            print("Não há dados a serem carregados")

if len(dicionario):
    ref_arq = open('Turma_ALG.txt' , 'w')
    for nome in dicionario:
        dados = dicionario[nome]
        notas = str(dados[1][0]) + '*' + str(dados[1][1])  + '*' + str(dados[1][2]) + '*' + str(dados[1][3])
        linha = nome + '*' + dados[0] + '*' + notas + '&' + '\n'
        ref_arq.write(linha)
    ref_arq.close()
else:
    print("Não existe alunos para serem gravados! ")

print("O PROGRAMA FOI ENCERRADO!")