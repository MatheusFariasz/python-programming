import sala
import sessao
import filmes
import consulta

def menu():
    print()
    print("1. Submenu Sala")
    print("2. Submenu Filmes")
    print("3. Submenu Sessão")
    print("4. Submenu Consulta")
    print("5. Sair")

dicionario_sala = {}
dicionario_filme = {}
lista_sessão = []
opcao = 0
while opcao != '5':
    menu()
    opcao = input("Digite a opção: ")
    if opcao == '1':
        sala.menu_sala(dicionario_sala)
    if opcao == '2':
        filmes.menu_filmes(dicionario_filme)