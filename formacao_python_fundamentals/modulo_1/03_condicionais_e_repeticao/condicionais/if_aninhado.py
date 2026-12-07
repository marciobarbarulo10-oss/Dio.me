# If aninhado: uma condição dentro de outra, conforme o tipo de conta.

# Valores de exemplo para o código rodar
conta_normal = True
conta_universitaria = False
saldo = 500
saque = 700
cheque_especial = 450

#Exemplo 1
if conta_normal:
    if saldo >= saque:
        print("Saque realizado com sucesso!")
    elif saque <= (saldo + cheque_especial):
        print("Saque realizado com uso do cheque especial!")
elif conta_universitaria:
    if saldo >= saque: 
        print("Saque realizado com sucesso")
    else:
        print("Saldo insuficente!")