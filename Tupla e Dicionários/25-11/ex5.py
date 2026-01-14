def filtrar_dicionario(dicionario_entrada, lista_chaves):
    dicionario_saida = {}
    i = 0
    while i < len(lista_chaves):
        dicionario_saida[lista_chaves[i]] = dicionario_entrada[lista_chaves[i]]
        i += 1
    return dicionario_saida

dicionario_entrada = { 1:['A'], 2:['B','C'], 3:['D','E','F'], 4:[], 5:['G'] }
lista_chaves = [2,4,5]

dicionario_saida = filtrar_dicionario(dicionario_entrada, lista_chaves)

print("Dicionário de entrada:", dicionario_entrada)
print("Lista de chaves para filtrar:", lista_chaves)
print("Dicionário filtrado:", dicionario_saida) 