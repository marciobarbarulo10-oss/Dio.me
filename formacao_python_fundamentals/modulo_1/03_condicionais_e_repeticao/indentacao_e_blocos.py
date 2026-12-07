# Indentação: em Python o recuo define o que pertence a cada bloco.

#bloco em python 
#def sacar(self, valor: float) None:
    #if sel.saldo >= valor:
        #self.saldo -= valor

#exemplo: 
def sacar(valor):
    saldo = 500

    if saldo >= valor:
        print("valor sacado!")
        print("retire o seu dinheiro na boca do caixa")

    print("Obrigado por ser nosso cliente, tenha um bom dia!")

def depositar(valor):
    saldo = 500
    saldo += valor

sacar(100)