def data_extenso(x):
    dia = x[0:2]  
    mes = x[2:4]
    ano = x[4:]

    return dia, mes, ano
a = True
b = True
c = True
while b == True: 
    while a and c == True:
        data_nascimento = input("Digite a data de nascimento no formato dd/mm/aaaa: ")
        teste = len(data_nascimento)
        if teste > 8 or teste < 8:
            print("Data inválida")
            c = False
        dia, mes, ano = data_extenso(data_nascimento)
        print(f"{dia} de {mes} de {ano}")
        a = False
    if a == False:
        continuar = int(input("Se deseja continuar digite um número positivo, caso contrário um negativo:"))
        if continuar >= 0:
            a = True
        else:
            print("Encerrando programa")
            b = False
    if c == False:
        refazer = int(input("Se deseja refazer digite um número positivo, caso contrário um negativo:"))
        if refazer >= 0:
            a = True
        else:
            print("Encerrando programa")
            b = False