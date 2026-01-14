def pergunta():
    print("Digite uma frase em inglês para ser traduzida a língua dos piratas: ")

def traduzir(dic, frase):
    espaco_ponto = (" .,")
    lista = []
    palavra = ''
    for i in frase:
        if i not in espaco_ponto:
            palavra += i
        else:
            lista.append(palavra)
            palavra = ''
    
    pirata = ''
    for a in lista:
        x = dic.get(a)
        pirata += x
        pirata += ' '
    return pirata

def main():
    dicionario = {"sir": "matey", "hotel": "fleabag inn", "student": "swabbie", "boy": "matey", "madam": "proud beauty",
              "professor": "foul blaggart", "restaurant": "galley", "your": "yer", "excuse": "arr", "students": "swabbies",
               "are": "be", "lawyer": "foul blaggart", "the": "th'", "restroom": "head", "my": "me", "hello": "avast",
                "is": "be", "man": "matey" }
    pergunta()
    frase = input()
    print(traduzir(dicionario, frase))
main()