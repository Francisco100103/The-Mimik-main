import hashlib

import hashlib


class Encriptador:
    """
    Clase encargada de la encriptación y verificación de contraseñas
    utilizando el algoritmo SHA-256.
    """

    @staticmethod
    def encriptar(contrasena: str) -> str:
        """
        Encripta una contraseña en texto plano.

        :param contrasena: Contraseña en texto plano
        :return: Contraseña encriptada (hash)
        """
        if not contrasena:
            raise ValueError("La contraseña no puede estar vacía")

        return hashlib.sha256(contrasena.encode()).hexdigest()

    @staticmethod
    def verificar(contrasena_plana: str, contrasena_encriptada: str) -> bool:
        """
        Verifica si una contraseña en texto plano coincide con su hash.

        :param contrasena_plana: Contraseña ingresada por el usuario
        :param contrasena_encriptada: Hash almacenado
        :return: True si coincide, False si no
        """
        return Encriptador.encriptar(contrasena_plana) == contrasena_encriptada
