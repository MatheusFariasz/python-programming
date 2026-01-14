                     #chave  #valor
dic_estoque_frutas = {'banana':50, 'laranja': 12}
print(dic_estoque_frutas)
dic_estoque_frutas["melancia"]=7
print(dic_estoque_frutas)
dic_estoque_frutas["melancia"]=9
print(dic_estoque_frutas)

for fruta in dic_estoque_frutas: #default
    chave = fruta
    valor = dic_estoque_frutas[chave]
    print("Temos %d items do elemento %s no estoque."% (valor, chave))

print("------------------------------------------") #igual default

for fruta in dic_estoque_frutas.keys():
    chave = fruta
    valor = dic_estoque_frutas[fruta]
    print("Temos %d items do elemento %s no estoque."% (valor, chave))

print("******************************************") #valores

total = 0
for valor in dic_estoque_frutas.values():
    total += valor

print("Temos %d frutas no estoque."%(total))

print("//////////////////////////////////////////") #chave valor

for k in dic_estoque_frutas.items():
    print("Par chave-valor", k)

print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!") #transformar em lista

ks = list(dic_estoque_frutas.keys())
ks.append("Kiwi")
print("Lista de frutas:", ks)

for k in ks:
    print(k, ": ",dic_estoque_frutas.get(k, "Não tem"))

print("¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨")

print(list(dic_estoque_frutas.keys()))
print(list(dic_estoque_frutas.values()))
print(list(dic_estoque_frutas.items()))

for (k,v) in dic_estoque_frutas.items():
    print("Fruta ",k,"é vendida por: ",v)

for k in dic_estoque_frutas.keys():
    print("Fruta ",k,"é vendida por: ", dic_estoque_frutas[k])