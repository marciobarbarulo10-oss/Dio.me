# Método sort(): ordena a própria lista, inclusive ao contrário e por um critério (tamanho do texto).

linguagens = ["python", "js", "c", "java", "csharp"]

linguagens.sort()
print(linguagens)

linguagens.sort(reverse=True)
print(linguagens)

linguagens.sort(key=lambda x: len(x))
print(linguagens)

linguagens.sort(key=lambda x: len(x), reverse=True)
print(linguagens)