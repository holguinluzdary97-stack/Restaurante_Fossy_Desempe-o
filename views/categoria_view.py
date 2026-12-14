import tkinter as tk
from tkinter import ttk
from views.base_view import BaseView

class CategoriaView(BaseView):
    def __init__(self, parent):
        super().__init__(parent)
        self.id_seleccionado = None
        self._crear_widgets()

    def _crear_widgets(self):
        frame_form = ttk.LabelFrame(self, text="Gestión de Categorías", padding=10)
        frame_form.pack(fill="x", pady=(0, 10))

        ttk.Label(frame_form, text="Nombre de Categoría:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.entry_nombre = ttk.Entry(frame_form, width=35)
        self.entry_nombre.grid(row=0, column=1, padx=5, pady=5)

        frame_botones = ttk.Frame(frame_form)
        frame_botones.grid(row=0, column=2, padx=15)

        self.btn_guardar = ttk.Button(frame_botones, text="Guardar")
        self.btn_guardar.pack(side="left", padx=4)

        self.btn_actualizar = ttk.Button(frame_botones, text="Actualizar")
        self.btn_actualizar.pack(side="left", padx=4)

        self.btn_eliminar = ttk.Button(frame_botones, text="Eliminar")
        self.btn_eliminar.pack(side="left", padx=4)

        self.btn_limpiar = ttk.Button(frame_botones, text="Limpiar", command=self.limpiar_formulario)
        self.btn_limpiar.pack(side="left", padx=4)

        columnas = ("id", "nombre")
        self.tabla = ttk.Treeview(self, columns=columnas, show="headings", height=15)
        self.tabla.heading("id", text="ID")
        self.tabla.heading("nombre", text="Nombre de la Categoría")
        self.tabla.column("id", width=80, anchor="center")
        self.tabla.column("nombre", width=400, anchor="w")
        self.tabla.pack(fill="both", expand=True)

    def limpiar_formulario(self):
        self.id_seleccionado = None
        self.entry_nombre.delete(0, tk.END)
        self.tabla.selection_remove(self.tabla.selection())
