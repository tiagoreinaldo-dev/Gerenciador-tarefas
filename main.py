tarefas = []


def mostrar_menu():
    print("\n Gerenciador de Tarefas")
    print("1 - Adicionar Tarefa")
    print("2 - Listar Tarefas")
    print("3 - Sair")


def adicionar_tarefa():
    titulo = input("Digite a tarefa: ")
    tarefas.append(titulo)
    print("Tarefa adicionada !")


def listar_tarefas():
    if not tarefas:
       print("Nenhuma tarefa ainda.")
    else:
        for numero, titulo in enumerate(tarefas, start=1):
            print(f"{numero}. {titulo}")
            
               
while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_tarefa()
    elif opcao == "2":
        listar_tarefas()
    elif opcao == "3":
        print("Ate logo!")
        break
    else:
        print("Opcão invalida. Tente novamente.")        