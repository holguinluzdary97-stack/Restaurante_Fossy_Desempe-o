import tkinter as tk
from tkinter import ttk
from views.base_view import BaseView

class ClienteView(BaseView):
    def __init__(self, parent):
        super().__init__(parent)
        self.id_seleccionado = None
        self._crear_widgets()

    def _crear_widgets(self):
        # Formulario
        frame_form = ttk.LabelFrame(self, text="Datos del Cliente", padding=10)
        frame_form.pack(fill="x", pady=(0, 10))

        ttk.Label(frame_form, text="Nombre:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.entry_nombre = ttk.Entry(frame_form, width=28)
        self.entry_nombre.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(frame_form, text="Teléfono:").grid(row=0, column=2, padx=5, pady=5, sticky="w")
        self.entry_telefono = ttk.Entry(frame_form, width=22)
        self.entry_telefono.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(frame_form, text="Correo:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.entry_correo = ttk.Entry(frame_form, width=28)
        self.entry_correo.grid(row=1, column=1, padx=5, pady=5)

        # Botones CRUD
        frame_botones = ttk.Frame(frame_form)
        frame_botones.grid(row=1, column=2, columnspan=2, padx=5, pady=5, sticky="w")

        self.btn_guardar = ttk.Button(frame_botones, text="Guardar")
        self.btn_guardar.pack(side="left", padx=3)

        self.btn_actualizar = ttk.Button(frame_botones, text="Actualizar")
        self.btn_actualizar.pack(side="left", padx=3)

        self.btn_eliminar = ttk.Button(frame_botones, text="Eliminar")
        self.btn_eliminar.pack(side="left", padx=3)

        self.btn_limpiar = ttk.Button(frame_botones, text="Limpiar", command=self.limpiar_formulario)
        self.btn_limpiar.pack(side="left", padx=3)

        # Barra de búsqueda
        frame_buscar = ttk.Frame(self)
        frame_buscar.pack(fill="x", pady=(0, 8))

        ttk.Label(frame_buscar, text="Buscar por nombre o teléfono:").pack(side="left", padx=(0, 5))
        self.entry_buscar = ttk.Entry(frame_buscar, width=30)
        self.entry_buscar.pack(side="left", padx=5)

        self.btn_buscar = ttk.Button(frame_buscar, text="Buscar")
        self.btn_buscar.pack(side="left", padx=3)

        self.btn_ver_todos = ttk.Button(frame_buscar, text="Ver Todos")
        self.btn_ver_todos.pack(side="left", padx=3)

        # Tabla Treeview
        columnas = ("id", "nombre", "telefono", "correo")
        self.tabla = ttk.Treeview(self, columns=columnas, show="headings", height=13)
        self.tabla.heading("id", text="ID")
        self.tabla.heading("nombre", text="Nombre")
        self.tabla.heading("telefono", text="Teléfono")
        self.tabla.heading("correo", text="Correo Electrónico")

        self.tabla.column("id", width=60, anchor="center")
        self.tabla.column("nombre", width=230, anchor="w")
        self.tabla.column("telefono", width=150, anchor="center")
        self.tabla.column("correo", width=250, anchor="w")
        self.tabla.pack(fill="both", expand=True)

    def limpiar_formulario(self):
        self.id_seleccionado = None
        self.entry_nombre.delete(0, tk.END)
        self.entry_telefono.delete(0, tk.END)
        self.entry_correo.delete(0, tk.END)
        self.tabla.selection_remove(self.tabla.selection())
