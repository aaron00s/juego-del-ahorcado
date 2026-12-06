"""Capa de datos: las 7 etapas del ahorcado (0 a 6 errores)."""

ETAPAS = [
    # 0 errores: horca vacía
    r"""
  +---+
  |   |
      |
      |
      |
      |
=========
""",
    # 1 error: cabeza
    r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
    # 2 errores: cuerpo
    r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
    # 3 errores: brazo izquierdo
    r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
    # 4 errores: brazo derecho
    r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
""",
    # 5 errores: pierna izquierda
    r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
""",
    # 6 errores: pierna derecha (ahorcado completo)
    r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
""",
]


def obtener_dibujo(errores):
    """Devuelve el dibujo que corresponde al número de errores (0 a 6)."""
    errores = max(0, min(errores, len(ETAPAS) - 1))
    return ETAPAS[errores]
