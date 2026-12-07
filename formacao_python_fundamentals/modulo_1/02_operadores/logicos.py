# Operadores lógicos and, or e not, e o uso de parênteses para deixar a regra clara.

# Operador E
saldo = 1000
saque = 200
limite = 100

saldo >= saque and saque <= limite

# Operador OU
saldo = 1000
saque = 200
limite = 100

saldo >= saque or saque <= limite

# Operador Negação
not 1000 > 1500
not "saque 1500;"
not ""

# Parênteses 
saldo = 1000
saque = 250
limite = 200
conta_especial = True

saldo >= saque and saque <= limite or conta_especial and saldo >= saque
(saldo >= saque and saque <= limite) or (conta_especial and saldo >= saque)