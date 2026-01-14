import os

def mostra_menu():
    print("\n\nAgenda de Contatos:\n")
    print("1 - Adicionar Contato")
    print("2 - Exibir Contato")
    print("3 - Excluir Contato")
    print("4 - Alterar Contato")
    print("5 - Sair")

#=====================================================================
def existe_contato(dc, email):
    if email in dc:
        return True
    else:
        return False
    
#=====================================================================
def insere_contato(dc):
    print("\nNovo contato\n")
    email=input('E-mail do contato: ')
    if existe_contato(dc, email):
        print("Contato já cadastrado!!!")
    else:
        dados=[]
        nome=input('Nome: ')
        dt=input('Data de nascimento (DD/MM/AAAA): ')
        n=int(input('Quantidade de especialidades: '))
        especialidades=[]
        for i in range(n):
            esp=input(f'Especialidade {i+1}: ')
            v_hora=float(input('Valor da hora: '))
            tupla=(esp, v_hora)
            especialidades.append(tupla)
        dados.append(nome)
        dados.append(dt)
        dados.append(especialidades)
        #insere no dicionario
        dc[email]=dados
    

#=====================================================================
def exibe_contato(dc, email):

    if existe_contato(dc, email):
        dados=dc[email]
        # mostre os dados formatados
    else:
        print("Contato não cadastrado!!!")
    input("Aperte qualquer tecla para continuar...")

#=====================================================================
def exclui_contato(dc, email):    
    print("\nExcluir contato")

    if existe_contato(dc, email):
        dados=dc[email]
        # mostre os dados formatados
        opc=input("\nConfirma a exclusão do contato (S/N)?")
        if opc.upper() == 'S':
          del dc[email]
          print("Contato removido com sucesso!!!")
    else:
        print("Contato não cadastrado!!!")
    input("Aperte qualquer tecla para continuar...")


#=====================================================================
def altera_contato(dc, email):    
    print("\nAlterar contato")

    if existe_contato(dc, email):
        dados=dc[email]
        # mostre os dados formatados
        # pergunte o que ela deseja alterar e altere somente um item por vez
        print("Contato alterado com sucesso!!!")
    input("Aperte qualquer tecla para continuar...")


#=====================================================================
def grava_arquivo(dc):
    ref_arq=open("contatos_serviços.txt",'w')
    if len(dc):
        for email in dc:
           dados=dc[email]
           linha= email + '*' + dados[0] + '*' + dados[1] + '*'
           esp=dados[2]
           for tupla in esp:
               linha= linha + tupla[0] + "#" + str(tupla[1]) + "&"
           linha = linha + '\n'
           ref_arq.write(linha)
    ref_arq.close()

#=====================================================================
def le_arquivo(dc):
    ref_arq=open("contatos_serviços.txt",'r')

    for linha in ref_arq:
        linha = linha[:-2]   #tira o & e o \n
        dados= linha.split('*')
        email=dados[0]
        nome=dados[1]
        datanasc=dados[2]
        esp=dados[3].split('&')
        especialidades=[]
        for t in esp:
            aux=t.split('#')
            especialidades.append((aux[0],float(aux[1])))
        dc[email]=[nome, datanasc, especialidades]
    ref_arq.close()

#=====================================================================

def existe_arquivo(nome_arq):
    if os.path.exists(nome_arq):
        return True
    else:
        return False
       

#============Programa Principal=========================================

# o dicionário sempre começa vazio
dic_contatos={}

# se o arquivo de dados existir, carrega para memória
if existe_arquivo('contatos_serviços.txt'):
    le_arquivo(dic_contatos)
    print('Dados carregados com sucesso!!!')
    
opc=0
while opc != '5':
    mostra_menu()
    opc=input("\nEscolha uma opção: ")
    if opc == '1':
        insere_contato(dic_contatos)
        print(dic_contatos)
    elif opc == '2':
        contato=input("Digite o e-mail do contato: ")
        exibe_contato(dic_contatos, contato)
    elif opc == '3':
        contato=input("Digite o e-mail do contato: ")
        exclui_contato(dic_contatos, contato)
    elif opc == '4':
        contato=input("Digite o e-mail do contato: ")
        altera_contato(dic_contatos, contato)

grava_arquivo(dic_contatos)    
print('\n--- Fim do Programa ---')             