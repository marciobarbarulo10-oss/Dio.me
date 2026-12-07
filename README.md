# Dio.me

Exercícios da formação **Python Fundamentals**, da DIO. Cada pasta é um tema do curso, com os exemplos das aulas refeitos por mim, um comentário no topo de cada arquivo e um README que resume o tema.

## Módulo 1

| Tema | O que pratiquei |
| --- | --- |
| [Conhecendo a linguagem Python](formacao_python_fundamentals/modulo_1/01_conhecendo_a_linguagem/) | tipos de dados, variáveis e constantes, conversão de tipos, entrada e saída, modo interativo |
| [Tipos de operadores](formacao_python_fundamentals/modulo_1/02_operadores/) | aritméticos, de comparação, de atribuição, lógicos, de identidade e de associação |
| [Estruturas condicionais e de repetição](formacao_python_fundamentals/modulo_1/03_condicionais_e_repeticao/) | if, elif, else, if aninhado e ternário; for, while, range e o else dos laços |
| [Strings e fatiamento](formacao_python_fundamentals/modulo_1/04_strings/) | métodos da classe str, interpolação (%, format e f-string), fatiamento e strings de múltiplas linhas |

## Módulo 2

| Tema | O que pratiquei |
| --- | --- |
| [Listas](formacao_python_fundamentals/modulo_2/01_listas/) | criação e acesso, fatiamento, índices negativos, listas aninhadas, compreensão de listas, enumerate e os métodos da classe list |
| [Tuplas](formacao_python_fundamentals/modulo_2/02_tuplas/) | criação, fatiamento, tuplas aninhadas e os métodos count e index |
| [Conjuntos](formacao_python_fundamentals/modulo_2/03_conjuntos/) | em andamento |

## Desafios

Um programa pequeno por módulo, juntando os temas estudados. Veja os enunciados em [desafios](desafios/).

## Como rodar

Python 3, sem dependências externas. Cada arquivo roda sozinho:

```bash
python formacao_python_fundamentals/modulo_2/02_tuplas/tuplas.py
```

## Verificação automática

A cada envio para o GitHub, um teste executa todos os exemplos e falha se algum terminar com erro. Os exemplos que pedem dados com `input()` recebem respostas prontas, definidas no próprio teste. Para rodar no computador:

```bash
python -m unittest discover -s tests -v
```

## Organização

```
formacao_python_fundamentals/
  modulo_1/
    01_conhecendo_a_linguagem/
    02_operadores/
    03_condicionais_e_repeticao/
    04_strings/
  modulo_2/
    01_listas/
    02_tuplas/
    03_conjuntos/
desafios/
tests/
```

Novos temas seguem o mesmo padrão: pasta numerada na ordem do curso, nomes em minúsculas sem acentos nem espaços, um comentário na primeira linha de cada arquivo e um README no tema.
