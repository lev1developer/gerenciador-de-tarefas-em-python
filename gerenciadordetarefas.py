tabela = """===== GERENCIADOR DE TAREFAS =====

1. Adicionar tarefa
2. Listar tarefas
3. Alterar tarefa
4. Remover tarefa
5. Organizar tarefas
6. Sair

Escolha uma opção:"""

lista_tarefas = []

while True:
    opcao = input(tabela)
    if opcao == "1":
        tarefa = input("Digite a tarefa que deseja adicionar: ")
        lista_tarefas.append(tarefa)
        print("Tarefa adicionada com sucesso!")
        back_to_menu = input("Deseja voltar ao menu principal? (s/n): ")
        if back_to_menu.lower() == "s":
            print(tabela)

    elif opcao == "2":
        print("Lista de tarefas:")
        for i, tarefa in enumerate(lista_tarefas):
            print(f"{i + 1}. {tarefa}")
        back_to_menu = input("Deseja voltar ao menu principal? (s/n): ")
        if back_to_menu.lower() == "s":
            print(tabela)


    elif opcao == "3":
        indice = int(input("Digite o número da tarefa que deseja alterar: ")) - 1
        if 0 <= indice < len(lista_tarefas):
            nova_tarefa = input("Digite a nova tarefa: ")
            lista_tarefas[indice] = nova_tarefa
            print("Tarefa alterada com sucesso!")
        else:
            print("Índice inválido.")
        back_to_menu = input("Deseja voltar ao menu principal? (s/n): ")
        if back_to_menu.lower() == "s":
            print(tabela)

    elif opcao == "4":
        indice = int(input("Digite o número da tarefa que deseja remover: ")) - 1
        if 0 <= indice < len(lista_tarefas):
            lista_tarefas.pop(indice)
            print("Tarefa removida com sucesso!")
        else:
            print("Índice inválido.")
        back_to_menu = input("Deseja voltar ao menu principal? (s/n): ")   
        if back_to_menu.lower() == "s":
            print(tabela)
    elif opcao == "5":
        lista_tarefas.sort()
        print("Tarefas organizadas em ordem alfabética.")
        back_to_menu = input("Deseja voltar ao menu principal? (s/n): ")
        if back_to_menu.lower() == "s":
            print(tabela)

    elif opcao == "6":
        print("Saindo do programa...")
        break

    else:
        print("Opção inválida. Por favor, escolha uma opção válida.")
