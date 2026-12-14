import tkinter as tk
from tkinter import ttk, messagebox

class BaseView(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent, padding=15)
        self.parent = parent

    def mostrar_info(self, titulo, mensaje):
        messagebox.showinfo(titulo, mensaje)

    def mostrar_error(self, titulo, mensaje):
        messagebox.showerror(titulo, mensaje)

    def confirmar(self, titulo, mensaje):
        return messagebox.askyesno(titulo, mensaje)

    def limpiar_tabla(self, treeview):
        for item in treeview.get_children():
            treeview.delete(item)
