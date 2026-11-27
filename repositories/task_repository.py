
# Gestiona el almacenamiento de las tareas.

from models.task import Task


class TaskRepository:

    # Simula nuestra base de datos en memoria
    _tasks: list[Task] = [
        Task("Estudiar Python", "Practicar programacion orientada a objetos"),
        Task("Crear proyecto", "Desarrollar una aplicacion con Tkinter"),
        Task("Realizar actividad", "Implementar Treeview y formularios"),
    ]

    def __init__(self) -> None:
        pass

    def find_all(self) -> list[Task]:
        # Retorna todas las tareas registradas
        return self._tasks

    def create_one(self, task: Task):
        # Agrega una nueva tarea
        self._tasks.append(task)

