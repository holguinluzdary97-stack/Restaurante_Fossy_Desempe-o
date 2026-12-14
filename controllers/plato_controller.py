import os
import shutil
import tkinter as tk
from tkinter import filedialog
from controllers.base_controller import BaseController

class PlatoController(BaseController):
    def __init__(self, model, view, categoria_model):
        super().__init__(model, view)
        self.categoria_model = categoria_model
        self.mapa_categorias = {}
        self._vincular_eventos()
        self.cargar_categorias()
        self.cargar_datos()

    def _vincular_eventos(self):
        self.view.btn_subir_img.config(command=self.seleccionar_imagen)
        self.view.btn_guardar.config(command=self.guardar)
        self.view.btn_actualizar.config(command=self.actualizar)
        self.view.btn_eliminar.config(command=self.eliminar)
        self.view.tabla.bind("<<TreeviewSelect>>", self.seleccionar_fila)

    def cargar_categorias(self):
        categorias = self.categoria_model.listar()
        self.mapa_categorias = {nombre: id_cat for id_cat, nombre in categorias}
        self.view.combo_categoria["values"] = list(self.mapa_categorias.keys())

    def seleccionar_imagen(self):
        ruta_origen = filedialog.askopenfilename(
            title="Seleccionar imagen del plato",
            filetypes=[("Imágenes", "*.png *.jpg *.jpeg *.webp")]
        )
        if ruta_origen:
            os.makedirs("assets/imagenes", exist_ok=True)
            nombre_archivo = os.path.basename(ruta_origen)
            ruta_destino = os.path.join("assets", "imagenes", nombre_archivo).replace("\\", "/")
            if os.path.abspath(ruta_origen) != os.path.abspath(ruta_destino):
                shutil.copy2(ruta_origen, ruta_destino)
            self.view.ruta_imagen_actual = ruta_destino
            self.view.mostrar_preview(ruta_destino)

    def cargar_datos(self):
        self.view.limpiar_tabla(self.view.tabla)
        for fila in self.model.listar():
            self.view.tabla.insert("", tk.END, values=fila)

    def seleccionar_fila(self, event):
        seleccion = self.view.tabla.selection()
        if seleccion:
            valores = self.view.tabla.item(seleccion[0], "values")
            self.view.id_seleccionado = valores[0]
            self.view.entry_nombre.delete(0, tk.END)
            self.view.entry_nombre.insert(0, valores[1])
            self.view.entry_precio.delete(0, tk.END)
            self.view.entry_precio.insert(0, valores[2])
            self.view.combo_categoria.set(valores[3])
            self.view.ruta_imagen_actual = valores[4]
            self.view.mostrar_preview(valores[4])

    def _validar_datos(self):
        nombre = self.view.entry_nombre.get().strip()
        precio_txt = self.view.entry_precio.get().strip()
        categoria_nombre = self.view.combo_categoria.get().strip()

        if not self.validar_campos_vacios(Nombre=nombre, Precio=precio_txt, Categoría=categoria_nombre):
            return None

        try:
            precio = float(precio_txt)
            if precio <= 0:
                self.view.mostrar_error("Dato inválido", "El precio debe ser mayor a cero.")
                return None
        except ValueError:
            self.view.mostrar_error("Dato inválido", "El precio debe ser un número válido.")
            return None

        id_categoria = self.mapa_categorias.get(categoria_nombre)
        return nombre, precio, id_categoria, self.view.ruta_imagen_actual

    def guardar(self):
        datos = self._validar_datos()
        if not datos:
            return
        exito, mensaje = self.model.crear(*datos)
        if exito:
            self.view.mostrar_info("Éxito", mensaje)
            self.view.limpiar_formulario()
            self.cargar_datos()
        else:
            self.view.mostrar_error("Error", mensaje)

    def actualizar(self):
        if not self.view.id_seleccionado:
            self.view.mostrar_error("Atención", "Selecciona primero un plato de la tabla.")
            return
        datos = self._validar_datos()
        if not datos:
            return
        exito, mensaje = self.model.actualizar(self.view.id_seleccionado, *datos)
        if exito:
            self.view.mostrar_info("Éxito", mensaje)
            self.view.limpiar_formulario()
            self.cargar_datos()
        else:
            self.view.mostrar_error("Error", mensaje)

    def eliminar(self):
        if not self.view.id_seleccionado:
            self.view.mostrar_error("Atención", "Selecciona primero un plato de la tabla.")
            return
        if self.view.confirmar("Confirmar", "¿Seguro que deseas eliminar este plato?"):
            exito, mensaje = self.model.eliminar(self.view.id_seleccionado)
            if exito:
                self.view.mostrar_info("Éxito", mensaje)
                self.view.limpiar_formulario()
                self.cargar_datos()
            else:
                self.view.mostrar_error("Error", mensaje)

