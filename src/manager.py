class Task:
    def __init__(self, task_id, title, priority="Média"):
        self.id = task_id
        self.title = title
        self.status = "A Fazer"  # Status inicial padrão
        self.priority = priority

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "priority": self.priority
        }


class TaskManager:
    def __init__(self):
        self.tasks = []
        self._next_id = 1

    def create_task(self, title, priority="Média"):
        if not title or not title.strip():
            raise ValueError("O título da tarefa não pode ser vazio.")
        
        task = Task(self._next_id, title.strip(), priority)
        self.tasks.append(task)
        self._next_id += 1
        return task

    def list_tasks(self):
        return self.tasks

    def update_task_status(self, task_id, new_status):
        valid_statuses = ["A Fazer", "Em Progresso", "Concluído"]
        if new_status not in valid_statuses:
            raise ValueError(f"Status inválido. Escolha entre: {', '.join(valid_statuses)}")
            
        for task in self.tasks:
            if task.id == task_id:
                task.status = new_status
                return True
        return False

    def delete_task(self, task_id):
        for index, task in enumerate(self.tasks):
            if task.id == task_id:
                self.tasks.pop(index)
                return True
        return False