
import tkinter as tk
from tkinter import ttk, messagebox
from services.task_service import TaskService


class AppWindow(tk.Tk):

    def __init__(self, service: TaskService) -> None:
        super().__init__()

        # Inyección del servicio
        self.service = service

        # Configuración de la ventana
        self.title("Gestión de Tareas - POO con Tkinter")
        self.geometry("800x550")
        self.resizable(False, False)

        # Creación de componentes
        self.create_widgets()

        # Carga inicial de las tareas
        self.render_data_table()

    def create_widgets(self):
        """Crea los componentes de la interfaz."""

        title_label = tk.Label(
            self,
            text="GESTIÓN DE TAREAS",
            font=("Arial", 18, "bold")
        )
        title_label.pack(pady=15)

        self.render_entries()

        self.create_btn = tk.Button(
            self,
            text="Crear tarea",
            command=self.create_task,
            bg="#198754",
            fg="white",
            font=("Arial", 10, "bold"),
            width=20
        )
        self.create_btn.pack(pady=15)

        self.create_data_table()

    def render_entries(self):
        """Renderiza los campos de entrada."""

        tk.Label(self, text="Título de la tarea").pack()

        self.entry_title = tk.Entry(self, width=65)
        self.entry_title.pack(pady=5)

        tk.Label(self, text="Descripción de la tarea").pack()

        self.entry_description = tk.Entry(self, width=65)
        self.entry_description.pack(pady=5)

    def clear_entries(self):
        """Limpia los campos de entrada."""

        self.entry_title.delete(0, "end")
        self.entry_description.delete(0, "end")

        self.entry_title.focus()

    def create_data_table(self):
        """Crea y configura la tabla Treeview."""

        frame = tk.Frame(self)
        frame.pack(pady=15, padx=20, fill="both", expand=True)

        self.tree = ttk.Treeview(
            frame,
            columns=("uuid", "title", "description"),
            show="headings"
        )

        self.tree.heading("uuid", text="ID")
        self.tree.heading("title", text="Título")
        self.tree.heading("description", text="Descripción")

        self.tree.column("uuid", width=240, anchor="center")
        self.tree.column("title", width=180, anchor="center")
        self.tree.column("description", width=330, anchor="center")

        scrollbar = ttk.Scrollbar(
            frame,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def create_task(self):
        """Captura los datos y crea una nueva tarea."""

        title = self.entry_title.get().strip()
        description = self.entry_description.get().strip()

        if not title or not description:
            messagebox.showwarning(
                "Campos obligatorios",
                "Debes completar el título y la descripción."
            )
            return

        # Llamada al servicio para crear la tarea
        self.service.create_one(title, description)

        # Actualización de la tabla
        self.render_data_table()

        # Limpieza del formulario
        self.clear_entries()

        messagebox.showinfo(
            "Información",
            "Tarea creada correctamente."
        )

    def render_data_table(self):
        """Consulta el servicio y actualiza el Treeview."""

        tasks = self.service.find_all()

        # Limpiar los registros anteriores
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Mostrar las tareas registradas
        for task in tasks:
            self.tree.insert(
                "",
                "end",
                values=(
                    str(task.uuid),
                    task.title,
                    task.description
                )
            )
