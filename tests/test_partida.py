import unittest

from datos.dibujos import ETAPAS, obtener_dibujo
from datos.palabras import PALABRAS, palabra_aleatoria
from logica.partida import VIDAS_INICIALES, Partida


class TestPartida(unittest.TestCase):
    def test_estado_inicial(self):
        partida = Partida("casa")
        self.assertEqual(partida.palabra, "CASA")
        self.assertEqual(partida.vidas, VIDAS_INICIALES)
        self.assertEqual(partida.letras_usadas, [])
        self.assertEqual(partida.palabra_oculta(), "_ _ _ _")

    def test_acierto_revela_todas_las_posiciones(self):
        partida = Partida("CASA")
        self.assertTrue(partida.procesar_letra("A"))
        self.assertEqual(partida.palabra_oculta(), "_ A _ A")
        self.assertEqual(partida.vidas, VIDAS_INICIALES)

    def test_error_resta_una_vida(self):
        partida = Partida("CASA")
        self.assertFalse(partida.procesar_letra("Z"))
        self.assertEqual(partida.vidas, VIDAS_INICIALES - 1)
        self.assertEqual(partida.errores, 1)

    def test_gana_al_descubrir_la_palabra(self):
        partida = Partida("OSO")
        partida.procesar_letra("O")
        self.assertFalse(partida.gano())
        partida.procesar_letra("S")
        self.assertTrue(partida.gano())
        self.assertFalse(partida.perdio())

    def test_pierde_al_quedarse_sin_vidas(self):
        partida = Partida("OSO")
        for letra in "ABCDEF":
            partida.procesar_letra(letra)
        self.assertEqual(partida.vidas, 0)
        self.assertTrue(partida.perdio())
        self.assertFalse(partida.gano())


class TestDatos(unittest.TestCase):
    def test_palabra_aleatoria_viene_de_la_lista(self):
        self.assertIn(palabra_aleatoria(), PALABRAS)

    def test_hay_siete_etapas_de_dibujo(self):
        self.assertEqual(len(ETAPAS), 7)
        self.assertEqual(obtener_dibujo(0), ETAPAS[0])
        self.assertEqual(obtener_dibujo(6), ETAPAS[6])


if __name__ == "__main__":
    unittest.main()
