# Task Tracker CLI Python

Um gerenciador de tarefas simples e leve executado via linha de comando (CLI), desenvolvido em Python. Armazena as tarefas em um arquivo JSON local.

---

## Funcionalidades

- **Adicionar tarefas** – Cria uma nova tarefa com descrição, status inicial "todo" e timestamps de criação/atualização
- **Editar tarefas** – Altera a descrição de uma tarefa existente
- **Excluir tarefas** – Remove uma tarefa pelo ID
- **Alterar status** – Muda o status entre: `todo`, `in-progress`, `done`
- **Listar tarefas** – Exibe todas as tarefas ou filtra por status
- **Persistência em JSON** – Dados salvos automaticamente em `tasks.json`

---

## Estrutura do Projeto

```
Task Tracker CLI Python/
├── main.py          # Código principal da aplicação
└── tasks.json       # Arquivo de dados (criado automaticamente)
```

---

## Requisitos

- **Python 3.10+** (usa `match/case` introduzido no Python 3.10)

---

## Como Executar

```bash
# Clone ou navegue até o diretório do projeto
cd "D:\Estudos\Roadmap\Task Tracker CLI Python"

# Execute o programa
python main.py
```

---

## Uso

Ao executar, o programa exibe um menu interativo:

```
Task Tracker CLI Python
1. Adicionar Task
2. Alterar Task
3. Excluir Task
4. Alterar Status de Task
5. Listar Tasks
0. Sair

Escolha uma opção:
```

### Exemplos de uso

**Adicionar uma tarefa:**
```
Escolha uma opção: 1
Escreva uma descrição da task: Estudar Python
Task adicionada. ID: 1
```

**Alterar status de uma tarefa:**
```
Escolha uma opção: 4
Qual ID da task para alterar? 1
1. todo
2. in-progress
3. done
Escolha uma opção: 2
Status alterado.
```

**Listar tarefas por status:**
```
Escolha uma opção: 5
1. Todas as Tasks
2. Todo Tasks
3. In-Progress Tasks
4. Done Tasks
Escolha uma opção: 3
```

---

## Formato dos Dados (tasks.json)

```json
[
  {
    "id": 1,
    "descricao": "Estudar Python",
    "status": "in-progress",
    "criacao": "28/11/2026 14:30",
    "ultUpdate": "28/11/2026 14:35"
  }
]
```

| Campo | Descrição |
|-------|-----------|
| `id` | Identificador único (auto-incremento) |
| `descricao` | Texto descritivo da tarefa |
| `status` | `todo` \| `in-progress` \| `done` |
| `criacao` | Data/hora de criação (dd/mm/aaaa HH:MM) |
| `ultUpdate` | Data/hora da última atualização |

---

## Tratamento de Erros

- **Entrada inválida** – Captura `ValueError` se o usuário digitar texto em vez de número
- **EOF/Interrupção** – Captura `KeyboardInterrupt` (Ctrl+C) e sai graciosamente
- **IDs inexistentes** – Valida se o ID informado existe antes de operações
- **Exceções genéricas** – Captura e exibe qualquer erro inesperado

---

## Melhorias Futuras (Sugestões)

- [ ] Adicionar prioridade às tarefas (baixa, média, alta)
- [ ] Implementar datas de vencimento (due date)
- [ ] Permitir edição do status via linha de comando direta (argumentos)
- [ ] Adicionar cores ao output no terminal (ex: `colorama`)
- [ ] Criar testes unitários
- [ ] Empacotar como CLI instalável com `pip` (`pyproject.toml` + `entry_points`)

---

## Licença

Este projeto é de uso livre para fins educacionais e pessoais.

---

## Autor

Desenvolvido como parte do roadmap de estudos em Python.
Utilizado Roadmap.sh para ter a ideia do projeto: https://roadmap.sh/projects/task-tracker
