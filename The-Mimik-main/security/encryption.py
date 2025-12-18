import hashlib

def encriptar(texto: str) -> str:
    """
    Encripta una cadena usando SHA-256
    """
    return hashlib.sha256(texto.encode()).hexdigest()
