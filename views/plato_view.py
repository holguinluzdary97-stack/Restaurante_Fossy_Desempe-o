import os
import tkinter as tk
from tkinter import ttk, filedialog
from PIL import Image, ImageTk
from views.base_view import BaseView

class PlatoView(BaseView):
    def __init__(self, parent):
        super().__init__(parent)
        self.id_seleccionado = None
        self.ruta_imagen_actual = ""
        self.foto_tk = None
        self._crear_widgets()

    def _crear_widgets(self):
        frame_superior = ttk.Frame(self)
        frame_superior.pack(fill="x", pady=(0, 10))

        # Formulario izquierdo
        frame_form = ttk.LabelFrame(frame_superior, text="Datos del Plato", padding=10)
        frame_form.pack(side="left", fill="both", expand=True, padx=(0, 10))

        ttk.Label(frame_form, text="Nombre:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.entry_nombre = ttk.Entry(frame_form, width=30)
        self.entry_nombre.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(frame_form, text="Precio ($):").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.entry_precio = ttk.Entry(frame_form, width=30)
        self.entry_precio.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(frame_form, text="Categoría:").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.combo_categoria = ttk.Combobox(frame_form, state="readonly", width=27)
        self.combo_categoria.grid(row=2, column=1, padx=5, pady=5)

        self.btn_subir_img = ttk.Button(frame_form, text="Seleccionar Imagen...")
        self.btn_subir_img.grid(row=3, column=0, columnspan=2, pady=8, sticky="ew")

        # Botones CRUD
        frame_botones = ttk.Frame(frame_form)
        frame_botones.grid(row=4, column=0, columnspan=2, pady=5)

        self.btn_guardar = ttk.Button(frame_botones, text="Guardar")
        self.btn_guardar.pack(side="left", padx=3)

        self.btn_actualizar = ttk.Button(frame_botones, text="Actualizar")
        self.btn_actualizar.pack(side="left", padx=3)

        self.btn_eliminar = ttk.Button(frame_botones, text="Eliminar")
        self.btn_eliminar.pack(side="left", padx=3)

        self.btn_limpiar = ttk.Button(frame_botones, text="Limpiar", command=self.limpiar_formulario)
        self.btn_limpiar.pack(side="left", padx=3)

        # Vista previa de imagen derecha (Pillow)
        frame_img = ttk.LabelFrame(frame_superior, text="Vista Previa", padding=10)
        frame_img.pack(side="right", fill="y")

        self.lbl_imagen = ttk.Label(frame_img, text="Sin imagen", width=22, anchor="center")
        self.lbl_imagen.pack(expand=True, fill="both", padx=10, pady=10)

        # Tabla Treeview
        columnas = ("id", "nombre", "precio", "categoria", "imagen")
        self.tabla = ttk.Treeview(self, columns=columnas, show="headings", height=12)
        self.tabla.heading("id", text="ID")
        self.tabla.heading("nombre", text="Plato")
        self.tabla.heading("precio", text="Precio")
        self.tabla.heading("categoria", text="Categoría")
        self.tabla.heading("imagen", text="Ruta Imagen")

        self.tabla.column("id", width=50, anchor="center")
        self.tabla.column("nombre", width=220, anchor="w")
        self.tabla.column("precio", width=100, anchor="e")
        self.tabla.column("categoria", width=150, anchor="w")
        self.tabla.column("imagen", width=220, anchor="w")
        self.tabla.pack(fill="both", expand=True)

    def mostrar_preview(self, ruta_relativa):
        if ruta_relativa and os.path.exists(ruta_relativa):
            try:
                img = Image.open(ruta_relativa)
                img = img.resize((140, 140), Image.Resampling.LANCZOS)
                self.foto_tk = ImageTk.PhotoImage(img)
                self.lbl_imagen.config(image=self.foto_tk, text="")
            except Exception:
                self.lbl_imagen.config(image="", text="Error al cargar")
        else:
            self.lbl_imagen.config(image="", text="Sin imagen")

    def limpiar_formulario(self):
        self.id_seleccionado = None
        self.ruta_imagen_actual = ""
        self.entry_nombre.delete(0, tk.END)
        self.entry_precio.delete(0, tk.END)
        self.combo_categoria.set("")
        self.mostrar_preview("")
        self.tabla.selection_remove(self.tabla.selection())
