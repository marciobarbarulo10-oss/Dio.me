# Função enumerate(): percorrer a lista com o índice e o valor juntos.

#função enumerate

carros = ["gol", "celta", "palio"]
for indice, carro in enumerate(carros):
   print(f"{indice}: {carro}")