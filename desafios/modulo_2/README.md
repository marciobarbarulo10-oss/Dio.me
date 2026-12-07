# Desafio do Módulo 2: lista de tarefas

Temas usados: listas, métodos da classe list, enumerate, sorted e tuplas.

## O programa

Um menu no terminal que repete até a pessoa escolher sair:

```
[1] Adicionar tarefa
[2] Listar tarefas
[3] Concluir tarefa
[4] Listar por prioridade
[0] Sair
```

- **Adicionar:** pede o texto e a prioridade (alta, média ou baixa) e guarda a tarefa como uma tupla `(texto, prioridade)` dentro de uma lista.
- **Listar:** mostra as tarefas numeradas com `enumerate`, começando em 1.
- **Concluir:** pede o número da tarefa, tira da lista de pendentes e coloca numa lista de concluídas.
- **Listar por prioridade:** mostra as tarefas na ordem alta, média e baixa, usando `sorted` com `key`, sem mudar a ordem original da lista.
- **Sair:** mostra quantas tarefas foram concluídas e quantas ficaram pendentes.

## Regras

- As prioridades válidas ficam numa tupla: `PRIORIDADES = ("alta", "média", "baixa")`.
- Número de tarefa que não existe mostra um aviso e não encerra o programa.
- Lista vazia mostra "Nenhuma tarefa pendente".

## Exemplo de execução

```
: 1
Tarefa: estudar conjuntos
Prioridade (alta, média, baixa): alta
: 2
1. estudar conjuntos (alta)
: 3
Número da tarefa: 1
Tarefa concluída: estudar conjuntos
: 0
Concluídas: 1 | Pendentes: 0
```

## Para ir além

Separe as operações em funções que recebem a lista e devolvem o resultado (`adicionar(tarefas, texto, prioridade)`, `ordenar_por_prioridade(tarefas)`), para poderem ser testadas sem o menu.
