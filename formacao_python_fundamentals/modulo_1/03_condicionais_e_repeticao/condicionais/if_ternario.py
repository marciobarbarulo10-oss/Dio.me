# If ternário: escolher entre dois valores numa única linha.

# Valores de exemplo para o código rodar
saldo = 2000
saque = 500

#Exemplo 1
status = "Sucesso" if saldo >= saque else "Falha"
print(f"{status} ao realizar o saque!")