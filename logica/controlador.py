"""Capa de lógica: coordina el menú y el ciclo de turnos.

Es el único componente que habla con la interfaz de consola.
"""

from datos.dibujos import obtener_dibujo
from datos.palabras import palabra_aleatoria
from logica.partida import Partida
from logica.validador import validar
from presentacion import interfaz_consola


class Controlador:
    """Sigue el diagrama de flujo del juego: menú -> partida -> jugar otra vez."""

    def __init__(self, interfaz=interfaz_consola):
        self.interfaz = interfaz

    def iniciar(self):
        """Punto de entrada del juego. Ctrl+C o fin de entrada cierran sin error (RNF03)."""
        try:
            self._menu_principal()
        except (KeyboardInterrupt, EOFError):
            self.interfaz.mostrar_despedida()

    def _menu_principal(self):
        """Muestra el menú hasta que el jugador elija salir (RF01, RF02, RF10)."""
        while True:
            self.interfaz.mostrar_menu()
            opcion = self.interfaz.leer_opcion()
            if opcion == "1":
                self._jugar()
            elif opcion == "2":
                self.interfaz.mostrar_instrucciones()
            elif opcion == "3":
                self.interfaz.mostrar_despedida()
                return
            else:
                self.interfaz.mostrar_mensaje("Opción no válida. Elige 1, 2 o 3.")

    def _jugar(self):
        """Juega partidas mientras el jugador quiera seguir (RF09)."""
        while True:
            self._jugar_partida()
            if not self.interfaz.preguntar_si_no("¿Quieres jugar otra vez?"):
                return

    def _jugar_partida(self):
        """Ciclo de turnos de una partida (RF03 a RF08)."""
        partida = Partida(palabra_aleatoria())

        while True:
            self._mostrar_estado(partida)
            letra = self._pedir_letra(partida)

            if partida.procesar_letra(letra):
                self.interfaz.mostrar_mensaje(f"¡Bien! La letra {letra} está en la palabra.")
                if partida.gano():
                    self._mostrar_estado(partida)
                    self.interfaz.mostrar_mensaje(f"¡Ganaste! La palabra era {partida.palabra}.")
                    return
            else:
                self.interfaz.mostrar_mensaje(f"La letra {letra} no está. Pierdes una vida.")
                if partida.perdio():
                    self._mostrar_estado(partida)
                    self.interfaz.mostrar_mensaje(f"Perdiste. La palabra era {partida.palabra}.")
                    return

    def _pedir_letra(self, partida):
        """Pide letras hasta recibir una válida y no usada; los errores no quitan vidas."""
        while True:
            texto = self.interfaz.leer_letra()
            letra, error = validar(texto, partida.letras_usadas)
            if letra is not None:
                return letra
            self.interfaz.mostrar_mensaje(error)

    def _mostrar_estado(self, partida):
        """Pide a la interfaz que muestre el tablero actualizado."""
        self.interfaz.mostrar_tablero(
            obtener_dibujo(partida.errores),
            partida.palabra_oculta(),
            partida.vidas,
            partida.letras_usadas,
        )
