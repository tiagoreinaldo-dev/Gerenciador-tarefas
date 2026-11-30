import sqlite3

conexao =  sqlite3.connect("tarefas.db")
cursor = conexao.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS tarefas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    concluida INTEGER NOT NULL DEFAULT 0
)
""")    
conexao.commit()

def mostrar_menu():
    print("\n Gerenciador de Tarefas")
    print("1 - Adicionar Tarefa")
    print("2 - Listar Tarefas")
    print("3 - Concluir Tarefa")
    print("4 - Excluir Tarefa")
    print("5 - Editar Tarefa")
    print("6 - Sair")


def adicionar_tarefa():
    titulo = input("Digite a tarefa: ")
    cursor.execute("INSERT INTO tarefas (titulo) VALUES (?)", (titulo,))
    conexao.commit()
    print("Tarefa adicionada !")


def listar_tarefas():
  cursor.execute("SELECT id, titulo, concluida FROM tarefas")
  linhas = cursor.fetchall()

  if not linhas:
        print("Nenhuma tarefa ainda.")
  else:
        for id, titulo, concluida in linhas:
            print(f"{id} - {titulo} - {'Concluida' if concluida else 'Pendente'}")


def concluir_tarefa():
    cursor.execute("SELECT id, tituloFROM tarefas WHERE concluida = 0")
    linhas = cursor.fetchall()

    if not linhas:
        print("Nenhuma tarefa pendente.")
        return

    print("Tarefas pendentes:")
    for id, titulo, concluida in linhas:
        print(f"{id} - {titulo}")

    id_tarefa = input("Digite o ID da tarefa a ser concluída: ")

    if id_tarefa.isdigit():
        id_tarefa = int(id_tarefa)
        cursor.execute("UPDATE tarefas SET concluida = 1 WHERE id = ?", (id_tarefa,))
        conexao.commit()

        if cursor.rowcount > 0:
            print("Tarefa concluída!")
        else:
            print("Tarefa não encontrada.")
    else:
        print("ID inválido.")             
    
def excluir_tarefa():
    listar_tarefas()
    id_tarefa = input("Digite o Id da tarefa a ser excluida: ")

    if id_tarefa.isdigit():
        id_tarefa = int(id_tarefa)

        cursor.execute("DELETE FROM tarefas WHERE id = ?", (id_tarefa,))
        conexao.commit()

        if cursor.rowcount > 0:
            print("Tarefa excluida!")
        else:
            print("Tarefa não encontrada.")
    else:
        print("ID inválido.")



def editar_tarefa():
    listar_tarefas()
    id_tarefa = input("Digite o ID da tarefa a ser editada: ")

    if id_tarefa.isdigit():
        id_tarefa = int(id_tarefa)

        cursor.execute("SELECT id FROM tarefas WHERE id = ?", (id_tarefa,))
        tarefa =  cursor.fetchone()

        if tarefa is not None:
            novo_titulo = input("Digite o novo titulo da tarefa: ")
            cursor.execute("UPDATE tarefas SET titulo = ? WHERE id = ?", (novo_titulo, id_tarefa))
            conexao.commit()
            print("Tarefa atualizada com sucesso!")
        else:
            print("Tarefa não encontrada.")
    else:
        print("ID inválido.")



while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_tarefa()
    elif opcao == "2":
        listar_tarefas()
    elif opcao == "3":
        concluir_tarefa()    
    elif opcao == "4":
        excluir_tarefa()
    elif opcao == "5":
        editar_tarefa()
    elif opcao == "6":
        print("Ate Logo!")
        break
    else:
        print("Opcão invalida. Tente novamente.")        