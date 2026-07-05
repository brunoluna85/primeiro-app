print("Gerenciador de tarefas")

nome = input("Digite seu nome: ")
print(f"Bem vindo(a), {nome}!")

tarefas = []
opcao = ""

while (opcao !=  "3"):
    print("1 - Listar tarefas")
    print("2 - Adicionar tarefa")
    print("3 - Sair")

    opcao = input("Digite o número da opção desejada: ")

    if opcao == "1":
        if len(tarefas) == 0:
            print("Nenhuma tarefa cadastrada.")
        else:
            numero = 1
            for tarefa in tarefas:
                print(f"{numero} - {tarefa}")
                numero = numero + 1
    elif opcao == "2":
        print("Adicionando tarefa...")
        input_tarefa = input("Digite a tarefa que deseja adicionar: ")
        tarefas.append(input_tarefa)
    elif opcao == "3":
        print("Saindo do programa...")
    else:
        print("Opção inválida. Por favor, escolha uma opção válida.")
#fim while