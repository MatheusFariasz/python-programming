listaA = []
listaB = []
listaC = []
lista_10 = []
lista_soma = []

print("Digite os 5 primeiros números")
for i in range (5):
    num = int(input("Digite um número inteiro positivo ou negativo: "))
    listaA.append(num)

print("Digite os outros 5 números")
for i in range (5):
    num = int(input("Digite um número inteiro positivo ou negativo: "))
    listaB.append(num)

print("Agora digite uma sequência de 10 números")
for i in range (10):
    num = int(input("Digite um número inteiro positivo ou negativo: "))
    lista_10.append(num)

listaA_junta = listaA + lista_10[:5]
listaB_junta = listaB + lista_10[5:]

for i in range (10):
    lista_soma.append(listaA_junta[i] + listaB_junta[i])

print(f"Lista A: {listaA_junta}")
print(f"Lista B: {listaB_junta}")
print(f"Lista C: {lista_soma}")

