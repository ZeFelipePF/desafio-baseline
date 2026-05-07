"""
Aplicação simples de gerenciamento de tarefas (To-Do List).
Projeto acadêmico - Gerência de Configuração de Software (GCS) 2026/1
Universidade Federal de Goiás - Instituto de Informática
"""

import json
import os

TASKS_FILE = os.path.join(os.path.dirname(__file__), "..", "config", "tasks.json")


def load_tasks() -> list[dict]:
    """Carrega tarefas do arquivo JSON."""
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_tasks(tasks: list[dict]) -> None:
    """Salva tarefas no arquivo JSON."""
    os.makedirs(os.path.dirname(TASKS_FILE), exist_ok=True)
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


def add_task(title: str, description: str = "") -> dict:
    """Adiciona uma nova tarefa."""
    tasks = load_tasks()
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "description": description,
        "done": False,
    }
    tasks.append(task)
    save_tasks(tasks)
    return task


def list_tasks(show_done: bool = True) -> list[dict]:
    """Lista todas as tarefas."""
    tasks = load_tasks()
    if not show_done:
        tasks = [t for t in tasks if not t["done"]]
    return tasks


def complete_task(task_id: int) -> bool:
    """Marca uma tarefa como concluída."""
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            return True
    return False


def remove_task(task_id: int) -> bool:
    """Remove uma tarefa pelo ID."""
    tasks = load_tasks()
    original_len = len(tasks)
    tasks = [t for t in tasks if t["id"] != task_id]
    if len(tasks) < original_len:
        save_tasks(tasks)
        return True
    return False


def main():
    """Interface de linha de comando simples."""
    print("=" * 40)
    print("  To-Do List - GCS 2026/1")
    print("=" * 40)

    while True:
        print("\n[1] Adicionar tarefa")
        print("[2] Listar tarefas")
        print("[3] Concluir tarefa")
        print("[4] Remover tarefa")
        print("[0] Sair")

        choice = input("\nEscolha uma opção: ").strip()

        if choice == "1":
            title = input("Título: ").strip()
            desc = input("Descrição (opcional): ").strip()
            task = add_task(title, desc)
            print(f"Tarefa #{task['id']} criada com sucesso!")

        elif choice == "2":
            tasks = list_tasks()
            if not tasks:
                print("Nenhuma tarefa cadastrada.")
            for t in tasks:
                status = "[x]" if t["done"] else "[ ]"
                print(f"  {status} #{t['id']} - {t['title']}")

        elif choice == "3":
            tid = int(input("ID da tarefa: "))
            if complete_task(tid):
                print("Tarefa concluída!")
            else:
                print("Tarefa não encontrada.")

        elif choice == "4":
            tid = int(input("ID da tarefa: "))
            if remove_task(tid):
                print("Tarefa removida!")
            else:
                print("Tarefa não encontrada.")

        elif choice == "0":
            print("Até logo!")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
