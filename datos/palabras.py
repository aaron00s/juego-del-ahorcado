"""Capa de datos: banco de palabras del juego (RF03)."""

import random

# Palabras sin tildes para que cada letra se adivine con una sola tecla.
PALABRAS = [
    "PROGRAMA", "COMPUTADORA", "TECLADO", "PANTALLA", "PYTHON",
    "VARIABLE", "CICLO", "CONDICIONAL", "LISTA", "CADENA",
    "ALGORITMO", "ECUADOR", "GUAYAQUIL", "MONTAÑA", "ARAÑA",
    "MANZANA", "GUITARRA", "ELEFANTE", "MARIPOSA", "BICICLETA",
    "CHOCOLATE", "VENTANA", "ESCUELA", "UNIVERSIDAD", "LIBRO",
    "CUADERNO", "PELOTA", "ESTRELLA", "TORTUGA", "PIÑA",
]


def palabra_aleatoria():
    """Devuelve una palabra elegida al azar de la lista interna."""
    return random.choice(PALABRAS)
