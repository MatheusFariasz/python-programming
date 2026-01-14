def funcao (x, y):
    ler = len(x)
    if ler == 0:
        return x
    else:
        if x[-1] == y:
            return x[:-1]
        else:
            return funcao(x[:-1], y) + x[-1]

#programa principal

string = input("Digite a string: ")
letra = input("Digite a letra: ")

print(funcao(string, letra))
