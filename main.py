import sys
from src.manager import TaskManager

def exibir_menu():
    print("\n" + "="*30)
    print("      TASKFLOW AGILE MANAGER    ")
    print("="*30)
    print("1. Criar Nova Tarefa")
    print("2. Listar Todas as Tarefas")
    print("3. Atualizar Status de uma Tarefa")
    print("4. Excluir uma Tarefa")
    print("5. Sair")
    print("="*30)

def main():
    manager = TaskManager()
    
    # Adicionando tarefas iniciais de exemplo para o professor ver de cara
    manager.create_task("Configurar ambiente de desenvolvimento", "Alta")
    manager.create_task("Implementar testes unitários", "Média")

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção (1-5): ").strip()

        if opcao == "1":
            print("\n--- CRIAR TAREFA ---")
            titulo = input("Digite o título da tarefa: ").strip()
            prioridade = input("Prioridade (Alta, Média, Baixa) [Padrão: Média]: ").strip() or "Média"
            try:
                task = manager.create_task(titulo, prioridade)
                print(f"✅ Tarefa #{task.id} '{task.title}' criada com sucesso!")
            except ValueError as e:
                print(f"❌ Erro: {e}")

        elif opcao == "2":
            print("\n--- LISTA DE TAREFAS ---")
            tasks = manager.list_tasks()
            if not tasks:
                print("Nenhuma tarefa cadastrada.")
            else:
                for task in tasks:
                    print(f"[{task.id}] {task.title} | Prioridade: {task.priority} | Status: {task.status}")

        elif opcao == "3":
            print("\n--- ATUALIZAR STATUS ---")
            try:
                task_id = int(input("Digite o ID da tarefa que deseja atualizar: "))
                print("Status disponíveis: 1 - A Fazer | 2 - Em Progresso | 3 - Concluído")
                opcao_status = input("Escolha o novo status (1, 2 ou 3): ").strip()
                
                status_map = {"1": "A Fazer", "2": "Em Progresso", "3": "Concluído"}
                novo_status = status_map.get(opcao_status)

                if not novo_status:
                    print("❌ Opção de status inválida.")
                    continue

                if manager.update_task_status(task_id, novo_status):
                    print(f"✅ Status da tarefa #{task_id} atualizado para '{novo_status}'!")
                else:
                    print(f"❌ Tarefa com ID #{task_id} não encontrada.")
            except ValueError:
                print("❌ Por favor, digite um ID numérico válido.")

        elif opcao == "4":
            print("\n--- EXCLUIR TAREFA ---")
            try:
                task_id = int(input("Digite o ID da tarefa que deseja excluir: "))
                confirmar = input(f"Tem certeza que deseja excluir a tarefa #{task_id}? (s/n): ").strip().lower()
                if confirmar == 's':
                    if manager.delete_task(task_id):
                        print(f"🗑️ Tarefa #{task_id} excluída com sucesso!")
                    else:
                        print(f"❌ Tarefa com ID #{task_id} não encontrada.")
                else:
                    print("Operação cancelada.")
            except ValueError:
                print("❌ Por favor, digite um ID numérico válido.")

        elif opcao == "5":
            print("\nObrigado por usar o TaskFlow Agile Manager! Até mais. 🚀")
            sys.exit()

        else:
            print("❌ Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()