class TaskManager:
    def __init__(self):
        # A Estrutura de Dados principal utilizada é uma Lista
        self.tasks = []

    def add_task(self, title):
        self.tasks.append(title)
        print(f"-> Tarefa '{title}' adicionada com sucesso!")

    def list_tasks(self):
        if not self.tasks:
            print("-> Nenhuma tarefa na lista.")
            return
        print("\n--- LISTA DE TAREFAS ---")
        for index, task in enumerate(self.tasks, start=1):
            print(f"{index}. {task}")
        print("------------------------")

    def remove_task(self, index):
        if 0 <= index < len(self.tasks):
            removed = self.tasks.pop(index)
            print(f"-> Tarefa '{removed}' concluída/removida!")
        else:
            print("-> Índice inválido!")

def main():
    manager = TaskManager()
    
    while True:
        print("\n=== SISCIN - GERENCIADOR (CLI) ===")
        print("1. Adicionar Tarefa")
        print("2. Listar Tarefas")
        print("3. Remover Tarefa")
        print("4. Sair")
        
        choice = input("Escolha uma opção: ").strip()
        
        if choice == "1":
            title = input("Digite a descrição da tarefa: ").strip()
            if title:
                manager.add_task(title)
        elif choice == "2":
            manager.list_tasks()
        elif choice == "3":
            manager.list_tasks()
            if manager.tasks:
                try:
                    idx = int(input("Digite o número da tarefa a remover: ")) - 1
                    manager.remove_task(idx)
                except ValueError:
                    print("-> Por favor, digite um número válido.")
        elif choice == "4":
            print("Saindo da aplicação...")
            break
        else:
            print("-> Opção inválida, tente novamente.")

if __name__ == "__main__":
    main()