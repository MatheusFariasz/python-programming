# Faça um programa que recebe uma string de entrada e verifica se ela é composta
# apenas por caracteres distintos (por ex. "Pernambuco", "escola", "mesa"). Se não houver
# repetição de caracteres, o programa deverá emitir a mensagem "Não há repetição de
# caracteres na string!". Caso contrário, o programa deve imprimir os caracteres que se
# repetem na string.

texto=input("Digite a string: ")



for i in texto:
    if i == texto[i]