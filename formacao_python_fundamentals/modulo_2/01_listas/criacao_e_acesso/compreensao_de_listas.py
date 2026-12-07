# Compreensão de listas: o mesmo filtro de números pares escrito com laço e numa linha só.

#Compreensão de listas

numeros = [1, 30, 21, 2, 9, 65, 34]
pares = []
for numero in numeros:
    if numero %2 == 0:
        pares.append(numero)

print(pares)

# O mesmo filtro com compreensão de lista
pares = [numero for numero in numeros if numero % 2 == 0]
print(pares)