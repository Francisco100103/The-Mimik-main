from modelos.persona import Persona

class Usuario(Persona):  # HERENCIA
    def __init__(self, nombre, email):
        super().__init__(nombre)
        self.__email = email  # ENCAPSULACIÓN

    def mostrar_info(self):
        return f"Usuario: {self.nombre} - {self.__email}"
