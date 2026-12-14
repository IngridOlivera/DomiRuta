from __future__ import annotations
from typing import Generic, Iterator, TypeVar
from estructuras.cola import Cola
from estructuras.nodo import Nodo

T = TypeVar("T")

class ArbolBST(Generic[T]):
    """Árbol binario de búsqueda para datos comparables."""

    def __init__(self) -> None:
        self._raiz: Nodo[T] | None = None

    def insertar(self, dato: T) -> None:
        """Inserta el dato si no existe en el árbol."""
        nuevo = Nodo(dato)
        if self._raiz is None:
            self._raiz = nuevo
            return

        actual = self._raiz
        while True:
            if dato < actual.obtener_dato():
                if actual.obtener_anterior() is None:
                    actual.insertar_anterior(nuevo)
                    return
                actual = actual.obtener_anterior()
            elif actual.obtener_dato() < dato:
                if actual.obtener_siguiente() is None:
                    actual.insertar_siguiente(nuevo)
                    return
                actual = actual.obtener_siguiente()
            else:
                return

    def buscar(self, dato: T) -> T | None:
        """Retorna el dato encontrado o None si no existe."""
        actual = self._raiz
        while actual is not None:
            if dato < actual.obtener_dato():
                actual = actual.obtener_anterior()
            elif actual.obtener_dato() < dato:
                actual = actual.obtener_siguiente()
            else:
                return actual.obtener_dato()
        return None

    def eliminar(self, dato: T) -> bool:
        """Elimina el dato y retorna True; si no existe, retorna False."""
        if self.buscar(dato) is None:
            return False
        self._raiz = self._eliminar(self._raiz, dato)
        return True

    def _eliminar(self, nodo: Nodo[T] | None, dato: T) -> Nodo[T] | None:
        """Retorna la raíz de la rama después de eliminar el dato."""
        if nodo is None:
            return None
        
        if dato < nodo.obtener_dato():
            nodo.insertar_anterior(self._eliminar(nodo.obtener_anterior(), dato))
        elif nodo.obtener_dato() < dato:
            nodo.insertar_siguiente(self._eliminar(nodo.obtener_siguiente(), dato))
        elif nodo.obtener_anterior() is None:
            return nodo.obtener_siguiente()
        elif nodo.obtener_siguiente() is None:
            return nodo.obtener_anterior()
        else:
            sucesor = nodo.obtener_siguiente()

            while sucesor.obtener_anterior() is not None:
                sucesor = sucesor.obtener_anterior()
                
            nodo.actualizar_dato(sucesor.obtener_dato())
            nodo.insertar_siguiente(self._eliminar(nodo.obtener_siguiente(), sucesor.obtener_dato()))

        return nodo

    def minimo(self) -> T | None:
        """Retorna el menor dato o None si el árbol está vacío."""
        actual = self._raiz

        if actual is None:
            return None
        
        while actual.obtener_anterior() is not None:
            actual = actual.obtener_anterior()

        return actual.obtener_dato()

    def maximo(self) -> T | None:
        """Retorna el mayor dato o None si el árbol está vacío."""
        actual = self._raiz

        if actual is None:
            return None
        
        while actual.obtener_siguiente() is not None:
            actual = actual.obtener_siguiente()

        return actual.obtener_dato()

    def altura(self) -> int:
        """Retorna la altura en aristas; un árbol vacío tiene altura -1."""
        return self._altura(self._raiz)

    def _altura(self, nodo: Nodo[T] | None) -> int:
        if nodo is None:
            return -1
        
        izquierda = self._altura(nodo.obtener_anterior())
        derecha = self._altura(nodo.obtener_siguiente())

        if izquierda > derecha:
            return izquierda + 1
        
        return derecha + 1

    def contar_nodos(self) -> int:
        """Retorna la cantidad de nodos del árbol."""
        return self._contar_nodos(self._raiz)

    def _contar_nodos(self, nodo: Nodo[T] | None) -> int:
        if nodo is None:
            return 0
        
        return 1 + self._contar_nodos(nodo.obtener_anterior()) + self._contar_nodos(nodo.obtener_siguiente())

    def contar_hojas(self) -> int:
        """Retorna la cantidad de nodos que no tienen hijos."""
        return self._contar_hojas(self._raiz)

    def _contar_hojas(self, nodo: Nodo[T] | None) -> int:
        if nodo is None:
            return 0
        
        if nodo.obtener_anterior() is None and nodo.obtener_siguiente() is None:
            return 1
        
        return self._contar_hojas(nodo.obtener_anterior()) + self._contar_hojas(nodo.obtener_siguiente())

    def preorden(self) -> Iterator[T]:
        """Recorre raíz, rama izquierda y rama derecha."""
        yield from self._preorden(self._raiz)

    def _preorden(self, nodo: Nodo[T] | None) -> Iterator[T]:
        if nodo is not None:
            yield nodo.obtener_dato()
            yield from self._preorden(nodo.obtener_anterior())
            yield from self._preorden(nodo.obtener_siguiente())

    def inorden(self) -> Iterator[T]:
        """Recorre rama izquierda, raíz y rama derecha."""
        yield from self._inorden(self._raiz)

    def _inorden(self, nodo: Nodo[T] | None) -> Iterator[T]:
        if nodo is not None:
            yield from self._inorden(nodo.obtener_anterior())
            yield nodo.obtener_dato()
            yield from self._inorden(nodo.obtener_siguiente())

    def en_rango(self, minimo: T, maximo: T) -> Iterator[T]:
        """Retorna en orden los datos entre los límites, incluidos ambos."""
        if maximo < minimo:
            raise ValueError("El límite inicial no puede ser mayor que el final.")
        
        yield from self._en_rango(self._raiz, minimo, maximo)

    def _en_rango(self, nodo: Nodo[T] | None, minimo: T, maximo: T) -> Iterator[T]:
        """Recorre las ramas que pueden contener datos dentro del rango."""
        if nodo is None:
            return
        
        dato = nodo.obtener_dato()

        if minimo < dato:
            yield from self._en_rango(nodo.obtener_anterior(), minimo, maximo)

        if not dato < minimo and not maximo < dato:
            yield dato
            
        if dato < maximo:
            yield from self._en_rango(nodo.obtener_siguiente(), minimo, maximo)

    def postorden(self) -> Iterator[T]:
        """Recorre rama izquierda, rama derecha y raíz."""
        yield from self._postorden(self._raiz)

    def _postorden(self, nodo: Nodo[T] | None) -> Iterator[T]:
        if nodo is not None:
            yield from self._postorden(nodo.obtener_anterior())
            yield from self._postorden(nodo.obtener_siguiente())
            yield nodo.obtener_dato()

    def por_niveles(self) -> Iterator[T]:
        """Recorre el árbol por niveles utilizando una cola."""
        if self._raiz is None:
            return
        
        pendientes = Cola()
        pendientes.encolar(Nodo(self._raiz))

        while not pendientes.esta_vacia():
            actual = pendientes.desencolar().obtener_dato()
            yield actual.obtener_dato()
            if actual.obtener_anterior() is not None:
                pendientes.encolar(Nodo(actual.obtener_anterior()))
            if actual.obtener_siguiente() is not None:
                pendientes.encolar(Nodo(actual.obtener_siguiente()))
