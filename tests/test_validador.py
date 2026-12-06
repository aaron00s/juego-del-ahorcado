import unittest

from logica.validador import validar


class TestValidador(unittest.TestCase):
    def test_minuscula_se_convierte_a_mayuscula(self):
        self.assertEqual(validar("a", []), ("A", ""))

    def test_acepta_enie(self):
        self.assertEqual(validar("ñ", [])[0], "Ñ")

    def test_ignora_espacios_alrededor(self):
        self.assertEqual(validar("  b ", [])[0], "B")

    def test_entrada_vacia(self):
        letra, error = validar("   ", [])
        self.assertIsNone(letra)
        self.assertTrue(error)

    def test_varios_caracteres(self):
        self.assertIsNone(validar("ab", [])[0])

    def test_numero(self):
        self.assertIsNone(validar("5", [])[0])

    def test_simbolo(self):
        self.assertIsNone(validar("#", [])[0])

    def test_letra_con_tilde_no_es_valida(self):
        self.assertIsNone(validar("á", [])[0])

    def test_letra_ya_usada(self):
        letra, error = validar("e", ["E"])
        self.assertIsNone(letra)
        self.assertIn("Ya usaste esa letra", error)


if __name__ == "__main__":
    unittest.main()
