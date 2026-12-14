import tkinter as tk
from tkinter import ttk, messagebox

from config import Conexion
from models.categoria_model import CategoriaModel
from views.categoria_view import CategoriaView
from controllers.categoria_controller import CategoriaController

from models.plato_model import PlatoModel
from views.plato_view import PlatoView
from controllers.plato_controller import PlatoController

from models.cliente_model import ClienteModel
from views.cliente_view import ClienteView
from controllers.cliente_controller import ClienteController


class AppRestaurante(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Restaurante Fosyy Desempeño")

        self.geometry("950x620")
        self.resizable(False, False)

        # Verificar conexión inicial con MySQL
        db = Conexion()
        conn = db.conectar()
        if not conn:
            messagebox.showwarning(
                "Sin conexión a MySQL",
                "No se pudo conectar a la base de datos 'restaurante_fossy'.\n"
                "Asegúrate de tener encendido MySQL en XAMPP/Laragon y creada la base de datos."
            )
        else:
            conn.close()

        # Contenedor de pestañas (ttk.Notebook)
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        # Pestaña 1: Categorías
        self.cat_model = CategoriaModel()
        self.cat_view = CategoriaView(self.notebook)
        self.cat_ctrl = CategoriaController(self.cat_model, self.cat_view)
        self.notebook.add(self.cat_view, text="Categorías")

        # Pestaña 2: Platos / Menú
        self.plato_model = PlatoModel()
        self.plato_view = PlatoView(self.notebook)
        self.plato_ctrl = PlatoController(self.plato_model, self.plato_view, self.cat_model)
        self.notebook.add(self.plato_view, text="Platos / Menú")

        # Pestaña 3: Clientes
        self.cli_model = ClienteModel()
        self.cli_view = ClienteView(self.notebook)
        self.cli_ctrl = ClienteController(self.cli_model, self.cli_view)
        self.notebook.add(self.cli_view, text="Clientes")

        # Actualizar lista desplegable de categorías al cambiar de pestaña
        self.notebook.bind("<<NotebookTabChanged>>", self.al_cambiar_pestana)

    def al_cambiar_pestana(self, event):
        self.plato_ctrl.cargar_categorias()


if __name__ == "__main__":
    app = AppRestaurante()
    app.mainloop()
