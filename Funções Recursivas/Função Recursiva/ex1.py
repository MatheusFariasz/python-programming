def funcao (x, y):
    if x[-1] == y:
        return x[:-1]
    else:
        return funcao(x[:-1], y) + x[-1]
    
string = input("Digite a string: ")
letra = input("Digite a letra a ser retirada: ")

print(funcao(string, letra))