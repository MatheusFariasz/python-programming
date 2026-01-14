def qts_digitos (x):
    if x[0] == '-':
        x = x[1:]
    a = len(x)
    return a

numero = input("Digite um número inteiro: ")
print(f"O número tem {qts_digitos(numero)} digitos")
