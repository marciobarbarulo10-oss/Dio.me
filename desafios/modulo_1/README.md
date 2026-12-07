# Desafio do Módulo 1: analisador de frases

Temas usados: variáveis, operadores, condicionais, laços e métodos de string.

## O programa

Um menu no terminal que repete até a pessoa escolher sair:

```
[1] Analisar uma frase
[0] Sair
```

Ao escolher 1, o programa pede uma frase e mostra:

1. A frase sem espaços nas pontas, em maiúsculas e em formato de título.
2. A quantidade de letras, de vogais e de consoantes (espaços e pontuação não contam).
3. A frase invertida.
4. Se a frase é um palíndromo, ignorando espaços e maiúsculas ("Ame a ema" é; "Python" não é).

## Regras

- Use `while` para o menu e `for` para contar as letras.
- Opção inválida mostra uma mensagem e volta ao menu, sem encerrar o programa.
- Frase vazia mostra um aviso em vez das contagens.

## Exemplo de execução

```
[1] Analisar uma frase
[0] Sair
: 1
Digite uma frase: Ame a ema
Maiúsculas: AME A EMA
Título: Ame A Ema
Letras: 7 | Vogais: 5 | Consoantes: 2
Invertida: ame a emA
É palíndromo: sim
```

## Para ir além

Separe cada parte numa função (`contar_vogais(frase)`, `eh_palindromo(frase)`). Assim dá para escrever testes que conferem cada função sem precisar digitar no terminal.
