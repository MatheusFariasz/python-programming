# Faça um programa em Python que solicite ao usuário um número inteiro positivo e
# mostre na tela: a. Quantas centenas, dezenas e unidades compõem o número informado;
# b. Calcule a soma de todos os dígitos do número; c. Verifique se o número é divisível
# por 3 e por 5, exibindo mensagens apropriadas para cada caso; d. Exiba o dígito
# correspondente à posição das centenas (caso exista) e o dígito correspondente à posição
# das unidades.

numero_string=input("Digite um número inteiro positivo: ")

if numero_string.isdigit() and len(numero_string) == 4:
    numero = int(numero_string)
    
    milhar = int(numero_string [0])
    centenas = int(numero_string[1])
    dezena = int(numero_string[2])
    unidade = int(numero_string[3])

soma = unidade + dezena + centenas + milhar

print(f"Milhar: {milhar}")
print(f"Centena: {centenas}")
print(f"Dezena: {dezena}")
print(f"Unidade: {unidade}")
print(f"Soma dos digitos: {soma}")

if numero % 3 == 0:
    print(f"O número é divisível por 3: Sim")
else:
    print(f"O numero é divisível por 3: Não")

if numero % 5 == 0:
    print(f"O número é divisível por 5: Sim")
else:
    print(f"O numero é divisível por 5: Não")