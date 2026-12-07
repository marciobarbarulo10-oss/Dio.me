# Interpolação com o método format(), por posição e por índice.

#Exemplo
nome = "Guilherme"
Idade = 28
profissao = "Programador"
linguagem = "Python"

print("Olá, me chamo {}. eu tenho {} anos de idade, trabalho como {} e estou matriculado no curso de {}.".format(nome,Idade,profissao,linguagem))

print("Olá, me chamo {3}. eu tenho {2} anos de idade, trabalho como {1} e estou matriculado no curso de {0}.".format(linguagem, profissao, Idade, nome))