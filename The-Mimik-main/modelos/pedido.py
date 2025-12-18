from modelos.usuario import Usuario

class Pedido:
    def __init__(self, usuario: Usuario):  # ASOCIACIÓN
        self.usuario = usuario