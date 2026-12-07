# Laço for percorrendo um texto e mostrando só as vogais.

#Exemplo
texto = input("Informe um texto: ")
VOGAIS = "AEIOU"

for letra in texto:
    if letra.upper() in VOGAIS:
        print(letra, end="")
print()