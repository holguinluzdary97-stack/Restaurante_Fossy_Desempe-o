import tkinter as tk
from controllers.base_controller import BaseController

class CategoriaController(BaseController):
    def __init__(self, model, view):
        super().__init__(model, view)
        self._vincular_eventos()
        self.cargar_datos()

    def _vincular_eventos(self):
        self.view.btn_guardar.config(command=self.guardar)
        self.view.btn_actualizar.config(command=self.actualizar)
        self.view.btn_eliminar.config(command=self.eliminar)
        self.view.tabla.bind("<<TreeviewSelect>>", self.seleccionar_fila)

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

    def guardar(self):
        nombre = self.view.entry_nombre.get().strip()
        if not self.validar_campos_vacios(Nombre=nombre):
            return
        exito, mensaje = self.model.crear(nombre)
        if exito:
            self.view.mostrar_info("Éxito", mensaje)
            self.view.limpiar_formulario()
            self.cargar_datos()
        else:
            self.view.mostrar_error("Error", mensaje)

    def actualizar(self):
        if not self.view.id_seleccionado:
            self.view.mostrar_error("Atención", "Selecciona primero una categoría de la tabla.")
            return
        nombre = self.view.entry_nombre.get().strip()
        if not self.validar_campos_vacios(Nombre=nombre):
            return
        exito, mensaje = self.model.actualizar(self.view.id_seleccionado, nombre)
        if exito:
            self.view.mostrar_info("Éxito", mensaje)
            self.view.limpiar_formulario()
            self.cargar_datos()
        else:
            self.view.mostrar_error("Error", mensaje)

    def eliminar(self):
        if not self.view.id_seleccionado:
            self.view.mostrar_error("Atención", "Selecciona primero una categoría de la tabla.")
            return
        if self.view.confirmar("Confirmar", "¿Seguro que deseas eliminar esta categoría?"):
            exito, mensaje = self.model.eliminar(self.view.id_seleccionado)
            if exito:
                self.view.mostrar_info("Éxito", mensaje)
                self.view.limpiar_formulario()
                self.cargar_datos()
            else:
                self.view.mostrar_error("Error", mensaje)
