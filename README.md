# Gerenciador de Tarefas

Programa em terminal feito em Python que permite criar e organizar tarefas, guardando tudo em um banco de dados SQLite. Salvando as tarefas mesmo apos fechar o programa.

## Funcionalidades

- Adicionar tarefa
- Listar tarefas (com estatus de pendente ou concluída)
- Concluir tarefa
- Editar o título de uma tarefa
- Excluir tarefa
- Validaçao de entradas, como Id inexistente ou texto no lugar de número

## Tecnologias

- Python 3
- SQLite (módulo 'sqlite3', que ja vem no Python)
- Git e GitHub

## Como rodar

1. Instale o [Python 3](https://www.python.org/downloads/)
2. Clone o repositório:

```bash
git clone https://github.com/tiagoreinaldo-dev/Gerenciador-tarefas.git
```

3. Entre na pasta do projeto:

```bash
cd Gerenciador-tarefas
```

4. Execute o programa:

```bash
python main.py
```

o arquivo do banco ('tarefas.db') é criado automaticamente na primeira execução.

## O que aprendi

- Organizar o código em funções
- Fazer um CRUD completo com SQL ('INSERT', 'SELECT', 'UPDATE', 'DELETE')
- Usar parâmetros ('?') nas consultas para evitar SQL injection
- Versionar o projeto com Git e publicar no GitHub
 