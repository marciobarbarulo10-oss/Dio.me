# Entrada com input() e saída com print(), usando os parâmetros end e sep.

nome = input("Informe o seu nome: ")
idade = input("Informe sua idade: ")

print(nome, idade)
print("teste", end=" ")
print(nome, idade, end="...\n")
print(nome, idade, sep="#")
