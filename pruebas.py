import unittest
from estructuras.lista_enlazada import ListaEnlazada
from util.recursion import invertir_lista

class PruebasDomiRuta(unittest.TestCase):
    """Comprueba los casos del proyecto que ya se pueden ejecutar."""

    def test_01_eliminar_de_lista_vacia(self):
        """Eliminar de una lista vacía retorna False sin lanzar errores."""
        lista = ListaEnlazada()

        self.assertFalse(lista.eliminar("A"))
        self.assertEqual(len(lista), 0)
        self.assertTrue(lista.esta_vacia())

    def test_02_invertir_lista_recursivamente(self):
        """Invertir 1 -> 2 -> 3 -> 4 produce 4 -> 3 -> 2 -> 1."""
        lista = ListaEnlazada()
        for dato in (1, 2, 3, 4):
            lista.insertar_final(dato)

        nodo = invertir_lista(lista.obtener(0))

        for valor_esperado in (4, 3, 2, 1):
            self.assertIsNotNone(nodo)
            self.assertEqual(nodo.obtener_dato(), valor_esperado)
            nodo = nodo.obtener_siguiente()
        self.assertIsNone(nodo)

class PruebasListaEnlazada(unittest.TestCase):
    """Pruebas adicionales de los métodos de la lista enlazada."""

    def setUp(self):
        """Crea una lista independiente para cada prueba."""
        self.lista = ListaEnlazada()

    def test_lista_nueva_esta_vacia(self):
        self.assertEqual(len(self.lista), 0)
        self.assertTrue(self.lista.esta_vacia())

    def test_insertar_inicio_en_lista_vacia(self):
        self.lista.insertar_inicio("A")
        self.assertEqual(len(self.lista), 1)
        self.assertFalse(self.lista.esta_vacia())
        self.assertEqual(self.lista.buscar("A"), 0)

    def test_insertar_inicio_con_elementos(self):
        self.lista.insertar_final("A")
        self.lista.insertar_inicio("B")
        self.assertEqual(len(self.lista), 2)
        self.assertEqual(self.lista.obtener(0).obtener_dato(), "B")
        self.assertEqual(self.lista.obtener(1).obtener_dato(), "A")

    def test_insertar_final_con_elementos(self):
        self.lista.insertar_final("A")
        self.lista.insertar_final("B")
        self.assertEqual(len(self.lista), 2)
        self.assertEqual(self.lista.obtener(0).obtener_dato(), "A")
        self.assertEqual(self.lista.obtener(1).obtener_dato(), "B")

    def test_insertar_en_posicion_intermedia(self):
        self.lista.insertar_final("A")
        self.lista.insertar_final("C")
        self.lista.insertar_en(1, "B")
        self.assertEqual(len(self.lista), 3)
        self.assertEqual(self.lista.obtener(1).obtener_dato(), "B")
        self.assertEqual(self.lista.obtener(2).obtener_dato(), "C")

    def test_insertar_en_posiciones_invalidas(self):
        self.lista.insertar_final("A")
        for posicion in (-1, 1):
            with self.subTest(posicion=posicion):
                with self.assertRaises(IndexError):
                    self.lista.insertar_en(posicion, "B")
        self.assertEqual(len(self.lista), 1)

    def test_buscar_primero_segundo_y_ausente(self):
        self.lista.insertar_final("A")
        self.lista.insertar_final("B")
        self.assertEqual(self.lista.buscar("A"), 0)
        self.assertEqual(self.lista.buscar("B"), 1)
        self.assertEqual(self.lista.buscar("Z"), -1)

    def test_obtener_posicion_valida(self):
        self.lista.insertar_final("A")
        self.assertEqual(self.lista.obtener(0).obtener_dato(), "A")

    def test_obtener_posiciones_invalidas(self):
        self.lista.insertar_final("A")
        for posicion in (-1, 1):
            with self.subTest(posicion=posicion):
                with self.assertRaises(IndexError):
                    self.lista.obtener(posicion)

    def test_eliminar_unico_y_volver_a_insertar(self):
        self.lista.insertar_final("A")
        self.assertTrue(self.lista.eliminar("A"))
        self.assertTrue(self.lista.esta_vacia())
        self.lista.insertar_final("B")
        self.assertEqual(len(self.lista), 1)
        self.assertEqual(self.lista.buscar("B"), 0)

    def test_eliminar_primera_coincidencia(self):
        for dato in ("A", "B", "A"):
            self.lista.insertar_final(dato)
        self.assertTrue(self.lista.eliminar("A"))
        self.assertEqual(len(self.lista), 2)
        self.assertEqual(self.lista.obtener(0).obtener_dato(), "B")
        self.assertEqual(self.lista.obtener(1).obtener_dato(), "A")

    def test_eliminar_ultimo_y_volver_a_insertar(self):
        self.lista.insertar_final("A")
        self.lista.insertar_final("B")
        self.assertTrue(self.lista.eliminar("B"))
        self.lista.insertar_final("C")
        self.assertEqual(len(self.lista), 2)
        self.assertEqual(self.lista.obtener(1).obtener_dato(), "C")

    def test_eliminar_dato_ausente(self):
        self.lista.insertar_final("A")
        self.assertFalse(self.lista.eliminar("Z"))
        self.assertEqual(len(self.lista), 1)
        self.assertEqual(self.lista.buscar("A"), 0)

    def test_representacion_como_texto(self):
        self.assertEqual(str(self.lista), "{}")
        self.lista.insertar_final("A")
        self.lista.insertar_final("B")
        self.assertEqual(str(self.lista), "{A,B}")

if __name__ == "__main__":
    unittest.main(verbosity=2)