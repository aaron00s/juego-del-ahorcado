"""Capa de lógica: estado de una partida y reglas de victoria y derrota."""

VIDAS_INICIALES = 6


class Partida:
    """Guarda la palabra secreta, las letras usadas y las vidas restantes."""

    def __init__(self, palabra):
        self.palabra = palabra.upper()
        self.vidas = VIDAS_INICIALES
        self.letras_usadas = []

    @property
    def errores(self):
        """Cantidad de letras incorrectas (sirve para elegir el dibujo)."""
        return VIDAS_INICIALES - self.vidas

    def procesar_letra(self, letra):
        """Registra la letra y aplica las reglas (RF06, RF07).

        Devuelve True si la letra está en la palabra; si no, resta una vida
        y devuelve False.
        """
        self.letras_usadas.append(letra)
        if letra in self.palabra:
            return True
        self.vidas -= 1
        return False

    def palabra_oculta(self):
        """Palabra con guiones bajos en las letras no descubiertas: P _ _ _ _."""
        return " ".join(
            letra if letra in self.letras_usadas else "_" for letra in self.palabra
        )

    def gano(self):
        """True si todas las letras de la palabra ya fueron descubiertas."""
        return all(letra in self.letras_usadas for letra in self.palabra)

    def perdio(self):
        """True si el jugador se quedó sin vidas."""
        return self.vidas <= 0
