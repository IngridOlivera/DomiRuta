import unittest
from unittest.mock import patch
from estructuras.arbol_bst import ArbolBST
from estructuras.cola_prioridad import ColaPrioridad
from estructuras.lista_enlazada import ListaEnlazada
from estructuras.nodo import Nodo
from estructuras.pila import Pila
from estructuras.tabla_hash import TablaHash
from main import cancelar_pedido, crear_pedido, deshacer, registrar_cliente
from modelo.cliente import Cliente
from modelo.pedido import EstadoPedido, Pedido
from servicios.directorio_clientes import DirectorioClientes
from util.recursion import invertir_lista

class PruebasDomiRuta(unittest.TestCase):
    """Comprueba los ocho casos mínimos del proyecto."""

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

    def test_03_cancelar_y_deshacer(self):
        """Un pedido cancelado vuelve a estar en espera al deshacer."""
        clientes = TablaHash()
        cliente = Cliente(1, "Ana", "123", "Centro")
        clientes.insertar(cliente.codigo, cliente)
        pedidos = ListaEnlazada()
        espera = ColaPrioridad()
        operaciones = Pila()

        with patch("builtins.input", side_effect=("1", "Almuerzo", "10000", "Centro", "n")):
            crear_pedido(clientes, 1, espera, operaciones, pedidos)
        pedido = pedidos.obtener(0).obtener_dato()
        with patch("builtins.input", return_value="1"):
            cancelar_pedido(pedidos, espera, operaciones)
        self.assertEqual(pedido.estado, EstadoPedido.CANCELADO)
        self.assertTrue(espera.esta_vacia())
        deshacer(clientes, espera, operaciones, pedidos)
        self.assertEqual(pedido.estado, EstadoPedido.EN_ESPERA)
        self.assertIs(espera.desencolar().obtener_dato(), pedido)

    def test_04_orden_de_prioridad(self):
        """Los urgentes salen primero y se conserva el orden de llegada."""
        espera = ColaPrioridad()
        for identificador, urgente in ((1, False), (2, True), (3, False), (4, True)):
            pedido = Pedido(identificador, 1, "Pedido", 1, "Centro", urgente, EstadoPedido.EN_ESPERA)
            espera.encolar(Nodo(pedido))
        for identificador in (2, 4, 1, 3):
            self.assertEqual(espera.desencolar().obtener_dato().id, identificador)
        self.assertTrue(espera.esta_vacia())

    def test_05_colisiones_tabla_hash(self):
        """Los códigos 3, 14 y 25 quedan en la posición 3 y se encuentran."""
        tabla = TablaHash()
        for clave in (3, 14, 25):
            tabla.insertar(clave, str(clave))
        self.assertEqual(len(tabla._tabla[3]), 3)
        for clave in (3, 14, 25):
            self.assertEqual(tabla.buscar(clave), str(clave))

    def test_06_redimensionamiento_tabla_hash(self):
        """Al insertar 12 elementos, la tabla se amplía y conserva los datos."""
        tabla = TablaHash()
        for clave in range(12):
            tabla.insertar(clave, str(clave))
        self.assertEqual(tabla._capacidad, 23)
        for clave in range(12):
            self.assertEqual(tabla.buscar(clave), str(clave))
        self.assertAlmostEqual(tabla.factor_carga(), 12 / 23)

    def test_07_arbol_inorden(self):
        """El recorrido inorden retorna los elementos del árbol ordenados."""
        arbol = ArbolBST()
        for dato in (50, 30, 70, 20, 40, 60, 80):
            arbol.insertar(dato)
        self.assertEqual(list(arbol.inorden()), [20, 30, 40, 50, 60, 70, 80])

    def test_08_eliminar_raiz_con_dos_hijos(self):
        """Eliminar la raíz conserva los demás elementos del árbol."""
        arbol = ArbolBST()
        for dato in (50, 30, 70, 20, 40, 60, 80):
            arbol.insertar(dato)
        self.assertTrue(arbol.eliminar(50))
        self.assertEqual(list(arbol.inorden()), [20, 30, 40, 60, 70, 80])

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

class PruebasTablaHash(unittest.TestCase):
    """Comprueba operaciones adicionales de la tabla hash."""

    def test_actualizar_y_eliminar_claves_con_colisiones(self):
        tabla = TablaHash()
        tabla.insertar(3, "A")
        tabla.insertar(14, "B")
        tabla.insertar(25, "C")
        tabla.insertar(14, "actualizado")
        self.assertEqual(tabla.buscar(14), "actualizado")
        self.assertAlmostEqual(tabla.factor_carga(), 3 / 11)
        self.assertTrue(tabla.eliminar(14))
        self.assertIsNone(tabla.buscar(14))
        self.assertEqual(tabla.buscar(3), "A")
        self.assertEqual(tabla.buscar(25), "C")
        self.assertFalse(tabla.eliminar(14))
        self.assertAlmostEqual(tabla.factor_carga(), 2 / 11)


class PruebasArbolBST(unittest.TestCase):
    """Comprueba los recorridos y operaciones del árbol binario."""

    def setUp(self):
        self.arbol = ArbolBST()
        for dato in (50, 30, 70, 20, 40, 60, 80):
            self.arbol.insertar(dato)

    def test_recorridos(self):
        self.assertEqual(list(self.arbol.preorden()), [50, 30, 20, 40, 70, 60, 80])
        self.assertEqual(list(self.arbol.postorden()), [20, 40, 30, 60, 80, 70, 50])
        self.assertEqual(list(self.arbol.por_niveles()), [50, 30, 70, 20, 40, 60, 80])

    def test_propiedades_y_busqueda(self):
        self.assertEqual(self.arbol.minimo(), 20)
        self.assertEqual(self.arbol.maximo(), 80)
        self.assertEqual(self.arbol.altura(), 2)
        self.assertEqual(self.arbol.contar_nodos(), 7)
        self.assertEqual(self.arbol.contar_hojas(), 4)
        self.assertEqual(self.arbol.buscar(40), 40)
        self.assertIsNone(self.arbol.buscar(99))
        self.arbol.insertar(40)
        self.assertEqual(self.arbol.contar_nodos(), 7)

    def test_eliminar_hoja_y_nodo_con_un_hijo(self):
        self.assertTrue(self.arbol.eliminar(20))
        self.assertTrue(self.arbol.eliminar(30))
        self.assertEqual(list(self.arbol.inorden()), [40, 50, 60, 70, 80])
        self.assertFalse(self.arbol.eliminar(99))

    def test_arbol_vacio(self):
        arbol = ArbolBST()
        self.assertIsNone(arbol.minimo())
        self.assertIsNone(arbol.maximo())
        self.assertIsNone(arbol.buscar(1))
        self.assertFalse(arbol.eliminar(1))
        self.assertEqual(arbol.altura(), -1)
        self.assertEqual(arbol.contar_nodos(), 0)
        self.assertEqual(arbol.contar_hojas(), 0)
        self.assertEqual(list(arbol.por_niveles()), [])


class PruebasDirectorioClientes(unittest.TestCase):
    """Comprueba los reportes de clientes ordenados y por rango."""

    def setUp(self):
        self.directorio = DirectorioClientes()
        self.clientes = TablaHash()
        for codigo in (50, 30, 70, 20, 40, 60, 80):
            with patch("builtins.input", side_effect=(str(codigo), "Ana", "123", "Centro")):
                registrar_cliente(self.clientes, self.directorio)

    def test_orden_y_mismos_clientes_de_la_tabla(self):
        clientes = list(self.directorio.clientes_ordenados())
        self.assertEqual([c.codigo for c in clientes], [20, 30, 40, 50, 60, 70, 80])
        for cliente in clientes:
            self.assertIs(self.clientes.buscar(cliente.codigo), cliente)

    def test_rango_inclusivo_y_sin_resultados(self):
        clientes = self.directorio.clientes_en_rango(30, 60)
        self.assertEqual([c.codigo for c in clientes], [30, 40, 50, 60])
        self.assertEqual(list(self.directorio.clientes_en_rango(31, 39)), [])
        self.assertEqual([c.codigo for c in self.directorio.clientes_en_rango(50, 50)], [50])
        with self.assertRaises(ValueError):
            self.directorio.clientes_en_rango(60, 30)

    def test_cliente_repetido_no_se_agrega_al_directorio(self):
        with patch("builtins.input", return_value="30"):
            registrar_cliente(self.clientes, self.directorio)
        self.assertEqual(len(list(self.directorio.clientes_ordenados())), 7)


if __name__ == "__main__":
    unittest.main(verbosity=2)
