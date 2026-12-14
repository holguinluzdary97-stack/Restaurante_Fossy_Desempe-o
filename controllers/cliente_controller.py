import tkinter as tk
from controllers.base_controller import BaseController

class ClienteController(BaseController):
    def __init__(self, model, view):
        super().__init__(model, view)
        self._vincular_eventos()
        self.cargar_datos()

    def _vincular_eventos(self):
        self.view.btn_guardar.config(command=self.guardar)
        self.view.btn_actualizar.config(command=self.actualizar)
        self.view.btn_eliminar.config(command=self.eliminar)
        self.view.btn_buscar.config(command=self.buscar)
        self.view.btn_ver_todos.config(command=self.ver_todos)
        self.view.tabla.bind("<<TreeviewSelect>>", self.seleccionar_fila)

    def cargar_datos(self, filtro=""):
        self.view.limpiar_tabla(self.view.tabla)
        for fila in self.model.listar(filtro):
            self.view.tabla.insert("", tk.END, values=fila)

    def buscar(self):
        texto = self.view.entry_buscar.get().strip()
        self.cargar_datos(texto)

    def ver_todos(self):
        self.view.entry_buscar.delete(0, tk.END)
        self.cargar_datos()

    def seleccionar_fila(self, event):
        seleccion = self.view.tabla.selection()
        if seleccion:
            valores = self.view.tabla.item(seleccion[0], "values")
            self.view.id_seleccionado = valores[0]
            self.view.entry_nombre.delete(0, tk.END)
            self.view.entry_nombre.insert(0, valores[1])
            self.view.entry_telefono.delete(0, tk.END)
            self.view.entry_telefono.insert(0, valores[2])
            self.view.entry_correo.delete(0, tk.END)
            self.view.entry_correo.insert(0, valores[3])

    def guardar(self):
        nombre = self.view.entry_nombre.get().strip()
        telefono = self.view.entry_telefono.get().strip()
        correo = self.view.entry_correo.get().strip()

        if not self.validar_campos_vacios(Nombre=nombre, Teléfono=telefono):
            return

        exito, mensaje = self.model.crear(nombre, telefono, correo)
        if exito:
            self.view.mostrar_info("Éxito", mensaje)
            self.view.limpiar_formulario()
            self.cargar_datos()
        else:
            self.view.mostrar_error("Error", mensaje)

    def actualizar(self):
        if not self.view.id_seleccionado:
            self.view.mostrar_error("Atención", "Selecciona primero un cliente de la tabla.")
            return
        nombre = self.view.entry_nombre.get().strip()
        telefono = self.view.entry_telefono.get().strip()
        correo = self.view.entry_correo.get().strip()

        if not self.validar_campos_vacios(Nombre=nombre, Teléfono=telefono):
            return

        exito, mensaje = self.model.actualizar(self.view.id_seleccionado, nombre, telefono, correo)
        if exito:
            self.view.mostrar_info("Éxito", mensaje)
            self.view.limpiar_formulario()
            self.cargar_datos()
        else:
            self.view.mostrar_error("Error", mensaje)

    def eliminar(self):
        if not self.view.id_seleccionado:
            self.view.mostrar_error("Atención", "Selecciona primero un cliente de la tabla.")
            return
        if self.view.confirmar("Confirmar", "¿Seguro que deseas eliminar este cliente?"):
            exito, mensaje = self.model.eliminar(self.view.id_seleccionado)
            if exito:
                self.view.mostrar_info("Éxito", mensaje)
                self.view.limpiar_formulario()
                self.cargar_datos()
            else:
                self.view.mostrar_error("Error", mensaje)
