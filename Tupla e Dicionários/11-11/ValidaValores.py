import string

def ValidaInteiroPositivo(numero):
    if numero[0] == "+":
        numero = numero[1:]
    for i in numero:
        if i not in string.digits:
            return False
    
    return True