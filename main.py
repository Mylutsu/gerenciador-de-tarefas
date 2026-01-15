#importa as funções do arquivo database.py
from database import (
    criar_tabela,
    adicionar_tarefa,
    listar_tarefas,
    concluir_tarefa,
    excluir_tarefa,
    tarefa_existe,
)

def mostrar_menu():
    print("\n=== Gerenciador de Tarefas ===\n")
    print("1. Adicionar Tarefa")
    print("2. Listar Tarefas")
    print("3. Concluir Tarefa")
    print("4. Excluir Tarefa")
    print("0. Sair")

if __name__ == "__main__": #garante que o código só roda quando o arquivo é executado diretamente
    criar_tabela() #garante que a tabela exista



    while True:
        mostrar_menu() #chama a função menu
        opcao = input("\nEscolha uma opção: ") #pede para o usuário escolher uma opção

        #adicionar tarefa
        if opcao == "1":
            titulo = input("Digite o Titulo da nova Tarefa: ") #pede para o usuário digitar o título da tarefa

            #verifica se o título está vazio
            if titulo.strip() == "":
                print("O Título não pode ser vazio.")
            else:
                adicionar_tarefa(titulo) #chama a função para adicionar a tarefa ao banco de dados
                print("\nTarefa Adicionada com Sucesso!") #confirmação para o usuário


        #listar tarefas
        elif opcao == "2":
            tarefas = listar_tarefas() #busca todas as tarefas do banco de dados

            if not tarefas: #verifica se a lista de tarefas está vazia
                print("Nenhuma tarefa cadastrada.") #mensagem caso não haja tarefas
            else:
                print("\nTarefas:")
                for tarefas in tarefas:
                    id, titulo, concluida = tarefas #desempacota a tupla
                    status = "✔️" if concluida else "❌"
                    print(f"{id} - {titulo} [{status}]") #exibe a tarefa formatada

        #concluir tarefa
        elif opcao == "3":

            #protege contra entradas falhas
            try:
                id_tarefa = int(input("Digite o ID da tarefa a concluir:"))

                if not tarefa_existe(id_tarefa): #evita UPDATE/DELETE em tarefas inexistentes
                    print("\nTarefa não encontrada. Verifique o ID e tente novamente.")
                else: #tarefa concluida
                    concluir_tarefa(id_tarefa)
                    print("Tarefa marcada como Concluida.")
            except ValueError: #saida caso o valor digitado não seja um int
                print("Por favor, digite um número válido.")

        #excluir tarefa
        elif opcao == "4":

            #protege contra entradas falhas
            try:
                id_tarefa = int(input("Digite o ID da tarefa a excluir:"))

                if not tarefa_existe(id_tarefa): #evita UPDATE/DELETE em tarefas inexistentes
                    print("\nTarefa não encontrada. Verifique o ID e tente novamente.")
                else: #tarefa excluida
                    excluir_tarefa(id_tarefa)
                    print("Tarefa excluída com sucesso.")
            except ValueError: #saida caso o valor digitado não seja um int
                print("Por favor, digite um número válido.")


        #sair do programa
        elif opcao == "0":
            print("Saindo do Programa...")
            break

        else:
            print("Opção inválida. Tente novamente.")

