class BaseController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

    def validar_campos_vacios(self, **campos):
        for nombre, valor in campos.items():
            if not str(valor).strip():
                self.view.mostrar_error("Campo obligatorio", f"El campo '{nombre}' no puede estar vacío.")
                return False
        return True
