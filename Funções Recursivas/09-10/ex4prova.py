def funcao (x, y):
    if x <= 0:
        return x
    else:
        if x[0] in y:
            return funcao(x[:-1], y)
        else:
            return  x[0] + funcao(x[:1], y)

#programa principal

string = input("Digite a string: ")
letra = input("Digite a letra: ")

print(funcao(string, letra))
