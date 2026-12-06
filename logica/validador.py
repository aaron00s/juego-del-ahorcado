"""Capa de lógica: validación de la letra ingresada por el jugador (RF05)."""

LETRAS_VALIDAS = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"


def validar(texto, usadas):
    """Revisa que el texto sea una sola letra válida y que no se haya usado.

    Devuelve una tupla (letra, mensaje_error):
    - si es válida: (letra en mayúscula, "")
    - si no lo es: (None, mensaje que explica el problema)
    """
    letra = texto.strip().upper()

    if letra == "":
        return None, "No escribiste nada. Ingresa una letra."
    if len(letra) > 1:
        return None, "Ingresa solo una letra a la vez."
    if letra not in LETRAS_VALIDAS:
        return None, "Solo se permiten letras (A-Z o Ñ), no números ni símbolos."
    if letra in usadas:
        return None, "Ya usaste esa letra. Prueba con otra."
    return letra, ""
