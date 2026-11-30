import sqlite3

conexao =  sqlite3.connect("tarefas.db")
cursor = conexao.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS tarefas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    concluida INTEGER NOT NULL DEFAULT 0
)
""")    
conecxao.commit()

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
    tarefas.append({"titulo": titulo, "concluida": False})
    print("Tarefa adicionada !")


def listar_tarefas():
    if not tarefas:
       print("Nenhuma tarefa ainda.")
    else:
        for numero, tarefa in enumerate(tarefas, start=1):
            marca = "x" if tarefa["concluida"] else " "
            print(f"{numero} - [{marca}] {tarefa['titulo']}")


def escolher_tarefa():
    if not tarefas:
        print("Nenhuma tarefa ainda.")
        return None

    listar_tarefas()
    numero = input("Digite o numero da tarefa: ")

    if not numero.isdigit() or not (1 <= int(numero) <= len(tarefas)):
        print("Número invalido. Tente outra vez.")
        return None

    return int(numero) - 1


def concluir_tarefa():
    indice = escolher_tarefa()
    if indice is not None:
        tarefas[indice]["concluida"] = True
        print("Tarefa concluida!")


def excluir_tarefa():
    indice = escolher_tarefa()
    if indice is not None:
        tarefas.pop(indice)
        print("Tarefa excluida!")


def editar_tarefa():
    indice = escolher_tarefa()
    if indice is not None:
        novo_titulo = input("Digite o novo titulo da tarefa: ")
        tarefas[indice]["titulo"] = novo_titulo
        print("Tarefa atualizada com sucesso!")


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