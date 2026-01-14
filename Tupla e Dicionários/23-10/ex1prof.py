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
             
       
#============Programa Principal=========================================
            

dic_contatos={}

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

    
print('\n--- Fim do Programa ---')             